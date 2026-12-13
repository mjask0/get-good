# get-good

**A skill for Claude Code, Codex, Cursor and other agents that finds the best tools for the job before it builds anything.**

[![Release](https://img.shields.io/github/v/release/mjask0/get-good)](https://github.com/mjask0/get-good/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![skills.sh](https://img.shields.io/badge/install-npx%20skills-black)](https://skills.sh)

AI agents usually build with whatever happens to be installed and whatever the model remembers. get-good flips that: first it scouts for the best skills, software and reference examples for your project, shows you what you're missing, and only then builds.

## Install

```bash
npx skills add mjask0/get-good
```

Works with most coding agents through the [skills CLI](https://skills.sh). For Claude Code by hand:

```bash
git clone https://github.com/mjask0/get-good ~/.claude/skills/get-good
```

## When it activates

- You ask the agent to build something real: a website, app UI, game feature, 3D model, video, document, CLI tool or dashboard
- You say "do it properly", "top quality", "no shortcuts" or "full potential"
- You ask "what am I missing?" or "what tools should I use?"

## Example prompts

```
Build a landing page for my game. Use get-good first.
```

```
I want to make a 60-second trailer. What tools am I missing?
```

```
Find the best skill and software for modeling low-poly props.
```

## How it works

1. **Split.** Breaks the project into parts (a video becomes editing, motion, sound, captions).
2. **Scout.** Searches GitHub, X, skills.sh, the MCP registry, npm, PyPI, Flathub, Hacker News, YouTube and your package managers, so it finds desktop apps like Blender as well as skills.
3. **Rate.** Scores every option out of 15: fit, proof (stars, installs, downloads), freshness, real reviews, and how well an agent can run it without a screen. Checks finalists for security problems.
4. **Report.** A short list: what you have, what to get, what it skipped and why.
5. **Ask once.** Download all, or pick by number. It never runs `sudo` for you.
6. **Build and check.** Builds with the kit, then checks the result against real reference examples.

## What's included

**Core** (`SKILL.md`): the six-step workflow.

**Scouting** (`references/scouting-method.md`): where to search, the 15-point rating, security checks.

**Project types** (`references/`): web/UI, video, 3D/Blender, game dev, writing/docs, CLI tools and data viz, each with what to search for, standard apps and quality targets.

**Scripts** (`scripts/`, no dependencies):
- `scout_github.py`: stars, activity, license and red flags for GitHub repos
- `scout_sources.py`: skills.sh installs, MCP registry, npm and PyPI downloads, Flathub installs, Hacker News
- `find_software.py`: checks installed apps and searches your package managers

## License

MIT
