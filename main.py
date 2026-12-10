# 64-Maze Blitz — fastest exact Python maze solver.
# Reads /input/<id>.in, writes /output/<id>.out (kit RULES: stdin/stdout
# are not used in grading). Falls back to stdin->stdout only when /input
# has no case file, so the brief's sample shape also runs locally.
#
# Each maze becomes one Python big-int bitmask: one bit per cell plus a
# wall padding bit at the end of every row, so a shift by 1 can never
# wrap into the next row and a shift by the row width moves vertically.
# BFS expands a whole frontier per level with four big-int shifts and
# two ANDs, all in C, instead of touching every cell in Python:
#   frontier = ((f << 1) | (f >> 1) | (f << W) | (f >> W)) & unvisited
# The level at which the frontier first contains E is the exact fewest
# steps; an empty frontier means E is unreachable (-1). Parsing is a
# single bytes.split() plus a translate table that turns the grid text
# straight into a base-2 digit string for int(..., 2).

import os
import sys

# '.' 'S' 'E' -> '1' (open), '#' -> '0' (wall, also the row padding).
_TABLE = bytes.maketrans(b".SE#", b"1110")


def solve(data):
    toks = data.split()
    if not toks:
        return []
    t = int(toks[0])
    pos = 1
    ans = []
    table = _TABLE
    for _ in range(t):
        r = int(toks[pos])
        c = int(toks[pos + 1])
        pos += 2
        rows = toks[pos:pos + r]
        pos += r
        width = c + 1  # +1 padding wall bit per row
        grid = b"#".join(rows) + b"#"
        start = grid.index(83)  # 'S'
        goal = grid.index(69)  # 'E'
        total = r * width
        open_bits = int(grid.translate(table), 2)
        frontier = 1 << (total - 1 - start)
        goal_bit = 1 << (total - 1 - goal)
        unvisited = open_bits ^ frontier
        # S and E are different cells (kit RULES), so the first level
        # that can contain E is 1: expand first, then test.
        dist = 0
        found = -1
        while frontier:
            frontier = (((frontier << 1) | (frontier >> 1)
                         | (frontier << width) | (frontier >> width))
                        & unvisited)
            unvisited ^= frontier
            dist += 1
            if frontier & goal_bit:
                found = dist
                break
        ans.append(found)
    return ans


def main():
    names = []
    try:
        names = [f for f in os.listdir("/input") if f.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = names[0]
        with open("/input/" + name, "rb") as fh:
            data = fh.read()
        out = "\n".join(map(str, solve(data))) + "\n"
        os.makedirs("/output", exist_ok=True)
        with open("/output/" + name[:-3] + ".out", "w") as fh:
            fh.write(out)
    else:
        data = sys.stdin.buffer.read()
        if data.split():
            sys.stdout.write("\n".join(map(str, solve(data))) + "\n")


if __name__ == "__main__":
    main()
