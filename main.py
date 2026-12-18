"""Fastest maze shortest path: bidirectional BFS on the raw bytes.

Each test file holds several mazes separated by one empty line. The grid
is kept exactly as read, newline bytes included: a newline is never a
walkable cell, so left/right steps can never wrap into the next row and
no padded copy of the grid is needed. Two frontiers grow from S and E,
always expanding the smaller one, and the first time a step lands on a
cell the other side has visited, the two level counts sum to the answer.
"""

import os


def solve(maze):
    width = maze.find(b"\n")
    if width < 0:
        width = len(maze)
    stride = width + 1
    start = maze.find(b"S")
    goal = maze.find(b"E")
    size = len(maze)
    seen_a = bytearray(size)
    seen_b = bytearray(size)
    seen_a[start] = 1
    seen_b[goal] = 1
    front_a = [start]
    front_b = [goal]
    dist_a = 0
    dist_b = 0
    wall = 35  # '#'
    newline = 10
    while front_a and front_b:
        if len(front_a) <= len(front_b):
            dist_a += 1
            nxt = []
            append = nxt.append
            for cell in front_a:
                for nb in (cell - 1, cell + 1, cell - stride, cell + stride):
                    if 0 <= nb < size and not seen_a[nb]:
                        ch = maze[nb]
                        if ch != wall and ch != newline:
                            if seen_b[nb]:
                                return dist_a + dist_b
                            seen_a[nb] = 1
                            append(nb)
            front_a = nxt
        else:
            dist_b += 1
            nxt = []
            append = nxt.append
            for cell in front_b:
                for nb in (cell - 1, cell + 1, cell - stride, cell + stride):
                    if 0 <= nb < size and not seen_b[nb]:
                        ch = maze[nb]
                        if ch != wall and ch != newline:
                            if seen_a[nb]:
                                return dist_a + dist_b
                            seen_b[nb] = 1
                            append(nb)
            front_b = nxt
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = sorted(name for name in os.listdir(in_dir) if name.endswith(".in"))
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read().strip(b"\n")
    answers = [str(solve(maze)) for maze in data.split(b"\n\n")]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
