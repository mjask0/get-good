# Game development projects

Games, game features and systems, game UI, levels and maps, Roblox, Godot, Unity, web games.

## Usual directions

- Engine and project tooling (sync, build, lint, format, tests)
- Gameplay systems (movement, combat, inventory, saving)
- Networking and security (server-authoritative logic, anti-exploit)
- Game UI and HUD
- Level and world building
- Art pipeline (models, animation, VFX; see `references/3d-blender.md`)
- Sound
- Performance on low-end devices (phones)
- Trailer and store assets (see `references/video.md`)

## Search words

GitHub: `<engine> mcp server`, `claude skill <engine>`, `agent skill game dev`, `<engine> framework <system>`, `topic:roblox <need>`, `topic:godot <need>`, `<engine> unit testing`.
X: `site:x.com "<engine>" ai agent workflow`, `site:x.com "<tool>" <engine> devs`, plus the engine's own forum (for example the Roblox DevForum or Godot forums).

## Headless fit for software

- Code should live in files under version control and sync into the engine (for Roblox, a file-sync tool), so the agent edits files instead of clicking in the editor.
- Linters, formatters and test runners that work from the command line score 3.
- An engine MCP server lets the agent read the scene, run play tests and take screenshots. Check that it is the current official one: projects move, and old repos get archived.
- Visual editors and plugin panels score 1 unless they can be scripted.

## Standard apps to check

The engine (Roblox Studio, Godot, Unity, Unreal), Blender for assets, Audacity for sound, the engine's command-line tools. Check these with `scripts/find_software.py` and score them even if no search returned them.

## Where proven references come from

- Top games in the same genre (study the feel, loops, UI layout and pacing, never copy assets or names).
- The engine's official docs, best-practice pages and sample projects. Engines change fast; check the current docs, not memory.
- Talks and postmortems from studios (GDC, devlogs) for systems design.

## Quality targets to take from references

- Time to fun: seconds before the player does the core action
- Input feel: response time, animation cancel windows, camera behaviour
- UI: readable on a phone, safe areas, works with touch, mouse and gamepad
- Frame rate on a low-end device, memory, network traffic per player
- Server checks for every client request (no trusting the client)

## Check in step 6

Run the linters and tests, run one short scripted check per mechanic in the engine, take screenshots only where a look matters, and hand the playtest (the feel) to the user. Say what was not tested (multiplayer, real phones, controllers) unless you tested it.

## Example finds (scouted 2026-12-13; examples only, re-scout every time)

- Roblox tooling: `rojo-rbx/rojo` (file sync), `JohnnyMorganz/StyLua` (formatter), `Kampfkarren/selene` (linter), `lune-org/lune` (run Luau tests outside Studio), all MPL-2.0.
- Engines and MCP: `godotengine/godot` (MIT), `CoplayDev/unity-mcp` (Unity MCP server, about 17k stars, MIT).
- Gate example: `Roblox/studio-rust-mcp-server` was **archived** on that date. An archived repo fails the safety gate; look for where the project moved instead.
