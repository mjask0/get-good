# Scouting method: how to find the best skills, software and references

Read this in step 2. Follow it the same way every time, so two runs on the same project reach the same picks.

Contents: 1. Check what is installed · 2. Search GitHub · 2b. Software not on GitHub · 3. Search X and other review sources · 4. Search beyond GitHub and X · 5. Find reference material · 6. Safety gate · 7. Score · 8. Pick the winner · 9. Notes to keep

---

## 1. Check what is installed

Do this before searching, so you do not recommend what the user already has.

- **Skills**: list the agent's skills folders (for Claude Code: `~/.claude/skills/`, the project's `.claude/skills/`, and installed plugins). Also check the skills list in your own context.
- **MCP servers**: look at the tools available in this session, and the harness's MCP config.
- **Software**: `command -v <name>` (or `which`), the package manager (`pip show`, `npm ls -g`, `uv tool list`, the OS package list), and version (`<tool> --version`).
- **Disk space**: `df -h` on the drive where things would install.

## 2. Search GitHub

Use the helper script. It needs only Python 3 and no extra installs. It reads `GITHUB_TOKEN` from the environment if set (more requests per hour); never print or ask for the token.

```bash
python3 scripts/scout_github.py search "anti slop writing skill" --limit 10
python3 scripts/scout_github.py search "topic:mcp-server blender" --limit 10
python3 scripts/scout_github.py repo owner/name
```

`search` lists repos sorted by stars with: stars, stars per day, last push, age, license, repo size, archived flag and description. `repo` adds forks, open issues, last release, every `SKILL.md` path, whether a `.claude-plugin` exists, and red flags.

Repo size is **not** install size: a skill repo can be hundreds of MB (demos, images) while the skill itself is a few files. Read the install section of the README for what actually lands on disk.

Run **at least four searches per direction**, with different words:

- one **broad** search, sorted by stars: `"design skill"`, `"video skill"`, `"blender skill"`. Exact phrases miss big projects whose descriptions use other words (in a test, the two biggest design skills only showed up for the broad search).
- the plain need: `"video color grading"`
- the agent angle: `"claude skill color grading"`, `"agent skill <direction>"`, `"mcp server <direction>"`
- the topic tags: `topic:claude-skills <word>`, `topic:agent-skills <word>`, `topic:mcp-server <word>`, `topic:<tool-name>`

If `gh` (GitHub CLI) is installed, `gh search repos "<query>" --sort stars` works too.

**Rate limits:** without a token, GitHub allows about 10 searches a minute and 60 other lookups an hour. A full scout can hit that. If it does, wait, ask the user to set `GITHUB_TOKEN` themselves, or check a repo's page on github.com in a browser or with a web fetch. Use `repo` lookups only for the top 3 to 5 candidates per direction.

Read the top 3 to 5 READMEs before scoring. The description line alone is not enough: check what it actually does, what it needs, and whether it fits the project.

## 2b. Software that does not live on GitHub

Big desktop apps (Blender, Krita, GIMP, Godot, DaVinci Resolve, Audacity...) mostly live on their own websites and in package managers. GitHub search misses them: in a test, "3d modeling software" did not return Blender at all. For every direction that needs an app, also:

- **Check the standard apps for the field.** Each project-type file lists them under "Standard apps to check". Always score the industry standard, even if no search returned it.
- **Search the package managers** with the helper (search only, it never installs):

```bash
python3 scripts/find_software.py blender krita godot
```

It says whether each app is installed (with version) and lists matches from every package manager on the machine (pacman, apt, dnf, flatpak, snap, brew, winget and others).
- **Web search** `best <task> software <year>` and `<app A> vs <app B>` for comparisons, and the app's official site for system needs and price.
- **Proof for apps** comes from official status, being in the main package repositories, industry use, and real users' work, not GitHub stars.
- **Paid apps**: include a paid pro tool only if it is clearly better for this project, say the price, and offer the best free option next to it. Never buy anything.

## 3. Search X (Twitter) and other review sources

Stars show popularity; reviews show whether it actually works. Look for real people who used it.

- **X (Twitter)**: web search with `site:x.com "<name>"` and `site:x.com "<name>" skill` (also `site:twitter.com`). Open the best posts if you can. Look for: people showing real results made with it, builders you can verify (real accounts with real work), complaints, and "I switched from X to Y" posts.
- **Other places**: `site:news.ycombinator.com "<name>"`, GitHub issues and discussions on the repo itself (are bugs answered?), and blog posts or videos that compare tools. Some web-search tools block Reddit; if yours does, skip it and say so.
- **Does not count as a review**: the author's own posts, launch announcements, "10 repos to bookmark" list accounts, posts that only repeat the README, many near-identical posts in a short time, accounts with no history, paid promotion, giveaways for stars. In a test run most X results were this kind. Only people showing their own results with the tool raise the reviews score.
- X search through a web search engine misses a lot of posts. If you find nothing, say "no X reviews found", not "no one uses it".

Record for each candidate: how many independent real users you found, and the best one-line takeaway (good or bad), with a link.

## 4. Search beyond GitHub and X

GitHub and X miss a lot. Search these too, for every direction. Being listed somewhere is not proof: still score every candidate.

**With the helper** (no logins; each source gives a usage number to use as proof):

```bash
python3 scripts/scout_sources.py all "video editing"   # skills.sh, MCP registry, npm, Flathub, Hacker News
python3 scripts/scout_sources.py pypi scenedetect      # monthly downloads of one Python package
```

