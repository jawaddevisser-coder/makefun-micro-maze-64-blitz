"""64-Maze Blitz: fastest exact shortest-path solver for batches of grid mazes.

Reads the batch from /input/<id>.in and writes one answer line per maze to
/output/<id>.out. When no /input file exists it reads stdin and writes stdout,
so the listing's sample check works too. Standard library only, deterministic.

Method (see STRATEGY.md for the full reasoning and measurements):
- Bit-parallel BFS: the whole padded grid is one big int (one bit per cell).
  Each layer is four shifts, three ORs and two ANDs, all in C. That is ~3x
  faster than a cell-by-cell BFS on open and dense mazes.
- A maze whose frontier stays hair-thin is a corridor: bit-parallel BFS pays
  one full-width big-int step per layer while a cell BFS pays per cell, so
  after 16 layers with a frontier of at most 2 cells we switch to an exact
  flat-grid cell BFS. The same switch fires as a backstop once the layer
  count passes a budget derived from the open-cell count and the grid size.
  Both fallbacks recompute from scratch, so the answer stays exact.
"""

import os
import sys

# '#' -> ASCII '0', anything else -> ASCII '1' (for int(x, 2) mask building).
_TO_BITS = bytes(48 if i == 35 else 49 for i in range(256))
# '#' -> 0, anything else -> 1 (for the flat cell grid).
_TO_OPEN = bytes(0 if i == 35 else 1 for i in range(256))

_PROBE_LAYER = 16
_PROBE_MAX_FRONTIER = 2
_ABORT_NUM = 30


def solve_cell(r, c, rows):
    """Exact BFS over a flat grid padded with walls. Corridor fallback."""
    w = c + 2
    grid = bytearray(b"\x00" * w)
    s = -1
    e = -1
    for ri, row in enumerate(rows):
        grid += b"\x00" + row.translate(_TO_OPEN) + b"\x00"
        j = row.find(b"S")
        if j >= 0:
            s = (ri + 1) * w + j + 1
        j = row.find(b"E")
        if j >= 0:
            e = (ri + 1) * w + j + 1
    grid += bytearray(b"\x00" * w)
    dist = [-1] * len(grid)
    dist[s] = 0
    q = [s]
    head = 0
    while head < len(q):
        u = q[head]
        head += 1
        du = dist[u] + 1
        v = u - 1
        if grid[v] and dist[v] < 0:
            if v == e:
                return du
            dist[v] = du
            q.append(v)
        v = u + 1
        if grid[v] and dist[v] < 0:
            if v == e:
                return du
            dist[v] = du
            q.append(v)
        v = u - w
        if grid[v] and dist[v] < 0:
            if v == e:
                return du
            dist[v] = du
            q.append(v)
        v = u + w
        if grid[v] and dist[v] < 0:
            if v == e:
                return du
            dist[v] = du
            q.append(v)
    return -1


def solve_maze(r, c, rows):
    """Shortest 4-directional path length from S to E, or -1 if unreachable."""
    w = c + 2
    parts = [b"0" * w]
    sr = sc = er = ec = -1
    for ri, row in enumerate(rows):
        parts.append(b"0" + row.translate(_TO_BITS) + b"0")
        j = row.find(b"S")
        if j >= 0:
            sr, sc = ri, j
        j = row.find(b"E")
        if j >= 0:
            er, ec = ri, j
    parts.append(b"0" * w)
    if abs(sr - er) + abs(sc - ec) == 1:
        return 1
    open_mask = int(b"".join(parts), 2)
    n = (r + 2) * w
    s_bit = 1 << (n - 1 - ((sr + 1) * w + sc + 1))
    e_bit = 1 << (n - 1 - ((er + 1) * w + ec + 1))
    digits = (open_mask.bit_length() + 29) // 30 or 1
    limit = (_ABORT_NUM * open_mask.bit_count()) // digits
    if limit < _PROBE_LAYER:
        limit = _PROBE_LAYER
    f = s_bit
    vis = s_bit
    d = 0
    while True:
        d += 1
        nxt = ((f << 1) | (f >> 1) | (f << w) | (f >> w)) & open_mask & ~vis
        if not nxt:
            return -1
        if nxt & e_bit:
            return d
        vis |= nxt
        f = nxt
        if d == _PROBE_LAYER:
            if f.bit_count() <= _PROBE_MAX_FRONTIER:
                return solve_cell(r, c, rows)
        elif d >= limit:
            return solve_cell(r, c, rows)


def solve_all(data):
    """Parse one whole batch and return the answer bytes (one line per maze)."""
    lines = data.split(b"\n")
    t = int(lines[0])
    idx = 1
    out = []
    for _ in range(t):
        r, c = map(int, lines[idx].split())
        idx += 1
        rows = lines[idx:idx + r]
        idx += r
        out.append(str(solve_maze(r, c, rows)).encode())
    return b"\n".join(out) + b"\n"


def main():
    names = []
    try:
        names = sorted(n for n in os.listdir("/input") if n.endswith(".in"))
    except OSError:
        names = []
    if names:
        name = names[0]
        with open(os.path.join("/input", name), "rb") as fh:
            data = fh.read()
        result = solve_all(data)
        os.makedirs("/output", exist_ok=True)
        out_path = os.path.join("/output", name[:-3] + ".out")
        with open(out_path, "wb") as fh:
            fh.write(result)
        os.chmod(out_path, 0o644)
    else:
        sys.stdout.buffer.write(solve_all(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
