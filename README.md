# Two Frontiers, One Maze

[![make.fun · u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/Yinzhi0/makefun-maze-sprint/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/Yinzhi0/makefun-maze-sprint/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Entry for make.fun's "Fastest Python 3.13 Maze Shortest-Path Solver" bounty. `main.py` (Python 3.13, standard library only) reads the mazes in `/input/<id>.in` and writes one shortest-path length per maze to `/output/<id>.out`.

The grid is searched exactly as read, newline bytes included: a newline is never walkable, so sideways steps cannot wrap into the next row and no padded copy is built. Bidirectional breadth-first search grows frontiers from both S and E, always expanding the smaller frontier, so open mazes are crossed from both ends at once instead of flooding the whole grid from one side.

SPDX-License-Identifier: MIT
