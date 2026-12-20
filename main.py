"""Fastest maze shortest-path solver.

Per maze, wall density picks the search:
- sparse walls (<25%): A* with a Manhattan heuristic over a flat byte grid,
  heap entries packed into single ints (f, h, pos). An expansion cap
  (max(4096, 8*h0)) falls back to BFS when the heuristic misleads
  (e.g. E sealed inside rooms), so the answer stays exact.
- dense walls: level-by-level BFS over the same flat byte grid,
  neighbours unrolled, visited marked in place.

The grid keeps its newline column as a wall and gains a padded wall row
top and bottom, so moves never wrap and need no bounds checks.
"""
import os

_TABLE = bytes(0 if i in (35, 10) else 1 for i in range(256))


def _prep(m):
    stride = m.find(b"\n") + 1
    if stride == 0:
        stride = len(m) + 1
    s = m.find(83) + stride
    e = m.find(69) + stride
    g = bytearray(bytes(stride))
    g += m.translate(_TABLE)
    g += bytes(stride)
    return g, s, e, stride


def _bfs(g, s, e, st):
    g[s] = 0
    front = [s]
    d = 0
    while front:
        d += 1
        nxt = []
        ap = nxt.append
        for p in front:
            q = p - 1
            if g[q]:
                if q == e:
                    return d
                g[q] = 0
                ap(q)
            q = p + 1
            if g[q]:
                if q == e:
                    return d
                g[q] = 0
                ap(q)
            q = p - st
            if g[q]:
                if q == e:
                    return d
                g[q] = 0
                ap(q)
            q = p + st
            if g[q]:
                if q == e:
                    return d
                g[q] = 0
                ap(q)
        front = nxt
    return -1


def _astar(g, s, e, st):
    """A* Manhattan; returns None when the expansion cap is hit."""
    from array import array
    from heapq import heappop, heappush

    er, ec = divmod(e, st)
    sr, sc = divmod(s, st)
    h0 = abs(sr - er) + abs(sc - ec)
    cap = 8 * h0
    if cap < 4096:
        cap = 4096
    heap = [(h0 << 40) | (h0 << 20) | s]
    gscore = array("i", bytes(4 * len(g)))  # stored g+1, 0 = unseen
    gscore[s] = 1
    expanded = 0
    while heap:
        key = heappop(heap)
        p = key & 0xFFFFF
        h = (key >> 20) & 0xFFFFF
        gv = (key >> 40) - h
        if gscore[p] != gv + 1:
            continue
        if p == e:
            return gv
        expanded += 1
        if expanded > cap:
            return None
        ng = gv + 1
        r, c = divmod(p, st)
        q = p - 1
        if g[q]:
            old = gscore[q]
            if old == 0 or ng + 1 < old:
                gscore[q] = ng + 1
                nh = h + 1 if c <= ec else h - 1
                heappush(heap, ((ng + nh) << 40) | (nh << 20) | q)
        q = p + 1
        if g[q]:
            old = gscore[q]
            if old == 0 or ng + 1 < old:
                gscore[q] = ng + 1
                nh = h + 1 if c >= ec else h - 1
                heappush(heap, ((ng + nh) << 40) | (nh << 20) | q)
        q = p - st
        if g[q]:
            old = gscore[q]
            if old == 0 or ng + 1 < old:
                gscore[q] = ng + 1
                nh = h + 1 if r <= er else h - 1
                heappush(heap, ((ng + nh) << 40) | (nh << 20) | q)
        q = p + st
        if g[q]:
            old = gscore[q]
            if old == 0 or ng + 1 < old:
                gscore[q] = ng + 1
                nh = h + 1 if r >= er else h - 1
                heappush(heap, ((ng + nh) << 40) | (nh << 20) | q)
    return -1


def solve_maze(m):
    g, s, e, st = _prep(m)
    # Thin corridors (few rows or columns) are pure BFS territory:
    # the heap only adds overhead when there is nothing to branch over.
    if len(m) > 2000 and st > 4 and len(m) // st > 2 and m.count(35) * 4 < len(m):
        ans = _astar(g, s, e, st)
        if ans is not None:
            return ans
        g, s, e, st = _prep(m)
    return _bfs(g, s, e, st)


def solve(data):
    mazes = data.rstrip(b"\n").split(b"\n\n")
    return b"\n".join(str(solve_maze(m)).encode() for m in mazes) + b"\n"


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as fh:
        data = fh.read()
    out = "/output/" + name.rsplit(".", 1)[0] + ".out"
    with open(out, "wb") as fh:
        fh.write(solve(data))


if __name__ == "__main__":
    main()
