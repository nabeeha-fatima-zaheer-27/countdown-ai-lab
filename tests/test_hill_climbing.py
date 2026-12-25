from solvers.hill_climbing import hill_climbing

NUMBERS = [25, 50, 75, 100, 3, 6]

def test_easy_target():
    assert hill_climbing(NUMBERS, 150).status == "EXACT"

def test_impossible_target():
    result = hill_climbing([1, 1, 2, 2, 3, 3], 999)
    assert result.status == "CLOSEST"
    assert result.best_value <= 81

def test_node_cap():
    assert hill_climbing(NUMBERS, 952, max_nodes=1).status == "TIMEOUT"

def test_same_seed_same_result():
    first = hill_climbing(NUMBERS, 952)
    second = hill_climbing(NUMBERS, 952)
    assert first.expression == second.expression