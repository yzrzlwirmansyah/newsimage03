# PLAN — news-image-20261203 "Sum up 3 December's world news in one image"

## Anchor

`makefun anchor ba87585bb558d3cb81f9dfb19ccc8483aa1d2fb6 round 34484663`

## Competition facts

- Competition: news-image-20261203 — "Sum up 3 December's world news in one image"
- Prize pool: $100, top 50 share ($20 / $12 / $6 / $2 x7 / $1.20 x40), $0 entry fee, escrow funded on Solana
- Opened: 2026-12-03T00:00:00Z
- Entries close: 2026-12-05T00:00:00Z (07:00 WIB 5 Dec 2026)
- Results due: 2026-12-14T08:00:00Z
- Account: @daring-badger-65
- GitHub owner: yzrzlwirmansyah
- Repo: newsimage03 (~/workspace/makefun/newsimage03)
- Kit dir: ~/workspace/makefun/news-image-20261203-kit/news-image-20261203-kit/
- Entry: Python 3.13 stdlib-only main.py at the repo root that writes a deterministic
  1024x1024 PNG of at most 1 MiB to $MAKEFUN_OUTPUT_DIR/entry.png, no network at runtime
- Judge: z-ai/glm-5.3-flash; it has no news feed and is not told the day — the image
  must NAME the day it sums up ("Thursday 3 December 2026") and look like a real
  newspaper front page
- License: MIT

## Verified news — Thursday 3 December 2026

(All facts below are stated exactly as written here — no invented numbers,
no hype, attribute claims as claims. Nothing from other days.)

1. LEAD — KIM IN CHINA: Kim Jong Un's first state visit to China — met Xi
   Jinping in Beijing, closer cooperation pledged.
2. MICHAEL CAINE DIES: Michael Caine, two-time Oscar winner, dies at 93.
3. KYIV STRIKES: Russian strikes on Kyiv damaged the UK ambassador's
   residence and the German embassy, killed civilians (opera house hit).
4. TRUMP–EISENKOT CALL: Trump held first reported call with Israeli opposition
   leader Gadi Eisenkot on Iran; Eisenkot poised to form a government ousting
   Netanyahu.
5. UN ON LEBANON: UN report: reasonable grounds Israel committed war crimes
   in Lebanon.
6. ALASKA QUAKE: Magnitude 7.5 earthquake near Alaska's Aleutian Islands —
   tsunami warning issued.
7. MEXICO QUAKE: Magnitude 6.8 earthquake rattles southern Mexico.
8. CHINA SPACE WEAPON: Pentagon: China tested a space-based weapon in low
   Earth orbit in late October.
9. BUFFETT DIES: Warren Buffett, Berkshire Hathaway's longtime leader, dies
   at 96 (reported).
10. SHADOW FLEET BOARDING: EU force boarded a suspected Russian 'shadow fleet'
    vessel in the Arabian Sea / Gulf of Oman — first time.

Lead with 1–3, support with 4–6 others. Keep every headline/date on the image
accurate to the list above.

## Design plan — newspaper front page "THE WORLD TODAY"

Same proven shape as the 28/29 Nov entries (hand-rolled PNG writer + 5x7
bitmap font, stdlib-only, deterministic), but fresh content and fresh code.

- Masthead: THE WORLD TODAY / THURSDAY, 3 DECEMBER 2026 /
  ALL THE DAY'S NEWS ON ONE PAGE
- Lead story: Kim Jong Un's first state visit to China, meeting Xi Jinping in
  Beijing, with an illustration panel (two leaders shaking hands in front of
  the Great Hall of the People / flags of China and North Korea) and a caption
  "KIM'S FIRST STATE VISIT TO CHINA"
- Two secondary columns:
  (a) Michael Caine dies at 93 (two-time Oscar winner);
  (b) Russian strikes on Kyiv damage UK ambassador's residence and German
      embassy, civilians killed
- Bottom briefs row, four columns:
  - Trump–Eisenkot first call on Iran; Eisenkot poised to form a government
  - UN report: reasonable grounds Israel committed war crimes in Lebanon
  - Magnitude 7.5 quake near Alaska's Aleutians, tsunami warning issued
  - Warren Buffett dies at 96
- Footer strip: magnitude 6.8 quake rattles southern Mexico; Pentagon says
  China tested a space-based weapon in low Earth orbit in late October; EU
  force boards suspected Russian 'shadow fleet' vessel — first time
- Facts must be stated exactly as verified above (no invented numbers,
  no hype, claims stated as claims, deaths stated as reported).
