# eve14-vertex-cover

[![make.fun · u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/Xyzar29/eve14-vertex-cover/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/Xyzar29/eve14-vertex-cover/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Exact minimum vertex cover sizes for batches of up to 64 undirected graphs
of up to 40 vertices, in pure Python (standard library only). Least CPU wins,
so the solver is built around bitmask branch and bound.

## How it works

A minimum vertex cover is the complement of a maximum independent set, and
a maximum independent set of a graph is a maximum clique of its complement,
so `main.py` computes that clique size and subtracts from the vertex count.
Adjacency is stored as Python integer bitmasks. Vertices of degree at most
one are peeled first (a leaf is always in some maximum independent set, so
forests and sparse fringes vanish), sparse cores are relabelled by ascending
degree, and the remaining core is solved by a Tomita-style branch and bound
whose greedy colouring of the candidate set — bitset colour classes — bounds
every branch. Duplicate and reversed edge lines collapse naturally into the
bitmasks.

## Run it

In grading, the program reads the batch from `/input/<id>.in` and writes one
integer per line to `/output/<id>.out`. For local checks it also accepts the
batch on standard input:

```sh
python3 main.py < sample.txt
```

Input: line 1 is `T`; each graph is `N M` followed by `M` lines `u v`.
Output: the exact minimum vertex cover size of each graph, one per line.

---

<sub>Entered on [make.fun](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd) · referral code `86zc8pnt` (https://make.fun/r/86zc8pnt)</sub>
