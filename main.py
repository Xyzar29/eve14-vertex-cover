import os
import sys

BITS = [1 << i for i in range(40)]


def max_clique(hadj, k):
    # Exact maximum clique size (Tomita-style branch and bound): greedy
    # colouring of the candidate set into bitset colour classes gives an
    # upper bound per class; branch from the highest class down.
    full = (1 << k) - 1
    # Greedy clique as the initial incumbent.
    best = 0
    p = full
    while p:
        bv = -1
        bd = -1
        m = p
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            m ^= lsb
            d = (hadj[v] & p).bit_count()
            if d > bd:
                bd = d
                bv = v
        best += 1
        p &= hadj[bv]

    def expand(cand, depth):
        nonlocal best
        classes = []
        rest = cand
        while rest:
            avail = rest
            cls = 0
            while avail:
                lsb = avail & -avail
                v = lsb.bit_length() - 1
                cls |= lsb
                rest &= ~lsb
                avail &= ~lsb
                avail &= ~hadj[v]
            classes.append(cls)
        for ci in range(len(classes) - 1, -1, -1):
            if depth + ci + 1 <= best:
                return
            cls = classes[ci]
            while cls:
                lsb = cls & -cls
                v = lsb.bit_length() - 1
                cls ^= lsb
                new = cand & hadj[v]
                if new:
                    expand(new, depth + 1)
                elif depth + 1 > best:
                    best = depth + 1
                cand &= ~lsb
                if depth + ci + 1 <= best:
                    return

    if k:
        expand(full, 0)
    return best


def cover_size(adj, n):
    # Minimum vertex cover = n - (maximum independent set size), and a
    # maximum independent set of G is a maximum clique of the complement.
    # First peel vertices of degree <= 1: a leaf (or isolated vertex) is
    # always in some maximum independent set, so take it and drop it with
    # its neighbour. Forests peel away entirely. The remaining core is
    # solved exactly by max_clique on its complement.
    alive = (1 << n) - 1
    deg = [a.bit_count() for a in adj]
    stack = [v for v in range(n) if deg[v] <= 1]
    removed = [False] * n
    taken = 0
    while stack:
        v = stack.pop()
        if removed[v] or deg[v] > 1:
            continue
        taken += 1
        kill = (adj[v] & alive) | BITS[v]
        m = kill
        while m:
            lsb = m & -m
            u = lsb.bit_length() - 1
            m ^= lsb
            removed[u] = True
            mm = adj[u] & alive & ~kill
            while mm:
                l2 = mm & -mm
                w = l2.bit_length() - 1
                mm ^= l2
                deg[w] -= 1
                if deg[w] <= 1:
                    stack.append(w)
        alive &= ~kill
    verts = []
    m = alive
    while m:
        lsb = m & -m
        verts.append(lsb.bit_length() - 1)
        m ^= lsb
    if verts:
        # On sparse cores, labelling vertices by ascending degree makes the
        # greedy colouring bound much tighter; on dense cores the relabel
        # costs more than it saves, so keep the input order there.
        core_deg = [(adj[v] & alive).bit_count() for v in verts]
        if sum(core_deg) <= 9 * len(verts):
            verts = [v for _, v in sorted(zip(core_deg, verts))]
        k = len(verts)
        pos = {v: i for i, v in enumerate(verts)}
        full = (1 << k) - 1
        hadj = [0] * k
        for i, v in enumerate(verts):
            mm = adj[v] & alive
            nm = 0
            while mm:
                lsb = mm & -mm
                nm |= BITS[pos[lsb.bit_length() - 1]]
                mm ^= lsb
            hadj[i] = full & ~nm & ~BITS[i]
        taken += max_clique(hadj, k)
    return n - taken


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    t = nums[0]
    i = 1
    out = []
    for _ in range(t):
        n = nums[i]
        m = nums[i + 1]
        i += 2
        adj = [0] * n
        end = i + 2 * m
        bits = BITS
        while i < end:
            u = nums[i]
            v = nums[i + 1]
            i += 2
            if u != v:
                adj[u] |= bits[v]
                adj[v] |= bits[u]
        out.append(str(cover_size(adj, n)))
    return ("\n".join(out) + "\n").encode()


def main():
    inp = None
    try:
        names = [f for f in os.listdir("/input") if f.endswith(".in")]
    except OSError:
        names = []
    if names:
        names.sort()
        name = names[0]
        with open("/input/" + name, "rb") as fh:
            data = fh.read()
        result = solve(data)
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/" + name[:-3] + ".out"
        with open(out_path, "wb") as fh:
            fh.write(result)
        os.chmod(out_path, 0o644)
    else:
        data = sys.stdin.buffer.read()
        sys.stdout.buffer.write(solve(data))


if __name__ == "__main__":
    main()
