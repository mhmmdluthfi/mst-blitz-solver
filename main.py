import os


def solve(data):
    parts = data.split()
    n = int(parts[0])
    m = int(parts[1])
    if n == 1:
        return "0"
    if m < n - 1:
        return "-1"
    us = list(map(int, parts[2::3]))
    vs = list(map(int, parts[3::3]))
    ws = list(map(int, parts[4::3]))
    # A vertex appearing in no edge at all makes the graph disconnected.
    seen = set(us)
    seen.update(vs)
    if len(seen) < n:
        return "-1"

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1

    # Few distinct weights: bucket edges by weight instead of sorting.
    # The sample check is sound (sample distinct <= total distinct); the
    # full distinct count is verified before the bucket path is used.
    distinct = None
    if len(set(ws[:2048])) <= 32:
        full = set(ws)
        if len(full) <= 32:
            distinct = full
    if distinct is not None:
        buckets = {w: [] for w in distinct}
        for u, v, w in zip(us, vs, ws):
            if u != v:
                buckets[w].append((u << 16) | v)
        for w in sorted(distinct):
            for k in buckets[w]:
                u = k >> 16
                v = k & 65535
                x = u
                while parent[x] != x:
                    parent[x] = parent[parent[x]]
                    x = parent[x]
                ru = x
                x = v
                while parent[x] != x:
                    parent[x] = parent[parent[x]]
                    x = parent[x]
                rv = x
                if ru != rv:
                    if size[ru] < size[rv]:
                        ru, rv = rv, ru
                    parent[rv] = ru
                    size[ru] += size[rv]
                    total += w
                    taken += 1
                    if taken == need:
                        return str(total)
        return "-1"

    # Packed integer keys sort far faster than (w, u, v) tuples.
    keys = [(w << 32) | (u << 16) | v for u, v, w in zip(us, vs, ws) if u != v]
    if len(keys) < need:
        return "-1"
    keys.sort()
    par = parent
    sz = size
    for k in keys:
        u = (k >> 16) & 65535
        v = k & 65535
        x = u
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        ru = x
        x = v
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        rv = x
        if ru != rv:
            if sz[ru] < sz[rv]:
                ru, rv = rv, ru
            par[rv] = ru
            sz[ru] += sz[rv]
            total += k >> 32
            taken += 1
            if taken == need:
                break
    if taken != need:
        return "-1"
    return str(total)


def main():
    names = os.listdir("/input")
    name = names[0]
    for cand in names:
        if cand.endswith(".in"):
            name = cand
            break
    with open("/input/" + name, "rb") as f:
        data = f.read()
    answer = solve(data)
    stem = name[:-3] if name.endswith(".in") else name
    with open("/output/" + stem + ".out", "w") as f:
        f.write(answer + "\n")


if __name__ == "__main__":
    main()
