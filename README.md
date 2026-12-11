[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Supa24/makefun-mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Supa24/makefun-mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# Minimum Spanning Tree Blitz solver

Kruskal's algorithm tuned for CPython speed: the input is split once and
parsed with `map(int, ...)` over strided token slices, each edge is packed
into a single integer `(weight, u, v)` (vertices fit in 16 bits) so sorting
is a fast C-level sort of plain ints, loops are dropped while packing, and
union-find uses negative-size roots with union by size. The scan stops as
soon as the tree is complete; a graph that never completes answers -1.
Weights and the total stay exact Python integers throughout.
