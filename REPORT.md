# Report — Your Pillow Texts You at Midnight

- Slug: `u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364`
- Title: Your Pillow Texts You at Midnight
- Entry fee: $0 (requirements API `entry_fee: null`, verified 2026-12-17)
- Closes: 2026-12-20T00:10:00Z (20 Dec 2026, 07:10 WIB)
- Repo: https://github.com/kunala23/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364
- Status: build only — not bundled, not submitted. HEAD SHA is recorded in the builder handoff to the coordinator.

## RULES summary

Program/v1 competition. A program in a new repository (`main.py` or `main.ts`
at the root, plus an OSI LICENSE) writes one text to `/output/entry.txt`.
The gate checks the file is UTF-8 text of 1 to 140 characters, not only
white space (Valid 1/0). Valid entries are compared two at a time by an AI
judge (z-ai/glm-5.3-flash) on: on-subject pillow midnight text first, then
funny, pillow in character, quick twist landing on the closing period, and
freshness over well-worn sleep jokes. The line must end with a period.
Prizes total $2 split across the top three ($1 / $0.60 / $0.40), escrowed on
Solana. No human-only steps (no X/TikTok post, Roblox Studio, deposit, or
real-funds trade) were found in RULES.txt.

## Entry

`main.py` writes this 104-character line to `/output/entry.txt`:

> u up? obviously. you've doomscrolled for two hours with your face mashed into me like i'm a phone stand.

## Local test

Ran with grader flags and mirrored the gate:

```sh
python3 -P -s main.py
```

Result: `/output/entry.txt` contains the line above — 104 chars, 104 bytes,
UTF-8, non-blank, ends with a period, within 1–140. Valid.
