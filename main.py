import os

WALL = 35  # ord('#')


def solve(data):
    # Bidirectional BFS, level-synchronous, from S and E at once.
    # Flat 1D grid padded with walls (stride w = C + 2) so neighbours are
    # p-1, p+1, p-w, p+w with no bounds checks and no row wrap-around.
    # Two int distance arrays (ds / de, -1 = unvisited); plain lists and
    # list queues with head indices keep the hot loop allocation-free.
    # A meeting of the two searches yields candidate distS + distE; the
    # search stops once cs + ce >= best, past which no shorter path can
    # still be undiscovered. Unreachable mazes answer -1.
    toks = data.split()
    t = int(toks[0])
    i = 1
    out = []
    for _ in range(t):
        r = int(toks[i])
        c = int(toks[i + 1])
        i += 2
        w = c + 2
        n = (r + 2) * w
        g = bytearray(b'#' * n)
        s = -1
        e = -1
        for y in range(r):
            row = toks[i]
            i += 1
            base = (y + 1) * w + 1
            g[base:base + c] = row
            p = row.find(b'S')
            if p >= 0:
                s = base + p
            p = row.find(b'E')
            if p >= 0:
                e = base + p
        ds = [-1] * n
        de = [-1] * n
        ds[s] = 0
        de[e] = 0
        qs = [s]
        qe = [e]
        hs = he = 0
        cs = ce = -1  # depth of the last fully expanded layer per side
        best = None
        while hs < len(qs) or he < len(qe):
            if hs < len(qs):
                cs += 1
                end = len(qs)
                nd = cs + 1
                while hs < end:
                    u = qs[hs]
                    hs += 1
                    m = u - 1
                    if ds[m] < 0 and g[m] != WALL:
                        ds[m] = nd
                        qs.append(m)
                        if de[m] >= 0:
                            cand = nd + de[m]
                            if best is None or cand < best:
                                best = cand
                    m = u + 1
                    if ds[m] < 0 and g[m] != WALL:
                        ds[m] = nd
                        qs.append(m)
                        if de[m] >= 0:
                            cand = nd + de[m]
                            if best is None or cand < best:
                                best = cand
                    m = u - w
                    if ds[m] < 0 and g[m] != WALL:
                        ds[m] = nd
                        qs.append(m)
                        if de[m] >= 0:
                            cand = nd + de[m]
                            if best is None or cand < best:
                                best = cand
                    m = u + w
                    if ds[m] < 0 and g[m] != WALL:
                        ds[m] = nd
                        qs.append(m)
                        if de[m] >= 0:
                            cand = nd + de[m]
                            if best is None or cand < best:
                                best = cand
                if best is not None and cs + ce >= best:
                    break
            if he < len(qe):
                ce += 1
                end = len(qe)
                nd = ce + 1
                while he < end:
                    u = qe[he]
                    he += 1
                    m = u - 1
                    if de[m] < 0 and g[m] != WALL:
                        de[m] = nd
                        qe.append(m)
                        if ds[m] >= 0:
                            cand = nd + ds[m]
                            if best is None or cand < best:
                                best = cand
                    m = u + 1
                    if de[m] < 0 and g[m] != WALL:
                        de[m] = nd
                        qe.append(m)
                        if ds[m] >= 0:
                            cand = nd + ds[m]
                            if best is None or cand < best:
                                best = cand
                    m = u - w
                    if de[m] < 0 and g[m] != WALL:
                        de[m] = nd
                        qe.append(m)
                        if ds[m] >= 0:
                            cand = nd + ds[m]
                            if best is None or cand < best:
                                best = cand
                    m = u + w
                    if de[m] < 0 and g[m] != WALL:
                        de[m] = nd
                        qe.append(m)
                        if ds[m] >= 0:
                            cand = nd + ds[m]
                            if best is None or cand < best:
                                best = cand
                if best is not None and cs + ce >= best:
                    break
        out.append(str(-1 if best is None else best))
    return ('\n'.join(out) + '\n').encode()


def main():
    names = os.listdir('/input')
    name = names[0]
    with open('/input/' + name, 'rb') as f:
        data = f.read()
    res = solve(data)
    os.makedirs('/output', exist_ok=True)
    oid = name[:-3] if name.endswith('.in') else name
    with open('/output/' + oid + '.out', 'wb') as f:
        f.write(res)


if __name__ == '__main__':
    main()
