"""Offline tests for scripts/latest.py. Run with: python -m pytest tests  (or python tests/test_latest.py)."""
import pathlib
import sys
import unittest
from unittest import mock

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "scripts"))
import latest  # noqa: E402


class PrereleaseDetection(unittest.TestCase):
    def test_semver_prereleases(self):
        for v in ["1.0.0-beta.1", "16.6.0-canary.16", "2.0.0-rc.1", "v3.0.0-alpha"]:
            self.assertTrue(latest.is_prerelease(v), v)

    def test_pep440_prereleases(self):
        for v in ["6.2a1", "6.2b3", "6.2rc1", "2.0.0.dev0"]:
            self.assertTrue(latest.is_prerelease(v), v)

    def test_stable(self):
        for v in ["1.2.3", "v1.12.0", "2026.12.0", "0.168.0"]:
            self.assertFalse(latest.is_prerelease(v), v)

    def test_maven_qualifiers(self):
        for v in ["33.0.0-jre", "1.0.0.Final", "5.3.1.RELEASE"]:
            self.assertFalse(latest.is_prerelease(v, dash_means_pre=False), v)
        for v in ["3.0.0-M1", "3.0.0-RC1", "1.0-SNAPSHOT"]:
            self.assertTrue(latest.is_prerelease(v, dash_means_pre=False), v)


class Picking(unittest.TestCase):
    def test_numeric_order(self):
        self.assertEqual(latest.pick(["1.9.0", "1.10.0", "1.2.0"], pre=False), "1.10.0")

    def test_skips_prereleases_by_default(self):
        self.assertEqual(latest.pick(["1.0.0", "2.0.0-beta.1"], pre=False), "1.0.0")
        self.assertEqual(latest.pick(["1.0.0", "2.0.0-beta.1"], pre=True), "2.0.0-beta.1")

    def test_no_candidates(self):
        with self.assertRaises(LookupError):
            latest.pick(["2.0.0-rc.1"], pre=False)


class Lookup(unittest.TestCase):
    def test_bad_spec(self):
        self.assertIn("error", latest.lookup("react", pre=False))
        self.assertIn("error", latest.lookup("cpan:Moose", pre=False))

    def test_npm_uses_latest_dist_tag(self):
        payload = {"dist-tags": {"latest": "19.0.0", "next": "20.0.0-rc.1"}, "versions": {}}
        with mock.patch.object(latest, "fetch", return_value=payload):
            self.assertEqual(latest.lookup("npm:react", pre=False)["version"], "19.0.0")

    def test_pypi_info_version(self):
        with mock.patch.object(latest, "fetch", return_value={"info": {"version": "0.115.0"}}):
            self.assertEqual(latest.lookup("pypi:fastapi", pre=False)["version"], "0.115.0")

    def test_go_module_path_escaping(self):
        seen = {}

        def fake_fetch(url, accept="application/json"):
            seen["url"] = url
            return {"Version": "v1.6.0"}

        with mock.patch.object(latest, "fetch", side_effect=fake_fetch):
            latest.lookup("go:github.com/BurntSushi/toml", pre=False)
        self.assertIn("github.com/!burnt!sushi/toml/@latest", seen["url"])

    def test_not_found_message(self):
        err = latest.urllib.error.HTTPError("u", 404, "Not Found", {}, None)
        with mock.patch.object(latest, "fetch", side_effect=err):
            result = latest.lookup("npm:reqeusts", pre=False)
        self.assertIn("not found", result["error"])


if __name__ == "__main__":
    unittest.main()
