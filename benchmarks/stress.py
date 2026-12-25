import tracemalloc

from solvers.bfs import bfs
from solvers.dfs import dfs
from solvers.hill_climbing import hill_climbing
from solvers.ids import ids

BOARDS = [
    ([25, 50, 75, 100, 3, 6], 952),  # four large, two small
    ([100, 75, 1, 2, 3, 4], 999),    # two large, four small
    ([9, 8, 10, 7, 6, 5], 997),      # all small
    ([25, 50, 75, 100, 9, 10], 101),
]

for numbers, target in BOARDS:
    print(numbers, "->", target)
    for solve in (bfs, dfs, ids, hill_climbing):
        tracemalloc.start()
        r = solve(numbers, target)
        peak = tracemalloc.get_traced_memory()[1] / 1_000_000
        tracemalloc.stop()
        print(f"  {r.algorithm:4} {r.status:8} error={r.error:<4} "
              f"nodes={r.nodes_expanded:<7} peak={peak:.1f} MB")