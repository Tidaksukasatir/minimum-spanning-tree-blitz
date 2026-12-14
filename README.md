[![make.fun competition](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Tidaksukasatir/minimum-spanning-tree-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Tidaksukasatir/minimum-spanning-tree-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# Minimum Spanning Tree Blitz

Entry for the make.fun bounty
[Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).

## Approach

`main.py` (Python 3.13, standard library only) reads the single graph
file in `MAKEFUN_INPUT_DIR` (default `/input`) and writes the answer to
the matching `.out` file in `MAKEFUN_OUTPUT_DIR` (default `/output`):
the exact total weight of a minimum spanning tree, or `-1` when the
graph is disconnected.

It runs Kruskal's algorithm with a few constant-factor choices aimed at
the timed ranking:

- The header is peeked at first, so a single vertex (answer `0`) and
  fewer than `n - 1` edges (answer `-1`) skip parsing the edge list.
- The whole file is tokenised and converted with `map(int, data.split())`,
  keeping parsing in C loops.
- Each non-loop edge is packed into one integer,
  `(weight << 32) | (u << 16) | v` (vertices fit in 16 bits since
  `n <= 50000`). Sorting those integers sorts by weight, with no tuple
  comparisons. Weights stay exact Python integers, so totals past
  `2^63` are written in full.
- Union-find uses union by size with path halving, inlined in the scan,
  and the scan stops the moment `n - 1` edges have been taken.

Self-loops are dropped while packing, parallel edges and equal weights
need no special handling, and a graph that never reaches `n - 1` taken
edges answers `-1`.

## Run

```sh
mkdir -p /tmp/in /tmp/out
printf '4 5\n0 1 1\n1 2 2\n2 3 3\n0 3 4\n1 3 5\n' > /tmp/in/case.in
MAKEFUN_INPUT_DIR=/tmp/in MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/case.out   # 6
```

## Test

```sh
python3 test_main.py
```

The tests cover the brief's examples, disconnected graphs, parallel
edges, self-loops, equal and zero weights, a single vertex, no edges,
and weights near `2^62` whose total passes `2^63`.
