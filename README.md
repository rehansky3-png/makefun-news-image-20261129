# THE WORLD — Sunday 29 November 2026

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/rehansky3-png/makefun-news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/rehansky3-png/makefun-news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

A one-page newspaper front page summing up the world's news of Sunday
29 November 2026, drawn entirely in code.

See the bounty: https://make.fun/bounty/news-image-20261129

## What the page shows

- **Masthead** — "Sunday 29 November 2026" with the day's three big
  threads: Spain's snap election, Pakistan sending troops to Saudi
  Arabia, and Myanmar jets bombing a wedding, killing 21.
- **3 illustrated lead panels** — the Spanish ballot box, the desert
  convoy to Saudi Arabia, and the Myanmar pagoda at dusk.
- **The day in figures** — the 5.0 California quake; 10 killed and 110
  wounded in the Afghanistan school blast; 21 killed at the Myanmar
  wedding; 34 dead in the Ecuador El Niño floods; Buffett's $11.4bn
  transfer; 1,000,000 SpaceX satellites approved.
- **World map** — 10 pins, from Madrid and Kyiv to Riyadh, Kabul and
  California.
- **More from around the world** — 27 more stories, from the Starlink
  report and the United Fidelity Bank closure to the Davis Cup final
  and the Character.AI data sale fight.

30 stories in total, every one of them reported on Sunday 29 November
2026. Sources are named in the footer.

## How it is built

`main.py` draws the whole front page with Pillow: the masthead, the
three lead panels (illustrated in code), the figures strip, a world map
rendered from simplified land polygons with the day's places pinned,
and the 27-story grid. Running it writes `entry.png` (1024x1024) to
the output directory — no network, no randomness, byte-identical on
every run.

```
python3 main.py [output_dir]   # default output dir: /output
```
