import random

import pandas as pd

from engine.boards import random_board
from solvers.bfs import bfs
from solvers.dfs import dfs
from solvers.hill_climbing import hill_climbing
from solvers.ids import ids

BOARD_COUNT = 100
rng = random.Random(2026)  # same boards on every run
rows = []

for board in range(1, BOARD_COUNT + 1):
    numbers, target = random_board(rng)
    for solve in (bfs, dfs, ids, hill_climbing):
        row = solve(numbers, target, max_nodes=50_000, time_limit=2.0).to_row()
        del row["steps"]
        rows.append({"board": board, "numbers": " ".join(map(str, numbers)), **row})
    print(f"Board {board}/{BOARD_COUNT} done")

pd.DataFrame(rows).to_csv("benchmarks/results.csv", index=False)
print("Saved benchmarks/results.csv")