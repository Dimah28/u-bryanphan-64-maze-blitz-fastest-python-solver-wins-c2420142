"""64-Maze Blitz: fastest exact shortest-path solver for batches of grid mazes.

Reads the batch from /input/<id>.in (the only file in /input) and writes one
answer line per maze to /output/<id>.out. When /input holds no .in file, it
reads stdin and writes stdout instead (handy for the listing's sample check).

Method: bidirectional breadth-first search on a flat grid padded with walls,
so every neighbour is a plain index offset (-1, +1, -W, +W) with no bounds
checks and no (row, column) tuples, dicts or sets anywhere. Both frontiers
expand one layer at a time, always the smaller one first; the first cell
reached from both sides gives the shortest path length. Only the Python
standard library is used; the run is fully deterministic.
"""

import os
import sys

WALL = 35  # ord('#')


def shortest(rows, R, C):
    """Fewest 4-directional steps from 'S' to 'E' in one maze, or -1."""
    W = C + 2
    grid = bytearray(b"#") * ((R + 2) * W)
    s = -1
    e = -1
    for r in range(R):
        row = rows[r]
        base = (r + 1) * W + 1
        grid[base:base + C] = row
        i = row.find(b"S")
        if i >= 0:
            s = base + i
        i = row.find(b"E")
        if i >= 0:
            e = base + i
    n = (R + 2) * W
    da = [-1] * n
    db = [-1] * n
    da[s] = 0
    db[e] = 0
    qa = [s]
    qb = [e]
    ha = 0
    hb = 0
    g = grid

    def expand(q, h, down, dother):
        """Expand one BFS layer of q; return (answer, new head)."""
        wall = WALL
        end = len(q)
        while h < end:
            u = q[h]
            h += 1
            du = down[u] + 1
            v = u - 1
            if g[v] != wall and down[v] < 0:
                down[v] = du
                w = dother[v]
                if w >= 0:
                    return du + w, h
                q.append(v)
            v = u + 1
            if g[v] != wall and down[v] < 0:
                down[v] = du
                w = dother[v]
                if w >= 0:
                    return du + w, h
                q.append(v)
            v = u - W
            if g[v] != wall and down[v] < 0:
                down[v] = du
                w = dother[v]
                if w >= 0:
                    return du + w, h
                q.append(v)
            v = u + W
            if g[v] != wall and down[v] < 0:
                down[v] = du
                w = dother[v]
                if w >= 0:
                    return du + w, h
                q.append(v)
        return -1, h

    while ha < len(qa) and hb < len(qb):
        if len(qa) - ha <= len(qb) - hb:
            ans, ha = expand(qa, ha, da, db)
        else:
            ans, hb = expand(qb, hb, db, da)
        if ans >= 0:
            return ans
    return -1


def solve(data):
    """Solve a whole batch; return the answer bytes (one line per maze)."""
    toks = data.split()
    if not toks:
        return b""
    t = int(toks[0])
    pos = 1
    out = []
    for _ in range(t):
        R = int(toks[pos])
        C = int(toks[pos + 1])
        pos += 2
        out.append(str(shortest(toks[pos:pos + R], R, C)))
        pos += R
    return ("\n".join(out) + "\n").encode()


def main():
    in_path = None
    out_path = None
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    for name in names:
        if name.endswith(".in"):
            in_path = "/input/" + name
            out_path = "/output/" + name[:-3] + ".out"
            break
    if in_path is None:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))
        return
    with open(in_path, "rb") as f:
        data = f.read()
    os.makedirs("/output", exist_ok=True)
    with open(out_path, "wb") as f:
        f.write(solve(data))


main()
