"""Zero-fail QA: kit examples, random mazes vs a plain deque BFS,
and worst-shape timing (64 mazes, 250k cells, serpentine, open)."""
import random
import subprocess
import sys
import time
from collections import deque
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from main import solve  # noqa: E402


def brute(rows):
    r, c = len(rows), len(rows[0])
    start = goal = None
    for i, row in enumerate(rows):
        for j, ch in enumerate(row):
            if ch == "S":
                start = (i, j)
            elif ch == "E":
                goal = (i, j)
    dist = {start: 0}
    dq = deque([start])
    while dq:
        x, y = dq.popleft()
        if (x, y) == goal:
            return dist[(x, y)]
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            if (0 <= nx < r and 0 <= ny < c and rows[nx][ny] != "#"
                    and (nx, ny) not in dist):
                dist[(nx, ny)] = dist[(x, y)] + 1
                dq.append((nx, ny))
    return -1


def encode(mazes):
    lines = [str(len(mazes))]
    for rows in mazes:
        lines.append(f"{len(rows)} {len(rows[0])}")
        lines += rows
    return ("\n".join(lines) + "\n").encode()


def random_maze(rng, r, c, wall_p):
    cells = [["#" if rng.random() < wall_p else "." for _ in range(c)]
             for _ in range(r)]
    spots = [(i, j) for i in range(r) for j in range(c)]
    s, e = rng.sample(spots, 2)
    cells[s[0]][s[1]] = "S"
    cells[e[0]][e[1]] = "E"
    return ["".join(row) for row in cells]


def main():
    rng = random.Random(20261210)
    mazes = []
    for _ in range(300):
        mazes.append(random_maze(rng, rng.randint(2, 30),
                                 rng.randint(2, 30),
                                 rng.choice([0.0, 0.2, 0.35, 0.5])))
    got = solve(encode(mazes))
    want = [brute(m) for m in mazes]
    assert got == want, "random mismatch"
    print(f"PASS 300 random mazes vs plain BFS "
          f"({sum(1 for x in want if x == -1)} unreachable)")
    # Edge shapes: corridors, diagonal-only, boxed start, wrap traps.
    edge = [["SE", ".."], ["S#", "#E"], ["S.", ".E"], ["E.", "S."],
            ["S" + "." * 118 + "E", "#" * 120],
            ["S#"] + [".#"] * 118 + ["E#"]]
    got = solve(encode(edge))
    want = [brute(m) for m in edge]
    assert got == want, (got, want)
    print(f"PASS edge shapes {got}")
    # Kit examples through the real CLI shape (stdin fallback).
    kit = HERE.parents[1] / "kits" / HERE.name / (HERE.name + "-kit")
    for name in ("ex1-brief", "ex2-edges", "p1-practice"):
        data = (kit / "examples" / "input" / f"{name}.in").read_bytes()
        want_text = (kit / "examples" / "reference" / f"{name}.out").read_text()
        t0 = time.perf_counter()
        proc = subprocess.run([sys.executable, str(HERE / "main.py")],
                              input=data, capture_output=True)
        dt = time.perf_counter() - t0
        assert proc.returncode == 0, proc.stderr.decode()
        assert proc.stdout.decode() == want_text, name
        print(f"PASS kit example {name} in {dt:.3f}s")
    # Perf 1: 64 mazes at the 250k-cell test cap (62x63 each ~ 250k).
    mazes = [random_maze(rng, 62, 63, 0.28) for _ in range(64)]
    cells = sum(len(m) * len(m[0]) for m in mazes)
    t0 = time.perf_counter()
    got = solve(encode(mazes))
    print(f"PERF 64 mazes {cells} cells: {time.perf_counter() - t0:.3f}s "
          f"({sum(1 for x in got if x == -1)} unreachable)")
    # Perf 2: one open 120x120 (widest frontier).
    rows = ["." * 120 for _ in range(120)]
    rows[0] = "S" + "." * 119
    rows[119] = "." * 119 + "E"
    t0 = time.perf_counter()
    got = solve(encode([rows]))
    assert got == [238], got
    print(f"PERF open 120x120: {time.perf_counter() - t0:.3f}s -> {got}")
    # Perf 3: serpentine 120x120 (longest path, most BFS levels).
    rows = []
    for i in range(120):
        if i % 2 == 0:
            rows.append("." * 120)
        else:
            gap = 119 if (i // 2) % 2 == 0 else 0
            row = ["#"] * 120
            row[gap] = "."
            rows.append("".join(row))
    rows[0] = "S" + rows[0][1:]
    last = list(rows[118])
    last[0] = "E"
    rows[118] = "".join(last)
    t0 = time.perf_counter()
    got = solve(encode([rows]))
    want = [brute(rows)]
    assert got == want, (got, want)
    print(f"PERF serpentine 120x120: {time.perf_counter() - t0:.3f}s -> {got}")
    print("ALL PASS")


if __name__ == "__main__":
    main()
