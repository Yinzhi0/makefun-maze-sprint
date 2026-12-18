"""Shortest S-to-E path in each maze, by bidirectional BFS.

The input file contains one or more rectangular grids separated by
exactly one empty line.  Cells are '#', '.', 'S' and 'E'; movement is
four-directional and the answer is the fewest moves from S to E, or -1
when E cannot be reached.

The grid is searched as the raw bytes that were read, newline bytes
included.  A newline is never walkable, so a left or right step from
the end of a row lands on that row's newline instead of wrapping into
the next row.  That removes any need for a padded copy of the grid or
for row/column arithmetic: neighbours of a cell at offset ``p`` are
simply ``p - 1``, ``p + 1``, ``p - stride`` and ``p + stride``, where
``stride`` is the row width plus its newline.

Two breadth-first frontiers grow from S and from E.  At every step the
smaller frontier is expanded by one level, which keeps the visited
region close to the narrowest part of the maze instead of flooding
open space from one side.  The first step that lands on a cell the
other frontier has already visited closes a shortest path, whose
length is the sum of the two frontier depths.
"""

import os


def solve(maze: bytes) -> int:
    """Return the fewest moves from S to E in one maze, or -1."""
    first_newline = maze.find(b"\n")
    width = len(maze) if first_newline < 0 else first_newline
    stride = width + 1
    start = maze.find(b"S")
    goal = maze.find(b"E")
    size = len(maze)

    # Improvement: answer the trivial adjacent case before allocating
    # the two visited arrays.  A gap of 1 is a horizontal neighbour
    # (the newline byte means S and E can never sit either side of a
    # row break one byte apart) and a gap of stride is the cell
    # directly above or below, so either way the path is one move.
    gap = abs(start - goal)
    if gap == 1 or gap == stride:
        return 1

    visited_from_start = bytearray(size)
    visited_from_goal = bytearray(size)
    visited_from_start[start] = 1
    visited_from_goal[goal] = 1
    frontier_start = [start]
    frontier_goal = [goal]
    depth_start = 0
    depth_goal = 0

    while frontier_start and frontier_goal:
        if len(frontier_start) <= len(frontier_goal):
            depth_start += 1
            next_frontier = []
            for cell in frontier_start:
                for neighbour in (
                    cell - 1,
                    cell + 1,
                    cell - stride,
                    cell + stride,
                ):
                    if not 0 <= neighbour < size:
                        continue
                    if visited_from_start[neighbour]:
                        continue
                    byte = maze[neighbour]
                    if byte == 35 or byte == 10:  # '#' wall, '\n' row end
                        continue
                    if visited_from_goal[neighbour]:
                        return depth_start + depth_goal
                    visited_from_start[neighbour] = 1
                    next_frontier.append(neighbour)
            frontier_start = next_frontier
        else:
            depth_goal += 1
            next_frontier = []
            for cell in frontier_goal:
                for neighbour in (
                    cell - 1,
                    cell + 1,
                    cell - stride,
                    cell + stride,
                ):
                    if not 0 <= neighbour < size:
                        continue
                    if visited_from_goal[neighbour]:
                        continue
                    byte = maze[neighbour]
                    if byte == 35 or byte == 10:  # '#' wall, '\n' row end
                        continue
                    if visited_from_start[neighbour]:
                        return depth_start + depth_goal
                    visited_from_goal[neighbour] = 1
                    next_frontier.append(neighbour)
            frontier_goal = next_frontier

    return -1


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    input_names = sorted(
        name for name in os.listdir(input_dir) if name.endswith(".in")
    )
    name = input_names[0]
    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read().strip(b"\n")
    answers = [str(solve(maze)) for maze in data.split(b"\n\n")]
    os.makedirs(output_dir, exist_ok=True)
    output_name = name[:-3] + ".out"
    with open(os.path.join(output_dir, output_name), "w") as handle:
        handle.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
