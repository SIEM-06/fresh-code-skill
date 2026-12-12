---
name: fresh-code
description: Write code against the current versions of libraries, frameworks, runtimes and tools instead of stale training memory. Use this skill whenever you are about to add or pin a dependency, scaffold a new project, write an install command, call the API of a third-party library or SDK, write a Dockerfile or CI config with version tags, upgrade or migrate a project, or debug an error that could come from a version mismatch (unknown import, missing method, deprecated option). Also use it when the user asks for "the latest", "modern", "current" or "best practice" way to do something in code, even if they never mention versions.
---
# Fresh Code

Your knowledge of the software ecosystem is a snapshot. Since it was taken, packages have shipped new major versions, APIs have been renamed or removed, defaults have changed, and some libraries have been deprecated in favor of others. Code written from memory alone often installs an old version, calls a method that no longer exists, or uses a pattern the maintainers now advise against.

This skill makes you check before you write: find the current stable version, read what changed, follow the current documentation, and say what you verified. The goal is code that works today with today's tools, and an honest note about anything you could not confirm.

## Core principles

1. **Versions are facts, and facts expire.** Never state a version number, a default, or an API signature for a third-party package from memory when you can look it up. If you cannot look it up, say that the value is from memory and may be out of date.
2. **The project in front of you wins over "latest".** In an existing project, the versions in its manifest and lockfile decide which API you write against. Write code that works with what is installed. Propose an upgrade separately; never upgrade a major version silently as a side effect of another task.
3. **Latest stable, not latest anything.** Default to the newest stable release. Use pre-releases (alpha, beta, rc, canary, nightly) only when the user asks or a needed feature exists nowhere else, and say so.
4. **Compatible beats newest.** A version is only right if it works with the rest of the stack: the language runtime, peer dependencies, the framework, the platform. Check those constraints before recommending a version.
5. **Verify that the package exists.** Models sometimes invent plausible package names, and attackers register those names ("slopsquatting"). Confirm every new dependency in its official registry: right name, real maintainer, real downloads, recent releases.
6. **Show your sources.** Tell the user which versions you used, where you checked them, and the date. Separate what you verified from what you assumed.

## When to check, and how hard

Scale the effort to the risk. Checking costs a few seconds; a wrong version can cost the user an afternoon.

| Situation | What to do |
|---|---|
| Adding a new dependency, writing an install command, scaffolding a project | Look up the latest stable version of each package and its runtime requirements. |
| Using the API of a fast-moving library (AI SDKs, web frameworks, ORMs, cloud SDKs, build tools, anything that shipped a major version in the last year or two) | Look up the version, then read the current docs or the migration guide for the APIs you will call. |
| Writing a Dockerfile, CI workflow, or runtime config (`node:`, `python:`, `actions/checkout@`, `engines`, `python_requires`) | Check the current supported or LTS line of the runtime and the current major of each action or base image. |
| Upgrading or migrating | Read the changelog and the official migration guide for every major version you cross. See `references/upgrades-and-compatibility.md`. |
| An error that smells like a version problem (`ImportError`, `has no attribute`, `is not a function`, "deprecated", type errors after an install) | Check the installed version first, then the docs for that exact version. |
| Standard library, language syntax, stable algorithms, a project with pinned versions you are not changing | No lookup needed. Use what the project already uses. |

## Workflow

### 1. Read the project before the internet
If there is a project, find out what it already uses:
- **Manifests and lockfiles:** `package.json` + `package-lock.json`/`pnpm-lock.yaml`/`yarn.lock`/`bun.lock`, `pyproject.toml` + `uv.lock`/`poetry.lock`/`requirements*.txt`, `Cargo.toml` + `Cargo.lock`, `go.mod`, `Gemfile.lock`, `*.csproj`, `composer.lock`, `pubspec.lock`, `mix.lock`, `pom.xml`/`build.gradle*`.
- **Installed versions:** `npm ls <pkg>`, `pip show <pkg>`, `uv pip show <pkg>`, `cargo tree -i <pkg>`, `go list -m <module>`, `bundle info <gem>`.
- **Runtime:** `.nvmrc`, `.node-version`, `.python-version`, `engines`, `requires-python`, `rust-toolchain.toml`, the `go` line in `go.mod`, the Dockerfile base image.

Those numbers decide which documentation you read. If the user asks for something new on top, keep it compatible with them.

