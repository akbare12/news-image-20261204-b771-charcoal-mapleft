# Friday 4 December 2026 — The World in One Day

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/akbare12/news-image-20261204-b771-charcoal-mapleft/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/akbare12/news-image-20261204-b771-charcoal-mapleft/reward.svg)](https://make.fun/bounty/news-image-20261204)

A single 1024×1024 image summarising Friday 4 December 2026: 31 stories —
3 hero panels, 10 scene cards pinned on a world map (stories 1–13), and an
18-line ALSO band (14–31). Charcoal edition with a yellow masthead, map on
the left, heroes on the right, cream ALSO band across the middle and the
scene cards below.

Every story carries its sources. Earlier events keep their original dates,
the Hormuz tanker story is labelled as an unverified claim, and a DATE
CHECK footer names the 3 December stories deliberately excluded.

## How it works

- `gen.py` renders `entry.png` at build time with Pillow.
- `main.py` is standard-library only: it copies `entry.png` into
  `$MAKEFUN_OUTPUT_DIR` (default `out/`).

Run `python3 gen.py` to re-render the image, then `python3 main.py` to
stage it into the output directory.