- **skills.sh**: the open agent-skills directory, with install counts. Strong proof for skills. The same skill is often copied into other repos: pick the original source, not a copy.
- **Official MCP registry**: MCP servers. Use one or two words ("blender", "video"); long phrases often find nothing.
- **npm and PyPI**: libraries and command-line tools, with monthly downloads.
- **Flathub**: Linux desktop apps, with total installs. Search by the app's job ("video editor") and by name.
- **Hacker News**: long discussions by developers. Good for honest reviews and for **warnings** (hacks, broken releases, license changes).

**With a web search** (these block scripts, so search them by site):

- **YouTube**: tutorials and real results made with the tool. A working demo by an independent creator is a strong review.
- **Reddit**: real user threads. Some search tools block it; if so, say so and move on.
- **AlternativeTo**: "what do people use instead of X", with user likes. Good for desktop apps.
- **Product Hunt**: launches and comments for newer tools.
- **Official sources**: Anthropic's skills (`github.com/anthropics/skills`), the Claude Code plugin directory (`claude.com/plugins`), the MCP reference servers (`github.com/modelcontextprotocol/servers`), Smithery (`smithery.ai`), curated "awesome" lists (for example `hesreallyhim/awesome-claude-code`, `punkpeye/awesome-mcp-servers`).
- **The field's own places**: each project-type file lists them (asset stores, plugin markets, official forums, example galleries).

**Security check for every finalist**: web search `"<name>" hacked OR malware OR vulnerability OR compromised`, and run `scout_sources.py hn "<name>"`. In a test, Hacker News showed that a popular Blender MCP project's maintainer account had been hacked, which no GitHub or X search showed.

## 5. Find reference material

References are the examples of top-quality results the build will aim for. Good references are:

- **Proven by people who judge quality**: award sites, curated galleries, official showcases, top-ranked work in the field, work by known pros.
- **Close to the project**: same medium, same length or size, same audience.
- **Concrete**: something you can measure or look at, not a vibe.

Pick 3 to 5. For each, write one line on what to take from it. If the user gave references, those come first and override yours.

## 6. Safety gate (pass or fail)

A candidate that fails any of these is out, whatever its score. Say why in the notes.

- **Archived or abandoned**: archived repo, or no commits in 18 months with open breaking bugs.
- **No usable license**: no license file for code you would run or ship. Skills with no license are "use at your own risk"; flag them, and only pick one when nothing licensed comes close.
- **Unsafe install**: piping an unknown remote script into a shell, needs `sudo` with no clear reason, or asks for credentials it should not need.
- **Install reaches too far** (warn, do not reject): a setup command that installs into every AI agent on the machine, or runs the system package manager by itself. Use the install command that targets only the user's agent, and put that warning on the install line of the report.
- **Bad instructions**: a skill whose `SKILL.md` or scripts tell the agent to do things outside its stated purpose (send data somewhere, change unrelated files, turn off safety checks). Read the skill before recommending it.
- **Recent security trouble**: a hacked maintainer account, malware or a serious vulnerability in the last months. Reject unless the project has clearly fixed it, and say what you found.
- **Fake proof**: a huge, sudden star count with no real users or issues. The scout script flags repos gaining over 150 stars a day on average; check those on `star-history.com/#owner/name`. Fast growth alone is not a fail (popular launches grow fast), but it needs real users behind it.
- **Will not run here**: does not support the user's OS, or needs hardware or paid accounts the user does not have (say so; the user may still want it).

## 7. Score

Score every candidate that passed the gate. The maximum is 15 points.

**Fit (0 to 4)**: how closely it matches this project and direction.
- 4: built for exactly this, in this style or medium
- 2: general-purpose but handles it well
- 0: only loosely related

**Proof (0 to 3)**: stars, downloads and use, compared with others in the same niche (a 500-star Blender add-on can beat a 5,000-star web library).
- 3: top of its niche, widely used
- 2: well used
- 1: small but real
- 0: hardly used

**Freshness (0 to 2)**
- 2: pushed in the last 3 months
- 1: in the last 12 months
- 0: older

**Reviews (0 to 3)**: from step 3.
- 3: several independent real users show good results
- 2: some good reviews, or bugs get answered fast
- 1: nothing found either way
- 0: real users report it broken or harmful

**Headless fit (0 to 3)**: how well an AI agent can drive it with no screen.
- For **software**:
  - 3: a CLI or scripting API that runs headless, gives file or JSON output, and has an MCP server or clean docs
  - 2: a CLI or API, with some manual steps
  - 1: GUI-first, with partial scripting
  - 0: GUI-only or needs a login in a browser
- For **skills**:
  - 3: clean standard format (`SKILL.md` with frontmatter), installs with one command, and works in the user's agent
  - 2: needs small manual setup
  - 1: written for a different agent and needs adapting
  - 0: not really a skill (a prompt dump or a paid service wrapper)

**Tie-breaks, in order**: higher fit; already installed; better license (MIT, Apache or BSD over unclear); smaller on disk.

## 8. Pick the winner

- One winner per direction. Do not stack three skills that do the same job: they will fight each other.
- If the best score is under 8 out of 15, say "no strong option found" and offer the best one with a warning, or building without it.
- An installed option within 2 points of the winner usually wins, because it costs nothing to add. Say so.
- If two winners overlap in purpose (two UI design skills), keep the higher one and drop the other.

## 9. Notes to keep

Write a short scout log in the project (for example `docs/scout-log.md`), so the user can see the reasons and a later run can reuse them. For each direction:

- the date and the search words used
- the winner and its score breakdown (fit, proof, freshness, reviews, headless)
- the runner-up and why it lost
- anything that failed the safety gate, and why

Picks go stale. Re-scout if the log is older than about a month.
