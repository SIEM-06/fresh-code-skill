#!/usr/bin/env python3
"""Look up the latest stable version of packages from their official registries.

Standard library only, so it runs anywhere Python 3.8+ is installed.

Usage:
    python latest.py npm:react pypi:fastapi crates:serde go:github.com/gin-gonic/gin
    python latest.py --json pypi:django npm:next
    python latest.py --pre npm:next          # include pre-releases

Supported ecosystems:
    npm, pypi, crates, go, rubygems, nuget, packagist, pub, hex, maven, github

    maven takes group:artifact, e.g. maven:org.springframework.boot:spring-boot
    github takes owner/repo and reads the latest published release
    (set GITHUB_TOKEN or GH_TOKEN to avoid the anonymous rate limit).

Exit code is 0 when every lookup succeeded, 1 otherwise.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

USER_AGENT = "fresh-code-skill/1.0 (+https://github.com/SIEM-06/fresh-code-skill)"
TIMEOUT = 15

PRE_RE = re.compile(
    r"(?<=[\d.\-_])(?:(?:alpha|beta|rc|pre|preview|dev|canary|next|nightly|snapshot|ea)\d*|[abcm]\d+)(?=$|[.\-_+\d])",
    re.I,
)


def is_prerelease(version: str, dash_means_pre: bool = True) -> bool:
    """Heuristic shared by registries that do not flag pre-releases themselves.

    In semver ecosystems any "-suffix" is a pre-release (1.2.0-beta.1). Maven uses
    dashes for ordinary qualifiers too (33.0.0-jre), so it only checks the markers.
    """
    v = version.lstrip("v").split("+")[0]
    if dash_means_pre and "-" in v:
        return True
    return bool(PRE_RE.search(v))


def version_key(version: str):
    """Sort key that orders numeric parts numerically. Good enough for picking a max."""
    parts = re.split(r"[.\-+]", version.lstrip("v"))
    key = []
    for p in parts:
        key.append((0, int(p), "") if p.isdigit() else (-1, 0, p))
    return key


def fetch(url: str, accept: str = "application/json"):
    headers = {"User-Agent": USER_AGENT, "Accept": accept}
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token and url.startswith("https://api.github.com/"):
        headers["Authorization"] = f"Bearer {token}"  # avoids the low anonymous rate limit
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
        body = resp.read()
    return json.loads(body) if "json" in accept else body


def pick(versions, pre: bool, dash_means_pre: bool = True):
    candidates = [v for v in versions if pre or not is_prerelease(v, dash_means_pre)]
    if not candidates:
        raise LookupError("no matching versions found")
    return max(candidates, key=version_key)


# --- one function per ecosystem: return (version, source_url) -----------------

def npm(name, pre):
    url = f"https://registry.npmjs.org/{urllib.parse.quote(name, safe='@')}"
    data = fetch(url)
    tags = data.get("dist-tags", {})
    if not pre and "latest" in tags:
        return tags["latest"], url
    return pick(list(data.get("versions", {})), pre), url


def pypi(name, pre):
    url = f"https://pypi.org/pypi/{urllib.parse.quote(name)}/json"
    data = fetch(url)
    if not pre:
        return data["info"]["version"], url
    releases = [v for v, files in data.get("releases", {}).items()
                if files and not all(f.get("yanked") for f in files)]
    return pick(releases, pre), url


def crates(name, pre):
    url = f"https://crates.io/api/v1/crates/{urllib.parse.quote(name)}"
    crate = fetch(url)["crate"]
    version = crate.get("max_version") if pre else (crate.get("max_stable_version") or crate.get("max_version"))
    return version, url


def go(module, pre):
    escaped = re.sub(r"[A-Z]", lambda m: "!" + m.group(0).lower(), module)
    if pre:
        url = f"https://proxy.golang.org/{escaped}/@v/list"
        versions = fetch(url, accept="text/plain").decode().split()
        if versions:
            return pick(versions, pre), url
    url = f"https://proxy.golang.org/{escaped}/@latest"
    return fetch(url)["Version"], url


def rubygems(name, pre):
    if pre:
        url = f"https://rubygems.org/api/v1/versions/{urllib.parse.quote(name)}.json"
        return pick([v["number"] for v in fetch(url)], pre), url
    url = f"https://rubygems.org/api/v1/versions/{urllib.parse.quote(name)}/latest.json"
    return fetch(url)["version"], url


def nuget(name, pre):
    url = f"https://api.nuget.org/v3-flatcontainer/{name.lower()}/index.json"
    return pick(fetch(url)["versions"], pre), url


def packagist(name, pre):
    url = f"https://repo.packagist.org/p2/{name.lower()}.json"
    versions = [v["version"] for v in fetch(url)["packages"][name.lower()]]
    return pick(versions, pre), url


def pub(name, pre):
    url = f"https://pub.dev/api/packages/{urllib.parse.quote(name)}"
    data = fetch(url)
    if not pre:
        return data["latest"]["version"], url
    return pick([v["version"] for v in data["versions"]], pre), url


def hex_pm(name, pre):
    url = f"https://hex.pm/api/packages/{urllib.parse.quote(name)}"
    data = fetch(url)
    if not pre and data.get("latest_stable_version"):
        return data["latest_stable_version"], url
    return pick([r["version"] for r in data.get("releases", [])], pre), url


def maven(coord, pre):
    group, _, artifact = coord.partition(":")
    if not artifact:
        raise ValueError("maven needs group:artifact")
    url = f"https://repo1.maven.org/maven2/{group.replace('.', '/')}/{artifact}/maven-metadata.xml"
    root = ET.fromstring(fetch(url, accept="application/xml"))
    versions = [v.text for v in root.iter("version") if v.text]
    return pick(versions, pre, dash_means_pre=False), url


def github(repo, pre):
    if pre:
        url = f"https://api.github.com/repos/{repo}/releases?per_page=20"
        releases = [r for r in fetch(url) if not r.get("draft")]
        if not releases:
            raise LookupError("no releases")
        return releases[0]["tag_name"], url
    url = f"https://api.github.com/repos/{repo}/releases/latest"
    return fetch(url)["tag_name"], url


ECOSYSTEMS = {
    "npm": npm, "pypi": pypi, "crates": crates, "go": go, "rubygems": rubygems,
    "nuget": nuget, "packagist": packagist, "pub": pub, "hex": hex_pm,
    "maven": maven, "github": github,
}


def lookup(spec: str, pre: bool) -> dict:
    eco, sep, name = spec.partition(":")
    if not sep or eco not in ECOSYSTEMS:
        return {"spec": spec, "error": f"use ecosystem:name, ecosystem one of {', '.join(ECOSYSTEMS)}"}
    try:
        version, source = ECOSYSTEMS[eco](name, pre)
        return {"spec": spec, "ecosystem": eco, "name": name, "version": version, "source": source}
    except urllib.error.HTTPError as e:
        msg = "not found in registry (check the exact name; it may not exist)" if e.code == 404 else f"HTTP {e.code}"
        return {"spec": spec, "error": msg}
    except Exception as e:  # network errors, unexpected payloads
        return {"spec": spec, "error": f"{type(e).__name__}: {e}"}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Latest stable versions from official package registries.")
    parser.add_argument("packages", nargs="+", help="ecosystem:name, e.g. npm:react pypi:requests")
    parser.add_argument("--pre", action="store_true", help="include pre-releases")
    parser.add_argument("--json", action="store_true", help="print JSON")
    args = parser.parse_args(argv)

    results = [lookup(p, args.pre) for p in args.packages]
    if args.json:
        print(json.dumps(results, indent=2))
    else:
        for r in results:
            if "error" in r:
                print(f"{r['spec']}: ERROR {r['error']}")
            else:
                print(f"{r['spec']}: {r['version']}")
    return 1 if any("error" in r for r in results) else 0


if __name__ == "__main__":
    sys.exit(main())
