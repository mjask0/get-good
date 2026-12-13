# CLI tools, scripts, libraries and MCP servers

Command-line tools, automation scripts, libraries, APIs, bots, MCP servers, small apps.

## Usual directions

- Language and project setup (package manager, structure)
- Core libraries for the job (do not hand-roll what a proven library does)
- CLI interface (arguments, help text, exit codes)
- Tests
- Lint, format and type checks
- Code-quality review (types, single responsibility, fail-fast errors, no copy-paste)
- Packaging and release
- For MCP servers: framework, testing with an inspector

## Search words

GitHub: `<language> cli framework`, `<task> library <language>`, `mcp server framework <language>`, `claude skill code review`, `agent skill code quality`, `topic:mcp-server <task>`.
X: `site:x.com "<library>" vs`, `site:x.com "<skill>" code review`, plus the language's own forums.

## Headless fit for software

Almost everything here is headless already. Score the rest of headless fit on: clear errors and exit codes, machine-readable output (`--json`), no interactive prompts unless asked, and works on Linux, macOS and Windows.

## Standard apps to check

The language toolchain (Python with uv, Node, Rust with cargo, Go), git, the test runner and linter for that language. Check these with `scripts/find_software.py` and score them even if no search returned them.

## Where proven references come from

- Popular, well-maintained tools in the same space (read their CLI design, README and tests).
- Language guides: the official packaging guide, the official style guide.
- clig.dev (Command Line Interface Guidelines) for CLI design.
- The MCP specification and the reference servers for MCP work.

## Quality targets to take from references

- `--help` explains every option with an example
- Tests cover the main paths and the error paths
- Linter and type checker pass with no warnings
- Errors say what went wrong and what to do next
- Install is one command, and the README's first example works as written

## Check in step 6

Run the tests, linter and type checker. Run the README's examples exactly as written. Run the winning code-review skill on the diff. For MCP servers, list and call the tools with an inspector.

## Example finds (scouted 2026-12-13; examples only, re-scout every time)

- Skills: `shanev/skills` holds `unslopify` (code-quality review: weak types, mixed responsibilities, hidden failures, duplicated knowledge; MIT) and `decomplect`. Anthropic's `mcp-builder` in `anthropics/skills`.
- Software: `astral-sh/uv` and `astral-sh/ruff` (Python packaging and linting), `koalaman/shellcheck` (shell scripts, GPL-3.0), `PrefectHQ/fastmcp` (Python MCP framework; the old `jlowin/fastmcp` moved here), `modelcontextprotocol/inspector` (test MCP servers).
