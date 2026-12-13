# Web and UI projects

Websites, web apps, landing pages, dashboards' front ends, design systems, app UI.

## Usual directions

- Visual design and layout (type, spacing, color, hierarchy)
- Anti-slop UI pass (removing the generic "AI-made" look)
- Components and framework (React, Svelte, plain HTML and CSS)
- Motion and interaction
- Copy on the page (headings, buttons, empty states)
- Testing in a real browser (screenshots, clicks, mobile sizes)
- Performance and accessibility checks

## Search words

GitHub: `claude skill frontend design`, `agent skill ui design`, `anti slop ui skill`, `topic:claude-skills design`, `mcp server browser`, `<framework> component library`, `design tokens`.
X: `site:x.com "<skill name>" before after`, `site:x.com claude skill ui design`, `site:x.com "<library>" vs`.

## Headless fit for software

- Browser testing must run headless (no screen) and return screenshots or text the agent can read. Playwright-style tools score 3.
- Prefer libraries installed with the package manager over visual builders that need a browser login.
- Design tools that only work in a GUI (most design apps) score 0 to 1 unless they have an API or MCP server the user already has access to.

## Standard apps to check

Chrome or Firefox (testing), Node.js, Figma (GUI design, has an API). Check these with `scripts/find_software.py` and score them even if no search returned them.

## Where proven references come from

- Award and curation sites: Awwwards (Site of the Day), Godly, Land-book, Mobbin (app screens), Dribbble only for detail ideas, never whole layouts.
- Official design systems: Material Design, Apple Human Interface Guidelines, GOV.UK Design System (best for plain, accessible forms).
- Real products in the same niche that the target audience already uses.

## Quality targets to take from references

- Type scale and line height (body usually 16 to 18 px, 1.4 to 1.6 line height)
- Max line length (about 60 to 80 characters)
- Spacing rhythm (a fixed step scale, not random gaps)
- Color contrast (WCAG AA: 4.5 to 1 for body text)
- Load speed and Lighthouse scores (performance and accessibility 90+)
- Works at phone width (about 375 px) with no sideways scroll

## Check in step 6

Run the page in a headless browser, take screenshots at desktop and phone sizes, run an accessibility and performance audit, and run the winning design skill's critique or audit mode if it has one.

## Example finds (scouted 2026-12-13; examples only, re-scout every time)

These show what good candidates looked like on that date. They are not picks.

- Skills: `pbakaus/impeccable` (design vocabulary with critique and audit modes, about 126k stars, Apache-2.0), `Nutlope/hallmark` (anti-slop design skill, about 70k stars, MIT), `heydamir/unslop` (turns AI-looking UI into designed UI, about 30k stars, CC-BY-4.0, young repo: check star history), Anthropic's `frontend-design` and `webapp-testing` in `anthropics/skills`.
- Software: `microsoft/playwright` (headless browser testing, Apache-2.0), `GoogleChrome/lighthouse` (performance and accessibility audit, CLI, Apache-2.0).
- Note: in one search "unslop" matched at least five different repos (UI, mobile UI, writing, UI copy). The name alone is not enough; read what each one does.
