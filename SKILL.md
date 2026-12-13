---
name: get-good
description: Before building anything non-trivial, find the best skills, software and references for the job, show a short report of what is missing, ask once before downloading, then build at full quality and check the result. Use whenever the user asks to build, make, design, render, edit or ship something (website, UI, app, game, game feature, 3D model, video, animation, document, CLI tool, dashboard, chart), or says "top quality", "do it properly", "no shortcuts", "full potential", "what am I missing", "what tools should I use" or "find the best skill for this".
license: MIT
---

# Get Good

Most weak AI output comes from making do: building with whatever is already installed and whatever the model remembers. This skill changes the order of work. **First find the best kit, then build.**

The kit is never a fixed list. Skills and tools change every month, so the agent scouts live each time and picks the best one for *this* project.

## The workflow

Run these six steps in order. Tell the user which step you are on, in one line.

1. Classify the project
2. Scout the best skills, software and references (live search)
3. Write the missing-kit report
4. Offer the downloads: all, or pick which
5. Build at full potential
6. Check against the references

Small, obvious tasks (rename a file, fix a typo) do not need this skill. Skip it when the whole job is a few minutes.

---

## Step 1: Classify the project

Pick the closest type and read its reference file. A project can be more than one type (a game trailer is game dev plus video); read each one that applies.

- Websites, web apps, UI, landing pages, design systems: `references/web-ui.md`
- Video, editing, shorts, trailers, motion graphics, captions: `references/video.md`
- 3D models, Blender, rendering, VFX, rigging: `references/3d-blender.md`
- Games, game features, Roblox, Unity, Godot, game UI: `references/game-dev.md`
- Writing, docs, READMEs, articles, scripts, copy: `references/writing-docs.md`
- CLI tools, scripts, libraries, APIs, MCP servers, automation: `references/cli-tools.md`
- Charts, dashboards, data analysis, reports with numbers: `references/data-viz.md`

Then break the project into **directions**: the separate parts that each need their own best tool or skill. A short video might split into editing, color, sound, captions and critique. Each type file lists the usual directions. Write the list down in one short line per direction.

## Step 2: Scout (live search)

For **each direction**, find candidates in three groups:

- **Skills**: agent skills or plugins that teach the agent the craft (for example a UI design skill or an anti-slop writing skill).
- **Software**: programs, libraries, MCP servers and CLIs that do the work.
- **References**: proven examples of top-quality results to aim for (pro work, official examples, award winners, well-known repos).

Follow `references/scouting-method.md` exactly. It gives the search steps for GitHub, X and other sources, the scoring rules, and the safety gate. In short:

- Search GitHub with `scripts/scout_github.py` (stars, last activity, license, age, red flags, and whether a repo holds a `SKILL.md`).
- For apps (Blender, Krita, Godot...), also search the package managers with `scripts/find_software.py` and check the standard apps for the field: big apps are often not on GitHub.
- Search beyond GitHub with `scripts/scout_sources.py` (skills.sh installs, the MCP registry, npm, PyPI, Flathub, Hacker News), and with web searches of YouTube, Reddit, AlternativeTo and the field's own places.
- Search X (Twitter) and those places for real people's reviews, and check every finalist for security trouble.
- Score each candidate on: **fit** to this project, **proof** (stars, downloads), **freshness**, **reviews**, and for software, **headless fit** (can an AI agent drive it with no screen: CLI, API, MCP, scripting).
- Any candidate that fails the safety gate is out, whatever its score.
- Pick **one winner per direction**. Keep the runner-up in your notes in case the winner fails.

Before searching, check what is **already installed** (see "Check what is installed" in the scouting method). An installed tool that scores close to the winner is usually the better pick, because it costs nothing to add.

Never recommend anything you did not look up in this session. Memory is not proof.

## Step 3: The missing-kit report

Write the report in the layout of `references/missing-kit-template.md`. Keep it short:

- **Have**: one line of installed things you will use.
- **Get these**: each winner in three lines (name, kind and score out of 15; what it does and why it won; install command, size, license).
- **Optional**, **Skipped** and **Rejected**: one line each, with the score or the reason. Showing these lets the user overrule you.
- One line each for what quality drops without the kit, and what you did not check.

No tables, no filler. The full score breakdown goes in the scout log, not the report.

## Step 4: Offer the downloads

End the report with **one** question: download everything in "Get these", or pick which ones. For example:

> **Download all 3?** (about 40 MB, 3.1 GB free)
> Or pick by number, for example "1 and 3". Optional items: say "plus 4".

- Number the items in the report so the user can pick by number.
- Before asking, check free disk space (`df -h` on the target drive) and put the total size in the question. If space is tight, say so.
- "All" means the items in "Get these" only. Optional and skipped items need the user to name them.
- Then install the chosen items one after another, one line each saying what is being installed. Report what worked and what failed.
- **Apps from the system package manager** need admin rights (`sudo`). Never run `sudo` yourself: give the user the exact command to run (for example `sudo pacman -S krita`). Where a per-user install exists (for example `flatpak install --user flathub org.kde.krita`), offer it, since you can run that one without admin rights after the user says yes.
- Skills, npm, pip and uv tools install per user, so you can run those yourself once the user has said yes.
- Before installing a **skill**, read its `SKILL.md` and any scripts it ships. Skills are instructions the agent will follow, so a bad one can do harm. Tell the user you read it and anything odd you saw.
- Never use `sudo`, never pipe an unknown script into a shell, never enter API keys or passwords for the user. If a tool needs a key, tell the user which environment variable to set and let them do it.
- If the user says "install everything" or "your call", that approval covers the items in the report, not new ones you find later.

If the user declines an item, use the runner-up or the best installed option, and say what quality you expect to lose.

## Step 5: Build at full potential

- **Load the winning skills first** and follow their instructions. They usually know the craft better than general knowledge.
- **Study the references before building.** Write down 3 to 6 concrete targets taken from them (for example: "cuts land on the beat", "body text 16 to 18 px with 1.5 line height", "under 4,000 triangles", "first screen loads in under 2 s"). These targets become the check in step 6.
- Build the real thing, not a demo of it. Avoid placeholder content, default styles, generic fonts, stock layouts and "lorem ipsum" unless the user asked for a draft.
- Drive software headlessly where possible (CLI flags, scripts, MCP tools) so every step can be repeated and checked.
- Say plainly what stage the work is at: "first draft" or "finished, ready for your review".

## Step 6: Check against the references

- Go through each target from step 5 and mark it **passed**, **failed** or **not checked**. Measure with code where you can (sizes, timings, contrast ratios, test runs, file stats). Look at rendered output where a picture matters.
- Run the review or critique mode of any winning skill or tool (for example a design critique, a writing anti-slop pass, a code-quality review, a video critic).
- Fix what failed, then check again. Stop when the targets pass or a fix needs the user's decision.
- Report honestly: what passed, what failed, what you could not sense (you cannot hear audio, and still frames do not show motion), and what only the user can judge.

---

## Rules that always apply

- Live search beats memory. Every pick in the report was looked up in this session, with the date.
- One question at a time. Recommendation first.
- Nothing is installed, downloaded, published or pushed without the user's OK.
- Never claim something is impossible before checking docs and tools.
- Say what you checked and what you did not.
