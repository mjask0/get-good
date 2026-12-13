# Writing and docs projects

READMEs, docs, articles, blog posts, scripts for videos, landing-page copy, guides, emails, reports.

## Usual directions

- Structure (what goes first, headings, length)
- Voice and style (plain, specific, human)
- Anti-slop writing pass (removing AI tells: stock phrases, hedging, empty triads, fake enthusiasm)
- Fact checking and sources
- Formatting and linting (Markdown, links, spelling)
- Output format (Markdown, Word, PDF, slides)

## Search words

GitHub: `unslop writing skill`, `anti ai writing skill`, `claude skill writing style`, `prose linter`, `markdown lint`, `topic:claude-skills writing`.
X: `site:x.com "<skill>" writing before after`, `site:x.com de-ai writing skill`, `site:x.com claude writing skill`.

## Headless fit for software

- Prose and Markdown linters run from the command line and print exact line numbers: score 3.
- Document converters (Markdown to Word or PDF) should be CLI or library based.
- Grammar services that need a browser extension or account score 0 to 1.

## Standard apps to check

Pandoc (convert Markdown to Word, PDF and more, headless), LibreOffice (headless conversion), a spell checker. Check these with `scripts/find_software.py` and score them even if no search returned them.

## Where proven references come from

- Style guides with a track record: Google developer documentation style guide, Microsoft Writing Style Guide, GOV.UK style guide (plain English), the Diátaxis framework (how to split docs into tutorials, how-tos, reference and explanation).
- Well-known READMEs and docs in the same field (popular repos with docs people praise).
- For scripts and stories: published work in the same format and length that performed well.

## Quality targets to take from references

- Reading level and sentence length
- First screen answers "what is it, who is it for, how do I start"
- Every claim has a source or a working example
- No AI tells left (see the winning anti-slop skill's list)
- Code samples run as written

## Check in step 6

Run the prose and Markdown linters, run the anti-slop skill's review mode, test every command and code sample, and click every link.

## Example finds (scouted 2026-12-13; examples only, re-scout every time)

- Skills: `theclaymethod/unslop` (de-AI your writing, about 1.3k stars, no license file: flag it), `MohamedAbdallah-14/unslop` (strips AI-isms, MIT), `jlwin/unslop_ai` (writing anti-slop in English and German, MIT, small on GitHub but listed in Anthropic's plugin directory), Anthropic's `doc-coauthoring`, `docx` and `pdf` skills in `anthropics/skills`.
- Software: `vale-cli/vale` (prose linter, CLI), `DavidAnson/markdownlint` (MIT).
