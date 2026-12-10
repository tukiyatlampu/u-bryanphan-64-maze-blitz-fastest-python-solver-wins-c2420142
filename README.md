[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/tukiyatlampu/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/tukiyatlampu/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

# 64-Maze Blitz — Fastest Python Solver

Fewest steps S→E (or -1) for a batch of up to 64 mazes, each up to
120×120, at most 250,000 cells per test, under a 0.75 s cap. Per the
kit RULES the program reads `/input/<id>.in` and writes
`/output/<id>.out` (stdin/stdout are not used in grading; a stdin
fallback exists only for local sample runs).

## Architecture

Each maze becomes one Python big-int bitmask — one bit per cell plus a
wall padding bit at the end of every row, so a shift by 1 can never
wrap into the next row and a shift by the row width moves vertically.
BFS expands a whole frontier per level with four big-int shifts and
two ANDs, all in C, instead of touching every cell in Python:

```python
frontier = ((f << 1) | (f >> 1) | (f << W) | (f >> W)) & unvisited
```

The level at which the frontier first contains E is the exact fewest
steps; an empty frontier means unreachable. Parsing is one
`bytes.split()` plus a translate table that turns grid text straight
into a base-2 digit string for `int(..., 2)`. Measured locally: 64
mazes at the 250k-cell cap in ~0.006 s of solver time.

## Run

```sh
python3 main.py            # grading shape: /input/<id>.in -> /output/<id>.out
python3 test_main.py       # zero-fail QA (kit examples + brute force + perf)
```

## Files

- `main.py` — entrypoint (Python 3.13, standard library only)
- `test_main.py` — QA: 300 random mazes vs plain deque BFS, edge
  shapes, kit examples, worst-shape timing
- `TEST_RESULTS.md` — recorded QA proof
- `LICENSE` — MIT
