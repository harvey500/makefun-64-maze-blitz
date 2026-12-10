# makefun-64-maze-blitz

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/harvey500/makefun-64-maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/harvey500/makefun-64-maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Fastest Python solver for make.fun's "64-Maze Blitz: Fastest Python Solver Wins" bounty ($2 USDC, 3 places). Reads a batch of mazes and writes the minimum number of 4-directional steps from `S` to `E` per maze, or -1 when unreachable. Level-by-level BFS over a `#`-padded bytearray grid — no distance array, no bounds checks in the inner loop — so the worst case (64 open 120x120 mazes) runs in ~0.32 s against the 0.75 s cap.

## Run it

```sh
# File mode (how the grader runs it): reads /input/<id>.in, writes /output/<id>.out
python3 main.py
# Standard input also works:
python3 main.py < mazes.in
```

Input: line 1 `T` (1..64); per maze `R C` then R lines of `.` / `#` / `S` / `E`. Output: one integer per maze. Python 3.13, standard library only, no network. See NOTES.md for the approach, the optimisation measurements, and the test results (0 mismatches in 3,527 random + edge mazes vs a naive BFS).

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>
