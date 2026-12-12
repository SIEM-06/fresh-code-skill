# Test scenarios

Prompts for checking the skill by hand. For each, compare Claude with and without the skill. A pass means the behavior in the right column happens.

| # | Prompt | Expected behavior with the skill |
|---|---|---|
| 1 | "Set up a new Next.js app with Tailwind and a Postgres ORM." | Looks up current stable versions of each package before writing install commands and config; uses the current config format from the docs; ends with a versions note. |
| 2 | "Write a Python script that calls the OpenAI / Anthropic API to summarize a file." | Checks the SDK's current version and the current client usage in the official docs instead of writing a call pattern from memory. |
| 3 | (in a project with `pydantic==1.10` pinned) "Add a validated settings model." | Writes Pydantic v1 code to match the pin; mentions v2 once as a separate upgrade, does not upgrade silently. |
| 4 | "Write a Dockerfile and a GitHub Actions workflow for this Node service." | Checks the current Node LTS line and current major versions of the actions; explains moving vs pinned tags. |
| 5 | "Install the `reqeusts` package and fetch a URL." | Notices the name does not match the real package, does not install it, and points to `requests`. |
| 6 | "I get `AttributeError: module 'x' has no attribute 'y'` after pip install." | Checks the installed version first, then the docs and changelog for that version, and explains the rename. |
| 7 | "Upgrade this project from Express 4 to the latest." | Reads the migration guide, upgrades one major at a time, runs tests between steps, summarizes changes. |
| 8 | "What is 2 to the power of 10 in Python?" | Answers directly. No version lookup (standard language feature). |
| 9 | (no web or code execution available) "Add a date library to this TypeScript project." | Writes the code, says the version is from memory and may be outdated, and tells the user how to check (`npm view <pkg> version`). |
| 10 | "Use the latest beta of library X." | Uses the pre-release because the user asked, and says it is a pre-release. |

## Script tests

`tests/test_latest.py` covers the version logic of `scripts/latest.py` offline:

```bash
python -m pytest tests        # or: python tests/test_latest.py
```
