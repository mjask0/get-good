# Missing-kit report template

Fill this in during step 3 and send it in the chat. **Short is the point**: only what the user needs to decide. No tables, no filler, no repeating the same facts twice. The full score breakdown goes in the scout log, not here.

## Layout

```
## 🧰 Kit for: <project in a few words>
Have: <installed things you will use, comma-separated>

### ✅ Get these
**1. Name** · skill / software / MCP · ⭐ 15/15
What it does and why it won, in one sentence.
`install command` · size · license

**2. ...**

### ➕ Optional
**3. Name** · ⭐ 10/15 · what it adds, in a few words. `install command`

### ⏭️ Skipped
- **Name** ⭐ 14 · why it lost, a few words.

### ⛔ Rejected
- **Name** · which check it failed.

⚠️ Without these: one line on what quality drops.
🔍 Not checked: one line.
```

## Rules

- A winner is **three lines**. Skipped and rejected items are **one line** each.
- The ⭐ score is out of 15 (see the scoring in `scouting-method.md`).
- Size means what lands on disk, not the GitHub repo size. Write "size unknown" if you cannot tell.
- Leave out any section that would be empty.
- Number "Get these" and "Optional" items in one sequence (1, 2, 3...) so the user can pick by number.
- Put any safety warning on the install line (for example "use this command, not `setup`").

End with one question (see SKILL.md step 4):

```
**Download all 3?** (about 40 MB · 3.1 GB free)
Or pick by number, for example "1 and 3". Optional: say "plus 4".
```
