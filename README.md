# Fastest Python 3.13 Maze Shortest-Path Solver

[![make.fun competition](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/Saripudin7/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/Saripudin7/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Python 3.13 entry for the [make.fun](https://make.fun/) competition
"Fastest Python 3.13 Maze Shortest-Path Solver". It reads the mazes
from the single file in `/input` (one empty line between mazes) and
writes one shortest-path length per maze, or `-1` when the exit is
unreachable, to `/output/<id>.out`.

Each maze is padded with a wall border, so a cell's four neighbours are
plain index offsets with no bounds checks. A level-by-level
breadth-first search marks visited cells by turning them into walls in
the bytearray grid itself, and stops the moment the exit is reached.

Run it with:

```sh
python3 -P -s main.py
```
