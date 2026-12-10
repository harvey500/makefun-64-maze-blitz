#!/usr/bin/env python3
"""64-Maze Blitz — fastest batch maze solver (Python 3.13, stdlib only).

Reads a batch of 2D grid mazes from stdin, or from the first .in file
in $MAKEFUN_INPUT_DIR when stdin is empty, and writes one line per
maze: the minimum number of 4-directional steps from 'S' to 'E',
or -1 if unreachable.

Input:
    T
    R C
    <R lines of C chars: '.' open, '#' wall, 'S' start, 'E' exit>
    (repeated T times)

In file mode the answers are also written to /output/<id>.out
(the server reads only that file); on stdout they are written too.

Speed notes (the ranking is least total CPU time, 0.75 s budget):
  * The grid is padded with a '#' border, so the BFS inner loop
    needs no bounds checks at all — every neighbour index is valid.
  * BFS runs level by level with plain lists as frontiers, so no
    distance array is stored and no per-cell distance bookkeeping
    happens; depth is just the level counter.
  * Input is parsed with one C-level bytes.split(); rows are copied
    into the padded grid with C-level slice assignment; 'S'/'E'
    are found with C-level bytes.find().
  * The inner loop is four inline neighbour tests against the
    padded bytearray grid and a bytearray visited mask — no tuples,
    no function calls, no attribute lookups inside the loop.
    The visited mask is tested first: in BFS most neighbours are
    already seen, so it short-circuits before the grid read.
    (Measured variants: tuple-offset loop +25%, bidirectional BFS
    slower on open/unreachable mazes, deque + distance array
    slower — level lists with a bytearray mask won.)
"""
import os
import sys


def _solve_maze(rows, R, C):
    """Shortest S->E path in one maze; rows are bytes of length C."""
    W = C + 2
    wall = 35  # ord('#')
    # Padded grid: a '#' border makes every neighbour lookup safe.
    # Kept as bytearray (no bytes() conversion): indexing is just as
    # fast and find()/slice-assign stay C-level.
    g = bytearray(b"#" * (W * (R + 2)))
    for i, row in enumerate(rows):
        if len(row) != C:
            row = row[:C].ljust(C, b"#")
        g[(i + 1) * W + 1:(i + 1) * W + 1 + C] = row
    s = g.find(b"S")
    e = g.find(b"E")
    if s < 0 or e < 0:
        return -1
    vis = bytearray(len(g))
    vis[s] = 1
    cur = [s]
    d = 0
    while cur:
        d += 1
        nxt = []
        ap = nxt.append
        for c in cur:
            # Visited-mask first: in BFS most neighbours are already
            # seen, so this short-circuits before the grid read.
            n = c - 1
            if not vis[n] and g[n] != wall:
                if n == e:
                    return d
                vis[n] = 1
                ap(n)
            n = c + 1
            if not vis[n] and g[n] != wall:
                if n == e:
                    return d
                vis[n] = 1
                ap(n)
            n = c - W
            if not vis[n] and g[n] != wall:
                if n == e:
                    return d
                vis[n] = 1
                ap(n)
            n = c + W
            if not vis[n] and g[n] != wall:
                if n == e:
                    return d
                vis[n] = 1
                ap(n)
        cur = nxt
    return -1


def _read_input():
    """Read the batch, returning (tokens, source_path).

    Tokens come from stdin when it has data; otherwise from the first
    .in file in the input dir. The server closes stdin and mounts the
    case as /input/<id>.in, so source_path is that file's path (None
    when stdin was used) — the caller writes the answers to the
    matching /output/<id>.out.
    """
    data = sys.stdin.buffer.read().split()
    if data:
        return data, None
    d = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    try:
        names = sorted(os.listdir(d))
    except OSError:
        return data, None
    for name in names:
        if name.endswith(".in"):
            path = os.path.join(d, name)
            try:
                with open(path, "rb") as f:
                    return f.read().split(), path
            except OSError:
                continue
    return data, None


def solve():
    tokens, in_path = _read_input()
    if not tokens:
        return
    t = int(tokens[0])
    idx = 1
    out = []
    ap = out.append
    total = len(tokens)
    for _ in range(t):
        if idx + 1 >= total:
            break
        R = int(tokens[idx])
        C = int(tokens[idx + 1])
        idx += 2
        rows = tokens[idx:idx + R]
        idx += R
        ap(str(_solve_maze(rows, R, C)))
    text = "\n".join(out)
    if out:
        text += "\n"
    sys.stdout.write(text)
    if in_path is not None:
        # File mode (the server's contract): mirror the answers to
        # /output/<same stem>.out. Stdout is not read by the server.
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        stem = os.path.splitext(os.path.basename(in_path))[0]
        try:
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, stem + ".out"), "w") as f:
                f.write(text)
        except OSError:
            pass


if __name__ == "__main__":
    solve()
