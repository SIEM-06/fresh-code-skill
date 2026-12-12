# Registries: where the current version lives

Always prefer the official registry over search results. `scripts/latest.py` wraps the endpoints below.

## Package registries

| Ecosystem | CLI (inside a project) | Public API (latest stable) | Notes |
|---|---|---|---|
| JavaScript / TypeScript (npm) | `npm view <pkg> version`, `npm view <pkg> dist-tags`, `npm outdated` | `https://registry.npmjs.org/<pkg>/latest` | `dist-tags.latest` is the recommended stable. Scoped names keep the `@`: `@scope%2Fname` or `@scope/name`. Check `engines` and `peerDependencies` in the same document. |
| Python (PyPI) | `pip index versions <pkg>`, `uv pip list --outdated`, `pip list --outdated` | `https://pypi.org/pypi/<pkg>/json` -> `info.version` | `info.requires_python` gives the runtime floor. `releases` lists every version; files can be `yanked`. |
| Rust (crates.io) | `cargo search <crate> --limit 1`, `cargo update --dry-run` | `https://crates.io/api/v1/crates/<crate>` -> `crate.max_stable_version` | Requires a descriptive `User-Agent`. `rust_version` on a version gives the MSRV. |
| Go (module proxy) | `go list -m -versions <module>`, `go list -m -u all` | `https://proxy.golang.org/<module>/@latest` | Upper-case letters in the module path are escaped as `!` + lower case. Major versions 2+ live at a different path (`/v2`). |
| Ruby (RubyGems) | `gem list <gem> --remote`, `bundle outdated` | `https://rubygems.org/api/v1/versions/<gem>/latest.json` | |
| .NET (NuGet) | `dotnet list package --outdated` | `https://api.nuget.org/v3-flatcontainer/<id-lowercase>/index.json` | The list includes pre-releases (they contain `-`). |
| PHP (Packagist) | `composer outdated`, `composer show -l <pkg>` | `https://repo.packagist.org/p2/<vendor>/<pkg>.json` | Use `~dev` variants only on request. |
| Dart / Flutter (pub.dev) | `dart pub outdated`, `flutter pub outdated` | `https://pub.dev/api/packages/<pkg>` -> `latest.version` | Check the SDK constraint in `pubspec.yaml`. |
| Elixir (Hex) | `mix hex.outdated` | `https://hex.pm/api/packages/<pkg>` -> `latest_stable_version` | |
| Java / Kotlin (Maven Central) | `mvn versions:display-dependency-updates`, Gradle `dependencyUpdates` plugin | `https://repo1.maven.org/maven2/<group/as/path>/<artifact>/maven-metadata.xml` | Qualifiers like `-jre`, `.Final`, `.RELEASE` are normal releases; `-M1`, `-RC1`, `-SNAPSHOT` are not. |
| Swift (SwiftPM) | `swift package show-dependencies` | the package's GitHub releases or tags | No central registry is used by most packages. |
| C / C++ | vcpkg, Conan | the project's releases page | Check the package manager's port version too; it can lag upstream. |

## Releases on GitHub

- Latest release: `https://api.github.com/repos/<owner>/<repo>/releases/latest` (`tag_name`).
- With `gh`: `gh api repos/<owner>/<repo>/releases/latest --jq .tag_name`.
- Anonymous requests are rate limited; set `GITHUB_TOKEN` when scripting.
- Some projects only push tags, not releases: `https://api.github.com/repos/<owner>/<repo>/tags`.

Use this for CLIs, GitHub Actions (`actions/checkout`, `actions/setup-node`, ...) and anything not published to a registry.

## Runtimes and their release lines

For runtimes, "latest" is rarely the right answer for production. Prefer the current LTS or the newest version that the user's platform supports, and check end-of-life dates.

| Runtime | Where to check |
|---|---|
| Node.js | `https://nodejs.org/dist/index.json` (the `lts` field names the LTS line); release schedule on nodejs.org |
| Python | python.org downloads and the status of Python versions page (devguide) |
| Java | the JDK vendor's page (Adoptium, Oracle, Amazon Corretto); LTS lines are the usual production choice |
| Go | `https://go.dev/dl/?mode=json` |
| Rust | `https://static.rust-lang.org/dist/channel-rust-stable.toml` or the Rust blog |
| .NET | the .NET support policy page (LTS vs STS) |
| Any of the above | endoflife.date lists release lines and end-of-life dates for hundreds of products |

## Container images

- Docker Hub tags: `https://hub.docker.com/v2/repositories/library/<image>/tags?page_size=50` (official images), or the image's page.
- Prefer a specific major or minor tag plus a distro variant (`python:3.x-slim`, `node:<lts>-alpine`) over `latest`.
- For reproducible builds, pin by digest and say so.

## Package existence check (before adding anything new)

1. The exact name resolves in the official registry (404 means it does not exist; do not guess a nearby name).
2. The repository link in the registry points to the project you expect.
3. It has real usage (downloads, dependents) and a recent release.
4. The name is not a near-miss of a popular package (`reqeusts`, `python-dateutils`).

If any of these fail, stop and tell the user instead of installing it.
