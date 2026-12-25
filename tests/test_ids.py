from solvers.bfs import bfs
from solvers.ids import ids

NUMBERS = [25, 50, 75, 100, 3, 6]

def test_easy_target():
    assert ids(NUMBERS, 150).steps == ["25 * 6 = 150"]

def test_same_length_as_bfs():
    assert len(ids(NUMBERS, 643).steps) == len(bfs(NUMBERS, 643).steps)

def test_impossible_target():
    result = ids([1, 1, 2, 2, 3, 3], 999)
    assert (result.status, result.best_value) == ("CLOSEST", 81)

def test_node_cap():
    assert ids(NUMBERS, 952, max_nodes=1).status == "TIMEOUT"