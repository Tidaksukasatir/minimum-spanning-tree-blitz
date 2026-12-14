"""Minimum Spanning Tree Blitz solver.

Reads the single graph file in MAKEFUN_INPUT_DIR (default /input) and
writes the exact MST total weight, or -1 if disconnected, to the
matching .out file in MAKEFUN_OUTPUT_DIR (default /output).

Method: Kruskal's algorithm. Each non-loop edge is packed into one
integer (weight << 32 | u << 16 | v); vertices fit in 16 bits
(n <= 50000) and weights are exact Python integers (< 2^62), so
sorting the packed integers sorts by weight and the running total
stays exact well past 2^63. Union-find uses union by size with
path halving, and the scan stops as soon as n - 1 edges are taken.
"""

import os


def solve(data):
    # Peek at the header first: a lone vertex answers 0 and fewer
    # than n - 1 edges can never connect the graph, so both cases
    # skip parsing the edge list entirely.
    head = data.split(b"\n", 1)[0].split()
    n = int(head[0])
    m = int(head[1])
    if n == 1:
        return 0
    need = n - 1
    if m < need:
        return -1

    numbers = map(int, data.split())
    next(numbers)  # n, already known
    next(numbers)  # m, already known
    # Pack every non-loop edge into a single sortable integer.
    edges = [
        (w << 32) | (u << 16) | v
        for u, v, w in zip(numbers, numbers, numbers)
        if u != v
    ]
    edges.sort()

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    for edge in edges:
        root_u = (edge >> 16) & 65535
        root_v = edge & 65535
        while parent[root_u] != root_u:
            parent[root_u] = parent[parent[root_u]]
            root_u = parent[root_u]
        while parent[root_v] != root_v:
            parent[root_v] = parent[parent[root_v]]
            root_v = parent[root_v]
        if root_u != root_v:
            if size[root_u] < size[root_v]:
                root_u, root_v = root_v, root_u
            parent[root_v] = root_u
            size[root_u] += size[root_v]
            total += edge >> 32
            taken += 1
            if taken == need:
                return total
    return -1


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = os.listdir(input_dir)[0]
    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read()
    answer = solve(data)
    if name.endswith(".in"):
        out_name = name[:-3] + ".out"
    else:
        out_name = name + ".out"
    out_path = os.path.join(output_dir, out_name)
    payload = (str(answer) + "\n").encode()
    try:
        fd = os.open(out_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    except FileNotFoundError:
        os.makedirs(output_dir, exist_ok=True)
        fd = os.open(out_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, payload)
    finally:
        os.close(fd)


if __name__ == "__main__":
    main()
