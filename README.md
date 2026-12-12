# Fresh Code (Claude Skill)

**Stop shipping code written for last year's libraries.** Fresh Code is a Claude skill that makes Claude check the current version of every library, framework, runtime and tool it uses, read what changed, and write code the way the current docs say, instead of trusting a training snapshot.

[Türkçe README](README.tr.md)

## The problem

A language model learns the software ecosystem once, then the ecosystem keeps moving. New major versions ship, functions get renamed, defaults change, packages get deprecated. So code written from memory often:

- installs an old major version, or a version that no longer supports your runtime,
- calls an API that was renamed or removed,
- uses a config format or pattern the maintainers replaced,
- or, worst case, installs a package name that never existed (and that someone may have registered on purpose).

Fresh Code turns "write it from memory" into a short, disciplined routine.

## What it does

- **Reads your project first.** Manifests, lockfiles and runtime files decide which version the code targets. Your pinned versions win over "latest"; upgrades are proposed separately, never slipped in.
- **Finds the current stable version** from the official registry (npm, PyPI, crates.io, Go proxy, RubyGems, NuGet, Packagist, pub.dev, Hex, Maven Central, GitHub releases), skipping alphas, betas and canaries unless you ask for them.
- **Measures the gap.** If a major version shipped since Claude's training, it reads the changelog and migration guide before writing code.
- **Writes code the current way**, with install commands for the package manager you actually use.
- **Checks compatibility:** runtime floors, peer dependencies, packages that must move together.
- **Guards against invented packages** by confirming every new dependency exists in its registry.
- **Verifies and reports.** Runs the code when it can, and ends with a short note: which versions, checked where, on what date, and what it could not confirm.

It scales the effort to the risk: a new dependency or a fast-moving SDK gets a lookup; standard-library code does not.

## Included helper script

`scripts/latest.py` looks up the latest stable version from official registries. Standard library only, Python 3.8+.

```bash
$ python scripts/latest.py npm:react pypi:fastapi crates:serde go:github.com/gin-gonic/gin maven:com.google.guava:guava
npm:react: 19.x.x
pypi:fastapi: 0.1xx.x
crates:serde: 1.0.xxx
go:github.com/gin-gonic/gin: v1.xx.x
maven:com.google.guava:guava: 33.x.x-jre
```

(Real output shows exact versions; they change, which is the point.)

Options: `--json` for machine-readable output, `--pre` to include pre-releases. A package that does not exist returns a clear "not found" error and a non-zero exit code.

## What it covers

| Area | File |
|---|---|
| Principles, when to check, the six-step workflow, gotchas | `SKILL.md` |
| Registry endpoints and CLI commands per ecosystem, runtime release lines, package existence check | `references/registries.md` |
| Finding version-matched docs, changelogs, migration guides, deprecations | `references/docs-and-changelogs.md` |
| Semver and range syntax, compatibility checks, safe upgrade steps | `references/upgrades-and-compatibility.md` |
| Version lookup script | `scripts/latest.py` |
| Manual test scenarios and unit tests for the script | `tests/` |

Claude reads a reference file only when a task needs it, so the skill stays light in context.

## Installation

**Claude Code plugin (one command)**

```text
/plugin install fresh-code --marketplace SIEM-06/fresh-code-skill
```

Or add the marketplace once and install from it: `/plugin marketplace add SIEM-06/fresh-code-skill`, then `/plugin install fresh-code@fresh-code-skill`. All of my skills are also listed in one marketplace: `/plugin marketplace add SIEM-06/claude-profession-skills`.

**Claude Code (manual copy)**

```bash
git clone https://github.com/SIEM-06/fresh-code-skill.git
cp -r fresh-code-skill ~/.claude/skills/fresh-code
```

**Claude app (claude.ai / desktop)**

1. Zip the folder (it must contain `SKILL.md`, `references/` and `scripts/`).
2. Upload the zip in the Skills section of Settings.

For the Turkish version, use the contents of the `tr/` folder, plus `scripts/`.

The skill works best when Claude can search the web or run code. Without either, it still tells you which versions come from memory and how to check them yourself.

## Usage

It activates on its own whenever Claude writes code that depends on external packages. Example requests:

- "Set up a new FastAPI project with a database and tests."
- "Add authentication to this Next.js app."
- "Write a Dockerfile and a CI workflow for this service."
- "Upgrade this project to the latest version of the framework."
- "I get `has no attribute` after updating a package. Why?"

## Example versions note

```
Versions (checked 2026-12-12 on npm):
- next 16.x (latest stable), react 19.x
Not verified: the exact name of the image config option; confirm in the docs if it fails.
```

## Running the tests

```bash
python -m pytest tests      # or: python tests/test_latest.py
```

## Limits

The skill makes Claude look things up; it cannot make a registry or a docs site more accurate than it is. Lookups need network access. Version numbers in this repository's examples are illustrative and will age; the skill itself never hard-codes them.

## License

[MIT](LICENSE)
