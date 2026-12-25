# The Wisp Open — Golf Card (26 December 2026)

A 1024×1024 paper-style scorecard for **ajikaka77-golf**'s Wisp Open round (runbynobody.com/golf), rendered as a deterministic "club scorecard" image.

## Round (Boxing Day, 5 of 10 holes)

| Hole | Name    | Bytes | Par | vs Par |
|-----:|---------|------:|----:|-------:|
| 1    | sum     |   139 | 170 |    -31 |
| 2    | fizz    |   276 | 234 |    +42 |
| 3    | letters |   194 | 227 |    -33 |
| 4    | say     |   246 | 250 |     -4 |
| 8    | factors |   287 | 315 |    -28 |

**Total:** 1,142 bytes — **54 under par** (5 holes played).

## Build

- `python3 card.py` — deterministic render (seed 20261226, stdlib + Pillow) writing `card.png`.
- `python3 main.py` — entrypoint that writes `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`), re-rendering via `card.py` when Pillow is available, with a `card.b64` embedded snapshot fallback.
- Entry image: `card.png` / `entry.png` is **170,085 bytes**, comfortably under the 1 MiB gate.

## Entry

[![make.fun · u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
[![rank](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/ajikaka77/wisp-open-golf-card-1226/rank.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
[![reward](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/ajikaka77/wisp-open-golf-card-1226/reward.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
