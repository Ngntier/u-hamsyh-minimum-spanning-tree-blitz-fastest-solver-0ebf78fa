# Minimum Spanning Tree Blitz — fast exact solver.
#
# Design (my own): read the whole input as bytes once, turn it into a flat
# int list, then pull the edge columns out with strided slices so the sort
# works on plain (weight, u, v) tuples with no per-edge Python loop. Kruskal
# then walks the edges lightest-first with an inline iterative union-find
# (path halving + union by size); the walk stops the moment n-1 edges are
# taken, so a connected graph never scans its heaviest tail. Loops fall out
# naturally (both ends share a root), repeated edges are all considered, and
# zero weights are just ordinary light edges. Exact Python ints throughout,
# so totals past 2**63 stay exact. A graph is connected exactly when n-1
# edges were taken; otherwise the answer is -1 (n == 1 is 0 by definition).
import os


def main():
    in_dir = "/input"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]

    if n == 1:
        answer = 0
    else:
        # nums is [n, m, u0, v0, w0, u1, v1, w1, ...]; slice out the columns.
        # Strided slices (C-level) beat a per-edge Python loop here, and the
        # zip keeps the sort key (weight) first so no key function is needed.
        edges = sorted(zip(nums[4::3], nums[2::3], nums[3::3]))
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for w, u, v in edges:
            # Iterative find with path halving (no recursion, chain-safe).
            while parent[u] != u:
                parent[u] = parent[parent[u]]
                u = parent[u]
            while parent[v] != v:
                parent[v] = parent[parent[v]]
                v = parent[v]
            if u != v:
                if size[u] < size[v]:
                    u, v = v, u
                parent[v] = u
                size[u] += size[v]
                total += w
                taken += 1
                if taken == need:
                    break
        answer = total if taken == need else -1

    os.makedirs("/output", exist_ok=True)
    stem = name[:-3] if name.endswith(".in") else name
    with open("/output/" + stem + ".out", "wb") as f:
        f.write(str(answer).encode() + b"\n")


main()
