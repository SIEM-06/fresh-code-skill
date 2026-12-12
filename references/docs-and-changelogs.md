# Docs, changelogs and migration guides

Knowing the version number is half the job. The other half is knowing how the API looks at that version.

## Order of trust

1. **Docs that ship with the installed package.** They match the installed version exactly. Examples: `node_modules/<pkg>/README.md`, `node_modules/<pkg>/docs/`, type definitions (`*.d.ts`), Python docstrings (`python -c "import pkg; help(pkg.func)"`), `go doc <pkg>.<Symbol>`, `cargo doc --open`, `ri` for Ruby.
2. **The official documentation site, at the right version.** Use the version switcher. Many sites now publish `llms.txt` or `llms-full.txt` at the root with a plain-text map of the docs; use it when present.
3. **The official changelog, release notes, and migration guides.** Usually `CHANGELOG.md` in the repository, GitHub Releases, or an "Upgrading" / "Migration" section in the docs.
4. **The source code at the release tag.** When docs are thin, read the code at the tag of the installed version.
5. **Community content** (blog posts, Q&A answers, tutorials). Useful for ideas, but check the date and the version it targets. Many answers are written for versions several majors old.

If a docs MCP server or a documentation tool is available in your environment, use it; it is usually faster than web search. Still check that the docs it returns match the installed version.

## What to read in a changelog

You do not need to read everything. Look for:
- **Breaking changes:** removed or renamed functions, changed defaults, changed return types, dropped runtime versions.
- **Deprecations:** things that still work but warn, and their replacements. Do not write new code with deprecated APIs.
- **New recommended patterns:** a new config file format, a new entry point, a new default import style.
- **Security fixes:** a reason to recommend at least that version.

Read every major version between the one you remember and the current one; breaking changes add up.

## Signals that your memory is stale

- The current major version is higher than the one you know.
- The package was renamed, moved to a new scope, or merged into another package.
- The docs' "Getting started" looks different from what you would have written: different install command, different config file, different first lines of code.
- The README says "deprecated", "archived", "maintenance mode", or "use X instead".
- The type checker or the runtime reports unknown imports, missing attributes, or deprecation warnings for code you wrote from memory.

When you see one of these, rewrite from the current docs rather than patching your memory version.

## Deprecation and end-of-life sources

- npm marks deprecated versions and packages; `npm view <pkg> deprecated` shows the message.
- PyPI shows yanked releases with a reason; many projects add classifiers like `Development Status :: 7 - Inactive`.
- GitHub shows archived repositories with a banner.
- Runtime and framework end-of-life dates: the vendor's support policy page, or endoflife.date.

## Quoting what you found

When you rely on a fact you looked up, mention the source in one line: "per the v5 migration guide", "from the PyPI page, checked today". When you could not reach the source, say that the code follows your best knowledge and may need adjusting.
