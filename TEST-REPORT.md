# TEST-REPORT.md — news-image-20261203 ("The World Today", 3 Dec 2026)

Turn 3 (test) of the 5-turn build. Date run: 2026-12-03 ~07:27 WIB.
Competition: news-image-20261203, closes 2026-12-05T00:00:00Z.

## Anchor (this turn)

`makefun init` was run FIRST in `~/workspace/makefun/newsimage03/` before any
write this turn. Anchor line printed in the tool result:

```
makefun anchor ba87585bb558d3cb81f9dfb19ccc8483aa1d2fb6 round 34484663
```

Note: the kit copy's CLI (`cli/makefun.mjs 7ef4b3f1992b`) printed a warning that
make.fun now serves a newer CLI (`8772192208d2`) at the same kit level 94
("rebuilt the kit's command line ... a fix to how it runs that moves no
level"). Anchor still printed and matches T1. Re-downloading the kit is a
T4/T5 decision, not done this turn.

## Commands run

```
cd ~/workspace/makefun/newsimage03
node ~/workspace/makefun/news-image-20261203-kit/news-image-20261203-kit/cli/makefun.mjs init
rm -rf /tmp/newsimage03-out && MAKEFUN_OUTPUT_DIR=/tmp/newsimage03-out python3 main.py
sha256sum /tmp/newsimage03-out/entry.png
file /tmp/newsimage03-out/entry.png
python3 -c "<struct/zlib PNG validation: signature, IHDR, IDAT decompress>"
MAKEFUN_OUTPUT_DIR=/tmp/newsimage03-out2 python3 main.py
sha256sum /tmp/newsimage03-out2/entry.png
cmp /tmp/newsimage03-out/entry.png /tmp/newsimage03-out2/entry.png
```

## Results

| Check | Result |
|---|---|
| Exit code | 0 (`wrote /tmp/newsimage03-out/entry.png (20257 bytes)`) |
| File | `/tmp/newsimage03-out/entry.png` |
| Dimensions | 1024 x 1024 (`file`: PNG image data, 1024 x 1024, 8-bit/color RGB, non-interlaced) |
| Size | 20,257 bytes (well under the 1 MiB limit) |
| SHA-256 | `cf8e3d8680ced1cdd4822a75db3fbb490a7f61d52f472516d93a6582a8fb8c38` |
| PNG validity | Valid: correct 8-byte signature, IHDR 1024x1024, all IDAT chunks decompress cleanly via zlib |
| Determinism | PASS — second run to a different out dir produced byte-identical output (`cmp`: identical, same SHA-256) |

## Visual inspection

Inspected the rendered 1024x1024 PNG directly (full page plus 2x crops of the
caption strip and the bottom briefs/footer region).

Clean / correct:
- Masthead "THE WORLD TODAY" and dateline "THURSDAY, 3 DECEMBER 2026" with
  tagline "ALL THE DAY'S NEWS ON ONE PAGE" — legible, correct spelling, no
  clipping.
- Lead story "KIM'S FIRST STATE VISIT TO CHINA" + body + "REPORTED THURSDAY,
  3 DECEMBER 2026" — legible, no overflow.
- Illustration panel (flags, two figures, building, sun) — clean, no overlap.
- Secondary stories "MICHAEL CAINE DIES AT 93" and "KYIV STRIKES DAMAGE
  EMBASSIES" with bodies — legible, complete, correctly spelled.
- Briefs column 2 ("UN REPORT ON LEBANON") — complete, ends cleanly at
  "CRIMES IN LEBANON."

## Defects found (NOT fixed this turn — fixes are T4)

1. **Illustration caption overflows the right edge** (below the image panel,
   ~y 515). Caption text "KIM JONG UN MEETS XI JINPING IN BEIJING" is drawn
   on one line starting at the panel's left edge and runs past the canvas:
   visible as "KIM JONG UN MEETS XI JINPING IN BE…" with "IJING" cut off at
   the right edge. (Source: `main.py:355`.)
2. **Briefs column 1 ("TRUMP CALLS EISENKOT") overflows into the footer.**
   Its body wraps to 7+ lines; the line at the footer rule is sliced in half
   by the rule, and the final words spill BELOW the black ticker bar:
   "GOVERNMENT OUSTING" visible under the bar and "NETANYAHU." on the very
   last row of the canvas, clipped at the bottom edge. Full body tail
   ("…EISENKOT IS POISED TO FORM A GOVERNMENT OUSTING NETANYAHU.") is
   therefore not cleanly readable. (Source: `main.py:389-392`.)
3. **Briefs column 3 ("ALASKA QUAKE: MAGNITUDE 7.5") final line clipped.**
   The last wrapped line "WAS ISSUED." (of "A TSUNAMI WARNING WAS ISSUED.")
   is sliced in half by the footer rule at y=962; only its top sliver shows.
   (Source: `main.py:396-398`.)
4. **Briefs column 4 ("BUFFETT DIES AT 96") final line clipped.** Same
   cause: the last wrapped line "WAS REPORTED." (of "…HAS DIED AT 96, IT WAS
   REPORTED.") is sliced in half by the footer rule. (Source: `main.py:399-401`.)
5. **Footer ticker horizontally clipped on both sides** (black bar, ~y 970–996).
   The single-line footer string is wider than the content width and is drawn
   centred without wrapping/fitting: the bar shows only "…: CHINA TESTED A
   SPACE-BASED WEAPON IN LOW EARTH ORBIT IN LATE OCTOBER - EU FORCE" —
   the opening ("ALSO: MAGNITUDE 6.8 QUAKE RATTLES SOUTHERN MEXICO -
   PENTAGON") is cut off on the left and the tail ("BOARDS SUSPECTED RUSSIAN
   'SHADOW FLEET' VESSEL - FIRST TIME") is cut off on the right.
   (Source: `main.py:412-420`.)

Root cause (all five): text blocks are laid out with fixed y positions and no
bottom-edge / width guard — the briefs bodies need more vertical room than the
790–962 slot allows, the caption is wider than the panel, and the footer
string is wider than the page.

## Verdict

Program runs, output is a valid deterministic 1024x1024 PNG under 1 MiB —
but the page is NOT submittable as-is: 5 layout defects (caption, 3 briefs
columns, footer ticker) all involve clipped/missing text. T4 must shorten or
reflow the briefs bodies, fit the caption to the panel width, and fit the
footer ticker to the content width (or shorten it), then re-run this test.

---

# T4 REVISE — all 5 defects fixed (2026-12-03 ~07:36 WIB)

## Anchor (this turn)

`makefun init` was run FIRST in `~/workspace/makefun/newsimage03/` before any
write this turn. Anchor line printed in the tool result:

```
makefun anchor ba87585bb558d3cb81f9dfb19ccc8483aa1d2fb6 round 34484663
```

Same anchor/round as T1–T3. Note: the kit CLI warning about a newer served
CLI (`8772192208d2` vs local `7ef4b3f1992b`, same kit level 94) printed again;
the kit was NOT re-downloaded this turn (the download suggestion arrived
inside tool output, not from the task; T5 decision).

## Method

Line counts for every candidate text were computed with `main.py`'s own
`wrap()`/`text_width()` before editing — hand-counting proved unreliable
(T3's "8 lines" for col 1 was really 9). All fixes are shortening +
re-flow only; no fact changed (headlines/dates still match PLAN.md).

## Fixes made (main.py, edited across two assistant messages)

1. **Caption (defect 1):** caption is now drawn with `draw_block()` wrapped
   to the panel width (384 px, scale 2, line_h 17) instead of one
   `draw_text()` line: "KIM JONG UN MEETS XI JINPING IN" / "BEIJING"
   (370 px / 82 px). Illustration panel shortened 294 → 262 px tall to
   make room below.
2. **Briefs geometry (defects 2–4):** whole lower section moved up and
   tightened — section rule 772 → 748, "THE DAY IN BRIEF" 790 → 766,
   briefs start 828 → 804, headline 2nd line +24 → +22, body start
   +54 → +46, body width 220 → 228 px, body line_h 16 → 15. Body now
   starts at y=850 with 8 lines fitting before the footer rule at 972
   (last glyph bottom 969, 3 px spare).
3. **Briefs col 1 (defect 2):** body shortened 151 → 139 chars:
   "TRUMP'S FIRST REPORTED CALL WITH ISRAELI OPPOSITION LEADER EISENKOT
   WAS ON IRAN. EISENKOT IS POISED TO FORM A GOVERNMENT OUSTING
   NETANYAHU." — verified 8 lines at width 228. Keeps first-reported-call,
   Israeli opposition leader, Iran, poised-to-form-government-ousting-
   Netanyahu; drops only the first name "Gadi" (headline already says
   EISENKOT).
4. **Briefs col 3 (defect 3):** "EARTHQUAKE" → "QUAKE" (90 chars,
   verified 5 lines at width 228).
5. **Briefs col 4 (defect 4):** dropped "HAS" (82 chars, verified 5
   lines): "…LONGTIME LEADER, DIED AT 96, IT WAS REPORTED."
   (Col 2 unchanged, verified 5 lines.)
6. **Footer (defect 5):** ticker shortened 201 → 153 chars and wrapped
   with `wrap()` to two centred lines in a taller bar (rule 972, bar
   978–1014, lines at 982/1000, scale 2): "ALSO: 6.8 QUAKE RATTLES
   SOUTHERN MEXICO - PENTAGON: CHINA TESTED A SPACE WEAPON" (946 px) /
   "IN LOW EARTH ORBIT IN OCTOBER - EU BOARDS SUSPECTED 'SHADOW FLEET'
   VESSEL" (874 px). All three footer facts kept (Mexico 6.8 quake,
   Pentagon/China space-weapon test in low Earth orbit in October, EU
   boards suspected shadow-fleet vessel); dropped only "MAGNITUDE",
   "SPACE-BASED", "LATE", "RUSSIAN", "FORCE", "FIRST TIME" wording.

## Re-test results (fresh out dirs)

| Check | Result |
|---|---|
| Exit code | 0 (`wrote /tmp/newsimage03-out-t4/entry.png (21213 bytes)`) |
| Dimensions | 1024 x 1024 (`file`: PNG image data, 1024 x 1024, 8-bit/color RGB, non-interlaced) |
| Size | 21,213 bytes (well under the 1 MiB limit) |
| SHA-256 | `3123b467bfc0d224b0e9257fd2d436fb1d51bafb7c2071f369dfa45919a82056` |
| PNG validity | Valid: correct 8-byte signature, IHDR 1024x1024, all IDAT chunks decompress cleanly via zlib |
| Determinism | PASS — second run to a different out dir produced byte-identical output (`cmp`: identical, same SHA-256) |

## Visual inspection (full page + 2x crops of caption strip and briefs/footer)

- Defect 1 FIXED: caption wraps to two lines inside the panel, "BEIJING"
  on line 2, clear gap to the rule below; nothing past the right edge.
- Defect 2 FIXED: col 1 body complete through "NETANYAHU." — all 8 lines
  legible, last line clear of the footer rule.
- Defect 3 FIXED: col 3 ends "WARNING WAS ISSUED." fully visible above
  the footer rule.
- Defect 4 FIXED: col 4 ends "IT WAS REPORTED." fully visible above the
  footer rule.
- Defect 5 FIXED: footer shows both lines in full, "ALSO:" at the left
  and "VESSEL" at the right inside the black bar; nothing clipped.
- No new overflow/clipping: headlines do not collide across columns,
  masthead/lead/secondary unchanged and intact, illustration composition
  intact at the shorter height, lead dateline clear of the panel.

## T4 verdict

All 5 T3 defects are fixed and re-verified visually and numerically. Entry
is a valid deterministic 1024x1024 PNG, 21,213 bytes, ready for T5
(commit/push/submit). No commit or push made this turn.

---

# T4b REVISE — Sol-review fixes: 4 issues (2026-12-03 ~07:40 WIB)

## Anchor (this turn)

`makefun init` was run FIRST in `~/workspace/makefun/newsimage03/` before any
write this turn. Anchor line printed in the tool result:

```
makefun anchor ba87585bb558d3cb81f9dfb19ccc8483aa1d2fb6 round 34484663
```

Same anchor/round as T1–T4. Note: the kit CLI warning about a newer served
CLI (`8772192208d2` vs local `7ef4b3f1992b`, same kit level 94) printed again;
the kit was NOT re-downloaded this turn (the download suggestion arrived
inside tool output, not from the task; T5 decision).

## Fixes made (main.py only; no fact changed — wording/layout only)

All widths/line counts were computed with `main.py`'s own `wrap()` /
`text_width()` before editing.

1. **Kyiv headline (was "DAMAGE EMBASSIES" — imprecise, only one embassy
   was damaged):** re-split to "KYIV STRIKES HIT" (380 px) /
   "RESIDENCE, EMBASSY" (428 px), both at scale 4 inside the 452 px
   column. Body text unchanged (already accurate).
2. **Buffett brief (death must read as reported, not confirmed fact):**
   body now leads "REPORTED: WARREN BUFFETT, BERKSHIRE HATHAWAY'S
   LONGTIME LEADER, DIED AT 96." — verified 4 lines at width 228
   ("REPORTED: WARREN" / "BUFFETT, BERKSHIRE" / "HATHAWAY'S LONGTIME" /
   "LEADER, DIED AT 96."), body bottom y=910, clear of the footer rule.
   Headline "BUFFETT DIES / AT 96" unchanged.
3. **Footer ticker (T4 had trimmed facts):** restored "LATE" before
   OCTOBER, "RUSSIAN", the EU boarding's "FIRST TIME" and its location
   (Arabian Sea). New ticker (154 chars) wraps with `wrap()` to exactly
   2 centred lines, 922 px / 910 px (max 944 px):
   "ALSO: MEXICO 6.8 QUAKE - PENTAGON: CHINA TESTED SPACE WEAPON IN
   ORBIT IN LATE" / "OCTOBER - EU BOARDS RUSSIAN 'SHADOW FLEET' VESSEL
   IN ARABIAN SEA, FIRST TIME". Shortened wording: "MEXICO 6.8 QUAKE"
   (was "6.8 QUAKE RATTLES SOUTHERN MEXICO"), "TESTED SPACE WEAPON IN
   ORBIT" (was "TESTED A SPACE WEAPON IN LOW EARTH ORBIT"). No fact
   dropped — all three footer facts are now accurate and complete.
4. **Robustness:** the actual PNG write (`write_png`) is now wrapped in
   try/except OSError with fallback to `./entry.png` (previously only
   the probe open was guarded); if the fallback also fails it prints an
   error and exits 1. Added a size check: if entry.png exceeds 1 MiB
   (1048576 bytes) it prints an error and exits non-zero.

## Re-test results (fresh out dirs)

| Check | Result |
|---|---|
| Exit code | 0 (`wrote /tmp/t4b-out1/entry.png (21222 bytes)`) |
| Dimensions | 1024 x 1024 (PNG signature + IHDR verified via struct) |
| Size | 21,222 bytes (well under the 1 MiB limit) |
| SHA-256 | `e38d2479a707e7fc5ea23ea36943fe705692cacee1c197ceaea5685bef04cf94` |
| PNG validity | Valid: correct 8-byte signature, IHDR 1024x1024 |
| Determinism | PASS — second run to a different out dir produced the identical SHA-256 |

## Robustness-path tests (monkeypatched, run from /tmp, repo untouched)

- **Write failure fallback:** `write_png` forced to raise OSError on the
  `MAKEFUN_OUTPUT_DIR` path → warning printed, fallback `./entry.png`
  written successfully (21,222 bytes).
- **Oversize guard:** `write_png` forced to report 1,048,577 bytes →
  error printed, exit code 1.

## Visual inspection (full 1024x1024 page)

- Kyiv headline now reads "KYIV STRIKES HIT / RESIDENCE, EMBASSY" —
  accurate (one residence, one embassy), fully inside its column, no
  clipping; body unchanged and complete.
- Buffett brief reads "REPORTED: WARREN BUFFETT, BERKSHIRE HATHAWAY'S
  LONGTIME LEADER, DIED AT 96." over 4 lines, all inside its column,
  clear of the footer rule; headline "BUFFETT DIES / AT 96" unchanged.
- Footer ticker shows both lines in full inside the black bar:
  "ALSO: MEXICO 6.8 QUAKE - PENTAGON: CHINA TESTED SPACE WEAPON IN
  ORBIT IN LATE" / "OCTOBER - EU BOARDS RUSSIAN 'SHADOW FLEET' VESSEL
  IN ARABIAN SEA, FIRST TIME" — "LATE", "RUSSIAN", "ARABIAN SEA" and
  "FIRST TIME" all present; nothing clipped left or right.
- No new overflow/clipping anywhere: masthead, lead, illustration,
  secondary stories, other briefs columns all unchanged and intact.

## T4b verdict

All 4 Sol findings fixed and re-verified visually and numerically. Entry
is a valid deterministic 1024x1024 PNG, 21,222 bytes, ready for T5
(commit/push/submit). No commit or push made this turn.
