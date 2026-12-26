#!/usr/bin/env python3
"""Knight Moves Blitz: BFS over knight jumps on a board with walls (#)."""
import sys, os, glob
from collections import deque

def _read_input():
    if len(sys.argv) > 1:
        with open(sys.argv[1], 'r') as f:
            return f.read(), None
    ins = sorted(glob.glob('/input/*.in'))
    if len(ins) == 1:
        path = ins[0]
        with open(path, 'r') as f:
            data = f.read()
        stem = os.path.splitext(os.path.basename(path))[0]
        return data, '/output/' + stem + '.out'
    return sys.stdin.read(), None

def _emit(text, out_path):
    if out_path is not None:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, 'w') as f:
            f.write(text)
    else:
        sys.stdout.write(text)

MOVES = ((-2,-1),(-2,1),(-1,-2),(-1,2),(1,-2),(1,2),(2,-1),(2,1))

def bfs(grid, h, w, sr, sc, gr, gc):
    if sr == gr and sc == gc:
        return 0
    visited = bytearray(h * w)
    dist = [-1] * (h * w)
    start = sr * w + sc
    visited[start] = 1; dist[start] = 0
    q = deque([start])
    while q:
        cur = q.popleft()
        r, c = divmod(cur, w)
        d = dist[cur] + 1
        for dr, dc in MOVES:
            nr, nc = r + dr, c + dc
            if 0 <= nr < h and 0 <= nc < w and grid[nr][nc] != '#':
                nb = nr * w + nc
                if not visited[nb]:
                    if nr == gr and nc == gc:
                        return d
                    visited[nb] = 1; dist[nb] = d; q.append(nb)
    return -1

def solve(data):
    lines = data.splitlines()
    p = 0
    while p < len(lines) and not lines[p].strip():
        p += 1
    if p >= len(lines):
        return ''
    t = int(lines[p].strip()); p += 1
    out = []
    for _ in range(t):
        while p < len(lines) and not lines[p].strip():
            p += 1
        h, w = map(int, lines[p].split()); p += 1
        grid = []; sr = sc = gr = gc = -1
        for r in range(h):
            row = lines[p]; p += 1
            grid.append(row)
            for c, ch in enumerate(row):
                if ch == 'S': sr, sc = r, c
                elif ch == 'G': gr, gc = r, c
        out.append(str(bfs(grid, h, w, sr, sc, gr, gc)))
    return '\n'.join(out) + ('\n' if out else '')

def main():
    data, out_path = _read_input()
    _emit(solve(data), out_path)

if __name__ == '__main__':
    main()