### 2. Find the current stable version
Ask the official source, not a blog post:
- Run the bundled script when you can run code:
  `python scripts/latest.py npm:next pypi:fastapi crates:tokio go:github.com/gin-gonic/gin`
  It queries npm, PyPI, crates.io, the Go module proxy, RubyGems, NuGet, Packagist, pub.dev, Hex, Maven Central and GitHub releases, using only the Python standard library.
- Or use the ecosystem's own CLI (`npm view <pkg> version`, `pip index versions <pkg>`, `cargo search <crate>`, `go list -m -versions <module>`) or registry API. All endpoints are in `references/registries.md`.
- Without code execution, use web search and open the registry page or the project's releases page. Prefer the registry over search snippets, which are often stale.

Also note when the latest release was published. A package with no release in several years may be abandoned; check whether the maintainers point to a successor.

### 3. Measure the gap and read what changed
Compare the current version with what you remember. If a major version (or, for 0.x packages, a minor version) has shipped since then, assume the API you remember may be wrong:
- Read the release notes or `CHANGELOG` for the versions in between, focusing on breaking changes and deprecations.
- Read the official migration guide if there is one.
- Prefer documentation that matches the installed version. Many packages ship docs inside the package (for example under `node_modules/<pkg>/docs/`), and many doc sites have a version switcher or an `llms.txt`. See `references/docs-and-changelogs.md`.

### 4. Write the code the current way
- Use the APIs and patterns the current docs show, not the ones you remember. If the docs show a new recommended approach (a new config format, a new entry point, a renamed import), use it and mention the change in one line.
- Pin or constrain versions the way the ecosystem expects: a caret range in `package.json`, a lower bound in `pyproject.toml`, an exact version in a Dockerfile base image tag where reproducibility matters. Do not invent your own scheme.
- Write install commands with the tool the project uses (npm vs pnpm vs bun, pip vs uv vs poetry).
- Keep the user's runtime in mind: do not use syntax or standard-library features newer than their runtime supports.

### 5. Verify
When you can run code, install and run it: a type check, the test suite, a build, or a two-line smoke test that imports the package and calls the API. A version you looked up but never installed is still a guess about the API.

When you cannot run code, say which parts were checked against current documentation and which were not.

### 6. Report
End code that adds or changes dependencies with a short versions note:

```
Versions (checked 2026-12-12 on npm and PyPI):
- next 16.x (latest stable), react 19.x
- fastapi 0.1xx, requires Python >= 3.9
Not verified: the exact option name for X; confirm in the docs if it fails.
```

Keep it short. One line per package is enough; skip it for a one-line answer that uses no new dependency.

## Gotchas

- **The latest tag is not always the newest number.** npm's `latest` dist-tag is what maintainers recommend; a higher version may exist under `next` or `canary`. Trust the tag for stable.
- **Search results lag.** Search snippets and Q&A answers often show an old version. Open the registry or the official docs.
- **Renamed and moved packages.** Some packages move to a new name or scope at a major version, and the old name keeps working but stops getting updates. When a package has not been released for a long time, check its README or repository for "moved to" or "deprecated" notes.
- **Peer dependencies and runtime floors.** A new major of a library often requires a newer runtime (Node, Python, Java) or a newer framework. Check `engines`, `requires-python`, `peerDependencies`, `rust-version` before recommending it.
- **0.x packages break on minor versions.** In semver, `0.y.z` gives no stability promise; treat a minor bump as breaking.
- **Yanked and deprecated releases.** PyPI can yank releases, npm can deprecate them, crates.io can yank them. Do not pin to those.
- **Docker tags move.** `latest`, `lts`, and major-only tags change under you. Mention the trade-off between a moving tag and a pinned one, and pin when reproducibility matters.
- **GitHub Actions move too.** `actions/checkout@v3` may be several majors behind. Check the action's releases page.
- **Do not overcorrect.** If the user explicitly wants an older version (legacy system, enterprise constraints), write for that version and only mention the newer one once.
- **Being wrong about the date.** Do not assume the current date from memory either; use the date in your context or the environment when you write "checked on".

## Reference files

| Need | File |
|---|---|
| Registry endpoints and CLI commands for each ecosystem, runtime release lines | `references/registries.md` |
| Finding current docs, changelogs, migration guides and deprecations | `references/docs-and-changelogs.md` |
| Semver, ranges, lockfiles, peer dependencies, safe upgrade steps | `references/upgrades-and-compatibility.md` |
| Script that looks up latest versions from official registries | `scripts/latest.py` |

Read a reference file only when the task needs it.
