# SPDX-License-Identifier: MIT
"""Fastest Python 3.13 Maze Shortest-Path Solver (make.fun).

Reads the mazes from the single file in /input (one empty line between
mazes) and writes one shortest-path length per maze, or -1, to
/output/<id>.out. Each maze is padded with a wall border, so a cell's
four neighbours are plain index offsets with no bounds checks, and a
level-by-level breadth-first search marks visited cells by turning
them into walls in the bytearray grid itself.
"""

import os


def shortest(maze):
    lines = maze.split(b"\n")
    width = len(lines[0]) + 2
    wall_row = b"#" * width
    grid = bytearray(wall_row)
    for line in lines:
        grid += b"#" + line + b"#"
    grid += wall_row
    start = grid.index(83)  # 'S'
    goal = grid.index(69)  # 'E'
    grid[start] = 35  # '#': visited
    frontier = [start]
    dist = 0
    while frontier:
        dist += 1
        nxt = []
        append = nxt.append
        for i in frontier:
            j = i - 1
            if grid[j] != 35:
                if j == goal:
                    return dist
                grid[j] = 35
                append(j)
            j = i + 1
            if grid[j] != 35:
                if j == goal:
                    return dist
                grid[j] = 35
                append(j)
            j = i - width
            if grid[j] != 35:
                if j == goal:
                    return dist
                grid[j] = 35
                append(j)
            j = i + width
            if grid[j] != 35:
                if j == goal:
                    return dist
                grid[j] = 35
                append(j)
        frontier = nxt
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    answers = [str(shortest(m)) for m in data.rstrip(b"\n").split(b"\n\n")]
    os.makedirs(out_dir, exist_ok=True)
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(out_dir, stem + ".out"), "w", newline="\n") as f:
        f.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
