# Upgrades and compatibility

## Semantic versioning in practice

- `MAJOR.MINOR.PATCH`: a major bump may break you, a minor adds features, a patch fixes bugs. That is the promise; not every project keeps it.
- `0.y.z`: no promise. Treat a minor bump as a major.
- Calendar versions (`2026.12.0`) carry no compatibility meaning; read the changelog.
- Pre-release suffixes (`-alpha`, `-beta`, `-rc`, `.dev`, `a1`, `b2`, `rc1`, `-canary`) sort before the release they lead to.

## Range syntax by ecosystem

| Ecosystem | Typical declaration | Meaning |
|---|---|---|
| npm | `"^1.4.2"` | `>=1.4.2 <2.0.0` (for `0.x`, `^0.4.2` means `<0.5.0`) |
| npm | `"~1.4.2"` | `>=1.4.2 <1.5.0` |
| Python | `"httpx>=0.28"` or `"django>=5.2,<6"` | lower bound for libraries, upper bound only when you know a break exists |
| Cargo | `serde = "1.0"` | caret by default: `>=1.0.0 <2.0.0` |
| Go | `require example.com/mod v1.4.2` | minimum version selection; major 2+ is a different module path |
| Ruby | `gem "rails", "~> 8.0"` | `>=8.0 <9.0` |
| .NET | `Version="9.0.0"` | minimum version |

Follow the convention the project already uses. Applications should commit their lockfile; libraries should declare ranges, not exact pins.

## Compatibility checks before recommending a version

1. **Runtime floor:** `engines.node`, `requires-python`, `rust-version`, the `go` directive, Java release level.
2. **Peer dependencies:** plugins and adapters must match the host framework's major (for example a framework plugin built for the previous major).
3. **Sibling packages that move together:** monorepo families (a framework and its CLI, an SDK and its provider packages, `react` and `react-dom`) should share a version line.
4. **Platform support:** some hosting platforms, mobile toolchains or serverless runtimes lag behind the newest runtime.
5. **Transitive conflicts:** run the install and read the resolver's warnings instead of assuming.

## A safe upgrade, step by step

1. Record the current versions and make sure tests pass before you start.
2. Upgrade one major at a time for important packages; read that major's migration guide.
3. Run the official codemod if the project offers one, preview its diff, and apply it only to the paths that need it.
4. Fix deprecation warnings before the next major, not after.
5. Run type checks, tests and a build after each step.
6. Update the lockfile and commit it with the change.
7. Summarize for the user: from which version to which, what changed in their code, what they should test by hand.

## When not to upgrade

- The user asked for something else. Mention the available upgrade in one line and move on.
- The project is pinned for a reason (a comment, a lockfile note, a known incompatibility).
- The new version is a pre-release.
- The upgrade crosses a major and nobody can run the tests.

## Writing for an older version on purpose

When the user must stay on an older version, read the docs for that version (version switcher, the release tag in the repository, or the docs bundled in the installed package), write code for it, and say once which newer version exists and what the upgrade would bring.
