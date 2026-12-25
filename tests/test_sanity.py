import pytest

from solvers.bfs import bfs
from solvers.dfs import dfs
from solvers.hill_climbing import hill_climbing
from solvers.ids import ids

SOLVERS = [bfs, dfs, ids, hill_climbing]
NUMBERS = [25, 50, 75, 100, 3, 6]

@pytest.mark.parametrize("solve", SOLVERS)
def test_node_cap_is_respected(solve):
    assert solve(NUMBERS, 952, max_nodes=50).nodes_expanded <= 50

@pytest.mark.parametrize("solve", SOLVERS)
def test_time_limit_stops_search(solve):
    assert solve(NUMBERS, 952, time_limit=0).status == "TIMEOUT"

@pytest.mark.parametrize("solve", SOLVERS)
def test_target_already_on_board(solve):
    result = solve(NUMBERS, 100)
    assert (result.status, result.nodes_expanded) == ("EXACT", 0)