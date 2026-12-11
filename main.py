import os


def solve(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    edges = []
    append = edges.append
    i = 2
    for _ in range(m):
        u = nums[i]
        v = nums[i + 1]
        w = nums[i + 2]
        i += 3
        if u != v:
            append((w, u, v))
    edges.sort()

    parent = list(range(n))
    rank = [0] * n

    def find(x):
        root = x
        while parent[root] != root:
            root = parent[root]
        while parent[x] != root:
            parent[x], x = root, parent[x]
        return root

    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        ru = find(u)
        rv = find(v)
        if ru != rv:
            if rank[ru] < rank[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            if rank[ru] == rank[rv]:
                rank[ru] += 1
            total += w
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
