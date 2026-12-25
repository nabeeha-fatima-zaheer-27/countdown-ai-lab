from solvers.bfs import bfs

NUMBERS = [25, 50, 75, 100, 3, 6]

def test_easy_target():
    result = bfs(NUMBERS, 150)
    assert result.status == "EXACT"
    assert result.steps == ["25 * 6 = 150"]

def test_medium_target():
    assert bfs(NUMBERS, 643).status == "EXACT"

def test_impossible_target():
    result = bfs([1, 1, 2, 2, 3, 3], 999)
    assert (result.status, result.best_value) == ("CLOSEST", 81)

def test_node_cap():
    assert bfs(NUMBERS, 952, max_nodes=1).status == "TIMEOUT"