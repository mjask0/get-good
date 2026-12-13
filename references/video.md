# Video and editing projects

Shorts, trailers, ads, edits, motion graphics, captions, music videos, explainers.

## Usual directions

- Editing and assembly (cuts, timing, timeline)
- Sound (music choice, beat grid, sound effects, mix, loudness)
- Color (grade, LUTs, matching shots)
- Motion graphics and text (titles, captions, lower thirds)
- Footage and assets (stock video, music, sound effects with clear licenses)
- Voice (narration, voice clone, transcription)
- Critique (is it pro or is it slop?)
- Export (format, bitrate, platform specs)

## Search words

GitHub: `claude skill video editing`, `agent skill motion graphics`, `mcp server video`, `ffmpeg automation`, `scene detection`, `beat detection`, `auto captions whisper`, `topic:video-editing`.
X: `site:x.com "<tool>" edit made with`, `site:x.com ai video editing workflow`, `site:x.com "<skill>" short`.

## Headless fit for software

- Video work is easiest for an agent when every step is a command: FFmpeg (cut, mux, encode), code-based motion tools (video from code), Python analysis libraries, Blender in background mode.
- NLEs (DaVinci Resolve, Premiere, After Effects) are GUI-first. They score higher only with a scripting API the agent can call, or file-based exchange (OTIO, FCPXML, .jsx scripts, .cube LUTs).
- Prefer tools that output files the agent can check (frames, waveforms, JSON timings).
- The agent cannot hear audio. Sound choices need measurements (loudness, beat times) plus the user's ears.

## Standard apps to check

FFmpeg (headless), DaVinci Resolve (pro editor, scriptable in Studio), Kdenlive and Shotcut (free editors), Audacity (audio), OBS (screen capture), Blender (3D and VFX). Check these with `scripts/find_software.py` and score them even if no search returned them.

## Where proven references come from

- Work by known editors and studios in the same format (official launch trailers, award-winning ads, top creators in the niche).
- Platform specs: official upload guidelines for YouTube, TikTok, Instagram and X (resolution, length, loudness).
- The user's own favourite videos come first. Ask for 2 or 3 if none were given.

## Quality targets to take from references

- Average shot length and how it changes (fast sections against holds)
- Cuts on beats (how many cuts land within 1 or 2 frames of a beat)
- Intro length (seconds before the hook)
- Caption style (words per caption, size, position, safe areas)
- Loudness (for example around -14 LUFS for most streaming platforms)
- Color: contrast, saturation and skin tones compared with the reference
- No repeated shots, no default transitions, no generic sound effects

## Check in step 6

Extract frames and measure cut timings and loudness with code. If the scout found a video critique tool, run it against the references. Say plainly that you cannot hear the result and that still frames do not show motion; the user judges feel and sound.

## Example finds (scouted 2026-12-13; examples only, re-scout every time)

- Skills: `remotion-dev/skills` (skills for making video with code, about 9k stars, no license file found: flag it).
- Software: `FFmpeg/FFmpeg` (headless everything), `remotion-dev/remotion` (video from React code; its license has paid tiers for companies, check before use), `Breakthrough/PySceneDetect` (cut detection, BSD-3), `SYSTRAN/faster-whisper` (transcription for captions, MIT), `yt-dlp/yt-dlp` (download reference videos the user has the right to study).
