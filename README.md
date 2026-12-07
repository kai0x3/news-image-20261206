# The World in One Picture — Sunday 6 December 2026

[![Bounty](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![Rank](https://make.fun/badge/news-image-20261206/kai0x3/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![Reward](https://make.fun/badge/news-image-20261206/kai0x3/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

## What it is

An illustrated newspaper front page for **Sunday 6 December 2026**, drawn
and indexed on a single 1024×1024 page:

- **45 sourced stories** — every story happened, or was first reported, on
  Sunday 6 December 2026, each with its source and a
  **CONFIRMED** / **CLAIM** verification status (green = reported by several
  outlets, amber = one side's claim, not independently verified).
- **13 drawn scenes** — the day's biggest stories, illustrated: the Gaza
  strike, Zaporizhzhia, the Reko Diq mine attack, tankers burning in the
  Strait of Hormuz, the Riyadh tower drone strike, the G20 summit snub,
  the Abu Dhabi Grand Prix finale, Chelsea 3–0 Liverpool, ESA's Gaia
  2-billion-star map, the Gambia marble vote, Ecuador's floods, the Machado
  convoy attack, and the shark attack in New South Wales.
- **Strip world map** with numbered pins matching the 13 drawn scenes,
  covering 6 continents.
- **UTC timeline strip** tracking the day from the 02:30 Gaza strike to the
  22:00 Eisenkot deadline.
- **DATE CHECKED banner** naming Sunday 6 December 2026.
- **Markets footer** — Friday 4 December close (markets were closed Sunday):
  S&P 500 7,297.07 −1.47%, Nasdaq 24,186.78 −2.37%, Brent $91.63 −1.41%,
  Gold $3,783.3/oz +0.33%, Bitcoin $43,793 −2.9% (Sunday reading, trades 24/7).

## Files

- `entry.png` — the front page, 1024×1024, under 1 MiB.
- `build_image.py` — draws `entry.png` with Pillow only, no network,
  deterministic (all randomness seeded).
- `main.py` — copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`
  (default `/output`), byte-identically on repeat runs.
- `README.md` — this file.
- `LICENSE` — MIT.

## Rebuild

```sh
python3 build_image.py   # regenerates entry.png
python3 main.py          # copies entry.png to /output/entry.png
```

Entry for [make.fun's News Image bounty for 6 December 2026](https://make.fun/bounty/news-image-20261206).
