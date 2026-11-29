# The World Today — 29 November 2026

[![news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/c/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/asfel307/news-image-20261129/rank.svg)](https://make.fun/c/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/asfel307/news-image-20261129/reward.svg)](https://make.fun/c/news-image-20261129)

A one-page newspaper front page summing up the world news of
**Sunday, 29 November 2026** in a single 1024×1024 image.

## The six stories

1. **Spain votes in snap election as right eyes majority** (lead story) —
   More than 38.6 million Spaniards are eligible to vote in the general
   election. Polls put Alberto Núñez Feijóo's conservative People's Party
   ahead of Pedro Sánchez's Socialists, but likely needing far-right Vox to
   govern. *Source: Reuters.*
2. **US envoys meet Putin in Moscow** — Jared Kushner and Steve Witkoff
   held talks with Vladimir Putin after US-mediated negotiations in Abu
   Dhabi. Europe will join the next round, and both sides agreed to work
   toward the war's largest prisoner exchange. *Sources: Reuters, NBC News.*
3. **Airstrikes kill at least 30 in Myanmar** — Military jets struck a
   wedding venue in Moe Bye, killing 21 people including five children, and
   hit a market in Rakhine State. *Sources: Reuters, RTM World.*
4. **Pakistan sends army troops to Saudi Arabia** — Pakistan will deploy
   army troops to Saudi Arabia under a new defence pact, the military's
   ISPR said on Sunday, after a send-off ceremony in Rawalpindi. The move
   follows Houthi attacks on Saudi infrastructure. *Source: Reuters.*
5. **Black Friday sales hit record $13.1 billion** — US online spending rose
   11% on Black Friday to a record $13.1 billion, Adobe Analytics data
   showed. *Sources: Reuters, Adobe Analytics.*
6. **Netanyahu offers unity government to rival Eisenkot** — Caretaker
   Prime Minister Benjamin Netanyahu said he would let opposition leader
   Gadi Eisenkot lead a rotating unity government first, as coalition talks
   face a December 6 deadline. *Source: Reuters.*

All events were reported on 29 November 2026.

## How to run

Render the image (requires Pillow):

```sh
python3 render.py
```

This writes `entry.png` (1024×1024, deterministic — rendering twice
produces byte-identical output).

Copy it to the output directory (stdlib only; this is what the grader
runs, as `python3 -P -s main.py`):

```sh
MAKEFUN_OUTPUT_DIR=/tmp/ni29-out python3 -P -s main.py
```

## Files

- `entry.png` — the rendered front page
- `render.py` — draws `entry.png` with Pillow
- `main.py` — copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`
- `README.md` — this file
- `LICENSE` — MIT license
- `.makefun/owner.json` — bounty owner wallet
