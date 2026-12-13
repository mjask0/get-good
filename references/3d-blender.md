# 3D, Blender and VFX projects

Models, props, characters, environments, rigs, animation, renders, VFX shots, game-ready assets.

## Usual directions

- Modeling (shape, topology, polycount budget)
- Materials and textures (PBR, UVs, baking)
- Rigging and animation
- Lighting and rendering
- VFX and compositing
- Export to a target (game engine, web, print)
- Reference gathering (photos, model sheets, every angle)

## Search words

GitHub: `blender mcp`, `blender python automation`, `claude skill blender`, `agent skill 3d modeling`, `gltf validator`, `topic:blender-addon <need>`, `procedural <thing> blender`.
X: `site:x.com blender mcp result`, `site:x.com "<addon>" blender`, `site:x.com claude blender`.

## Headless fit for software

- Blender scores 3 when run in background mode: `blender -b --factory-startup --python-exit-code 1 -P script.py -- args`. Every step is a Python script the agent can repeat.
- A Blender MCP server lets the agent work in a live Blender window. It helps for quick looks, but scripts in background mode are easier to repeat and check.
- Add-ons that only work through panels and buttons score 1 unless they expose Python operators.
- Prefer formats the agent can inspect: glTF or GLB (with a validator), FBX for engines that need it.

## Standard apps to check

Blender (headless with `-b`), Krita or GIMP (textures), ArmorPaint (3D texture painting), the target engine itself for import tests. Check these with `scripts/find_software.py` and score them even if no search returned them.

## Where proven references come from

- Free asset libraries with clear licenses: Poly Haven (CC0 HDRIs, textures, models), ambientCG (CC0 materials).
- Artist portfolios and showcases (ArtStation, Sketchfab staff picks) for the quality target, never to copy.
- Real-world photos of the object from many angles, and model sheets (front, side, back, top, 3/4).
- The target engine's own asset guidelines (triangle budgets, texture sizes, scale and pivot rules).

## Quality targets to take from references

- Triangle count within budget, with the reason for the budget
- Silhouette match from front, side and 3/4 views
- Texel density and texture size
- Real wear and detail where the reference has it (nothing looks brand new unless it should)
- No clipping between parts, clean joins, correct scale and pivot
- Renders: lighting setup, exposure, and color matched to the reference

## Check in step 6

Render quick flat previews from several angles, place them next to the references, count triangles and check scale with a script, and validate the exported file. Look at every joint and close-up, not just the hero angle.

## Example finds (scouted 2026-12-13; examples only, re-scout every time)

- Software: Blender (`blender/blender` mirror on GitHub), `ahujasid/mcp-for-blender` (Blender MCP server; the old name `blender-mcp` now redirects here). Hacker News reported its maintainer's GitHub account was hacked in August 2026: run the security check before recommending it, `KhronosGroup/glTF-Validator` (checks exported glTF files, Apache-2.0).
