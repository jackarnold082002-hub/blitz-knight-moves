#!/usr/bin/env python3
"""Knight Moves Blitz: level-at-a-time BFS over knight jumps.

Each board is copied once into a single flat bytearray padded with a
2-cell-wide border of blocked cells, so a knight jump from any real cell
always lands inside the array and needs no coordinate bounds checks.
Visited cells are marked in place (overwritten with the blocked byte),
the queue is a plain list consumed level by level, neighbour offsets are
precomputed for the padded width, and the search stops the moment the
goal cell is generated.
"""
import sys, os, glob

BLOCK = 35  # ord('#')


def _read_input():
    if len(sys.argv) > 1:
        with open(sys.argv[1], 'rb') as f:
            return f.read(), None
    ins = sorted(glob.glob('/input/*.in'))
    if len(ins) == 1:
        path = ins[0]
        with open(path, 'rb') as f:
            data = f.read()
        stem = os.path.splitext(os.path.basename(path))[0]
        return data, '/output/' + stem + '.out'
    return sys.stdin.buffer.read(), None


def _emit(text, out_path):
    if out_path is not None:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, 'wb') as f:
            f.write(text)
    else:
        sys.stdout.buffer.write(text)


def solve(data):
    lines = data.split(b'\n')
    nlines = len(lines)
    p = 0
    while p < nlines and not lines[p].strip():
        p += 1
    if p >= nlines:
        return b''
    t = int(lines[p])
    p += 1
    out = []
    append_out = out.append
    for _ in range(t):
        while p < nlines and not lines[p].strip():
            p += 1
        dims = lines[p].split()
        p += 1
        h = int(dims[0])
        w = int(dims[1])
        pw = w + 4
        # Flat padded board: every cell starts blocked; real rows are
        # copied over the interior, leaving a 2-cell blocked border.
        grid = bytearray(b'#' * (pw * (h + 4)))
        start = -1
        goal = -1
        base = 2 * pw + 2
        for r in range(h):
            row = lines[p]
            p += 1
            off = base + r * pw
            grid[off:off + w] = row
            if start < 0:
                c = row.find(b'S')
                if c >= 0:
                    start = off + c
            if goal < 0:
                c = row.find(b'G')
                if c >= 0:
                    goal = off + c
        if start == goal:
            append_out(b'0')
            continue
        offs = (-2 * pw - 1, -2 * pw + 1, -pw - 2, -pw + 2,
                pw - 2, pw + 2, 2 * pw - 1, 2 * pw + 1)
        grid[start] = BLOCK
        # Level-at-a-time BFS: `queue` holds exactly one level, `nxt`
        # collects the next. (A/B-tested faster than a head-index queue.)
        queue = [start]
        dist = 0
        ans = -1
        g = grid
        while queue:
            dist += 1
            nxt = []
            append_nxt = nxt.append
            for cur in queue:
                for o in offs:
                    nb = cur + o
                    if g[nb] != BLOCK:
                        if nb == goal:
                            ans = dist
                            queue = None
                            break
                        g[nb] = BLOCK
                        append_nxt(nb)
                if queue is None:
                    break
            if queue is None:
                break
            queue = nxt
        append_out(str(ans).encode())
    return b'\n'.join(out) + (b'\n' if out else b'')


def main():
    data, out_path = _read_input()
    _emit(solve(data), out_path)


if __name__ == '__main__':
    main()
