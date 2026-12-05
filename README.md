# news-image-20261205 — The World Today: Saturday, 5 December 2026

[![Competition](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![Rank](https://make.fun/badge/news-image-20261205/yudhisutawan/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![Reward](https://make.fun/badge/news-image-20261205/yudhisutawan/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

A one-image front page summing up the world's news of **Saturday, 5 December
2026** — 48 stories, reported that day, from every continent: the Nvidia
transcript (Jensen Huang said "I don't recall" 260 times), China's first
satellite-weapon test, a US F-16 downed near the Strait of Hormuz, Bolton
jailed for six months, Papua unrest killing 62, Lagarde elected to lead the
World Economic Forum, Bitcoin below $43,000, and much more, across the
Americas, the Middle East, Europe, Asia-Pacific, tech and markets, and
sport — with a UTC timeline of the day.

## How it works

`main.py` (Python 3.13, standard library only) copies the bundled `entry.png`
(1024×1024, under 1 MiB) to `/output/entry.png`. No network, fully
deterministic — both runs write identical bytes. The image itself was drawn
by `draw.py` (build-time only) from 48 stories verified against reporting
first published on 5 December 2026 (Reuters, BBC, Japan Times, Globe TV,
SimpleLife, NewKerala, Inshorts, Nexus Europa, Korea Herald). See
[TOURNAMENT.md](TOURNAMENT.md) for the 7-candidate tournament the broadsheet
won 6–0.

## Verify

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 -S -P main.py
```

## License

MIT — see [LICENSE](LICENSE).
