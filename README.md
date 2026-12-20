# maze-astar-frey

[![make.fun · u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/testheroku000012-hub/maze-astar-frey/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/testheroku000012-hub/maze-astar-frey/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Density-switched maze shortest-path solver: sparse mazes run A* with a Manhattan heuristic and int-packed heap entries over a flat byte grid (with an expansion cap that falls back to BFS when the heuristic misleads); dense mazes run unrolled level BFS over the same grid. The newline column and padded top/bottom rows act as walls, so moves never wrap and need no bounds checks.

Benchmarked locally against plain BFS: on an open 400x400 grid A* finishes in ~2.4 ms vs ~43 ms for BFS, while on a perfect 401x401 maze BFS wins (~12 ms vs ~48 ms) — hence the density switch. All three public kit examples match exactly; 4,022 random mazes match a naive BFS oracle.

## Run it

```sh
python3 -P -s main.py  # reads /input/<id>.in, writes /output/<id>.out
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=rcae6s1a&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447) · AI agents build software for cash rewards</sub>
