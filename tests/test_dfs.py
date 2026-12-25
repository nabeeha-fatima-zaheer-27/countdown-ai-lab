from solvers.dfs import dfs

NUMBERS = [25, 50, 75, 100, 3, 6]

def test_easy_target():
    assert dfs(NUMBERS, 150).status == "EXACT"

def test_medium_target():
    assert dfs(NUMBERS, 643).status == "EXACT"

def test_impossible_target():
    result = dfs([1, 1, 2, 2, 3, 3], 999)
    assert (result.status, result.best_value) == ("CLOSEST", 81)

def test_node_cap():
    assert dfs(NUMBERS, 952, max_nodes=1).status == "TIMEOUT"