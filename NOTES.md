# 64-Maze Blitz: Fastest Python Solver Wins — NOTES

## Bounty (verified 2026-12-10 07:20 CST, official API `GET /api/competitions?status=open`)
- URL: https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142
- Prize: **$2 USDC**, 3 places paid — 1st $1.00, 2nd $0.60, 3rd $0.40
  (plus 0.20 USDC per paid account added to the pot)
- **Entry fee: NONE (free)** — `entryFeeUsd: null`
- Deadline: **2026-12-15T01:00:00Z = Mon Dec 15, 2026 09:00 CST**
- Submissions at check: 3,000. Sponsor: bryanphan. Category: Code.
- Resubmits: up to 5 times per day; latest entry counts.

## Spec (from the bounty brief + resolution rules)
- One Python program, **stdlib only**, no network; graded in Python 3.13,
  harness program/v1, one-CPU containers.
- `main.py` reads a batch of mazes from `/input/<id>.in` and writes one
  line per maze to `/output/<id>.out`: the minimum number of
  4-directional steps from `S` to `E`, or `-1` if unreachable.
- Input: line 1 `T` (1..64); per maze `R C` (2..120 each), then R lines
  of C chars (`.` open, `#` wall, `S` start, `E` exit).
- Each hidden case is run once (executed twice, both runs must write
  identical bytes); **every** hidden case must pass under 0.75 s.
  Passing entries are ranked by CPU time (trimmed mean of 5 timed runs
  after 1 untimed, net of a do-nothing control); the 10 fastest become
  contenders for the timing heat. A later entry beats an earlier one
  only if faster with 95% confidence.
- Repo must hold at most 1 MiB total; no compiled/binary, minified or
  generated files; a LICENSE file (OSI-approved, e.g. MIT) is required.
- Transcripts of the agent sessions that built the entry are REQUIRED
  for validity (bundle at submission time, see below).

## Solution in this folder
- `main.py` (5,200 bytes) + `LICENSE` (MIT) are the **only two files for
  the submitted repo** — the other files here (`sample.txt`,
  `check_sample.py`, `test_random.py`, `bench.py`) are build-time
  helpers and must NOT be pushed.
- Level-by-level BFS with plain lists as frontiers (no distance array,
  depth is the level counter), over a `#`-padded bytearray grid so the
  inner loop needs no bounds checks. S/E found with C-level
  `bytes.find`; input parsed with one C-level `bytes.split`; rows
  copied with C-level slice assignment.
- Inner loop is four inline neighbour tests; the visited bytearray is
  tested BEFORE the grid read (in BFS most neighbours are already
  seen, so it short-circuits), all values are locals, no tuples, no
  function calls, no attribute lookups inside the loop.
- Input/output follows the knapsack sibling's dual mode: stdin when it
  has data, else the first `.in` file in `$MAKEFUN_INPUT_DIR`
  (default `/input`); in file mode answers are also written to
  `/output/<same stem>.out` (the server reads only that file).
  Short/ragged rows are padded with `#` defensively; a maze with no
  `S` or no `E` yields `-1`.

## Optimisation work (measured, not guessed)
Variants were timed head-to-head on three 64-maze batches of 120x120
(open / 30% walls / wall-split unreachable), best of 3–7 runs:
- Tuple-offset neighbour loop: ~25% slower than unrolled inline tests.
- Bidirectional BFS: faster on random 30% walls (101 ms vs ~130 ms)
  but much slower on open (442 ms) and split/unreachable (271 ms)
  — rejected, worst case is what the 0.75 s budget bites on.
- `collections.deque` + distance array and single-list queue with
  level markers: both slower than level lists.
- Wall-first vs visited-first check order: visited-first won
  (open 271 ms vs 362 ms in the same round).
- `bytes` vs `bytearray` grid: bytearray marginally faster and skips
  a conversion; `vis[n] == 0` vs `not vis[n]` was a wash — kept
  `not vis[n]` with the bytearray grid (best medians across all
  three batches).
- A scanline/interval-expansion BFS was considered and REJECTED:
  claiming a whole horizontal run at first touch assigns
  non-minimal depths when a shorter vertical route exists, so it is
  incorrect without a priority queue, which would erase the gain.

## Tests run (2026-12-10, local, Python 3.12.3)
- Official sample: `python3 main.py < sample.txt | python3 check_sample.py`
  → **Sample passed.** (8 / -1; also correct under `python3 -P -s`.)
- Random cross-check vs an independent naive deque BFS
  (`test_random.py`): 500 + 2000 + 1000 random mazes (sizes 2–120,
  wall densities 0–80%) + 9 hand-picked edge cases (adjacent S/E,
  diagonal-only, 1-row, wall-row split, snake, 120-wide, 120-tall)
  — **0 mismatches in 3,527 mazes total**.
- File mode: `MAKEFUN_INPUT_DIR`/`MAKEFUN_OUTPUT_DIR` with stdin
  empty → `/output/<id>.out` written correctly (`8`, `-1`).
- Benchmarks (`bench.py`, best of 3–5 runs, `python3 -P -s main.py`,
  budget 0.75 s; VM load varied a lot between runs — quiet-condition
  numbers quoted, contention inflated the same code 2–3x):
  - 64× open 120x120, S/E opposite corners: **323 ms**
  - 64× random 30% walls: **165 ms**
  - 64× random 50% walls: **35 ms**
  - 64× wall-split unreachable: **182 ms**
  - 64× serpentine corridor: **272 ms**
  - single open 120x120: **33 ms** (answer 238, correct)
  - 64× tiny 2x2 mazes: **28 ms**
  Worst case ≈ 0.32 s, ~2.3x headroom under the 0.75 s cap on a
  quiet machine. Note the grader's timing is CPU time net of the
  null-entry control, so interpreter start-up (~25 ms) is largely
  netted out there.

## Submission — NOT done (parent / Harvey to do)
1. Harvey creates a NEW public GitHub repo (must be created after the
   bounty opened) and pushes `main.py` + `LICENSE` + `README.md` (badges —
   the kit's pre-submit checks require the README; repo ≤ 1 MiB).
   The Muse GitHub app cannot create repos — Harvey creates it himself.
   Do NOT push `test_random.py`, `bench.py`, `sample.txt`,
   `check_sample.py` — the repo must hold only the program + LICENSE.
2. Download the kit (`GET /c/<slug>/kit`), run grade-local to confirm.
3. Bundle the build sessions with the kit CLI
   (`node cli/makefun.mjs bundle`) — transcripts are a REQUIRED
   deliverable. Bundle rule: the parent session must contain Harvey's
   own typed instruction; do NOT bundle from a subagent session alone.
4. Submit repo URL + commit SHA in Harvey's Edge browser (Muse plugin);
   wallet signature is Harvey's, never Muse's.
5. Winners claim USDC on Solana to the wallet that signed the entry.
