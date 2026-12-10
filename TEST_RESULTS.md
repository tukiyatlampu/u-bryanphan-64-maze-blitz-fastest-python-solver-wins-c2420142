# Test Results — 64-Maze Blitz

Run 2026-12-10, local Python 3.12.3 (grader: Python 3.13), zero errors.

`python3 test_main.py` — `ALL PASS`:

- 300 random mazes (2×2 to 30×30, wall density 0–50%, 85 unreachable)
  vs an independent plain deque BFS — identical answers.
- Edge shapes: 2×2 variants, diagonal-only E, boxed S, 2×120 and
  120×2 corridors — `[1, -1, 2, 1, 119, 119]`, matching brute force.
- Kit examples through the CLI: ex1-brief, ex2-edges, p1-practice all
  byte-identical to the kit reference outputs; p1-practice
  0.035–0.054 s including interpreter start.
- Grading shape verified directly: case placed at `/input/case2.in`,
  `python3 main.py` wrote `/output/case2.out` byte-identical to the
  kit reference in 0.040 s wall.

Perf (solver time only, cap is 0.75 s per test including start):

- 64 mazes at the 250,000-cell test cap (249,984 cells): 0.006–0.008 s.
- One open 120×120 (widest frontier): 0.001 s → 238.
- Serpentine 120×120 (7,258-step path, most BFS levels): 0.025–0.029 s,
  verified against brute force.

`.makefun/owner.json` is 58 bytes.
