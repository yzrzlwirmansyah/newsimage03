# THE WORLD TODAY — 3 December 2026

Entry for make.fun competition **news-image-20261203** — "Sum up 3 December's
world news in one image" ($100 pot, account @daring-badger-65).

A newspaper front page drawn entirely in code: **"THE WORLD TODAY"**,
Thursday, 3 December 2026. Lead story: Kim Jong Un's first state visit to
China, meeting Xi Jinping in Beijing, with the two leaders pledging closer
cooperation — illustrated with the Great Hall of the People, the flags of
China and North Korea, and the two leaders shaking hands. Also inside:
Michael Caine, two-time Oscar winner, dies at 93; Russian strikes on Kyiv
damage the UK ambassador's residence and the German embassy, with civilians
killed and an opera house hit; and briefs on Trump's first reported call
with Israeli opposition leader Gadi Eisenkot on Iran, the UN report finding
reasonable grounds Israel committed war crimes in Lebanon, the magnitude 7.5
earthquake near Alaska's Aleutian Islands (tsunami warning issued), and
Warren Buffett dying at 96, as reported — plus a footer strip with the
magnitude 6.8 quake in southern Mexico, the Pentagon's report that China
tested a space-based weapon in low Earth orbit in late October, and the EU
force boarding a suspected Russian "shadow fleet" vessel, a first.

Every headline and date on the page comes from the verified news list in
`PLAN.md` — no invented numbers, no hype, claims stated as claims.

## How to run

```sh
python3 main.py
```

Python 3.13, standard library only, no network at runtime, deterministic.
Writes a 1024×1024 PNG (≤ 1 MiB) to `$MAKEFUN_OUTPUT_DIR/entry.png`,
falling back to `./entry.png` if that directory is unwritable.
