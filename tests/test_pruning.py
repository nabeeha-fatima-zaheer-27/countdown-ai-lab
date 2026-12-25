from itertools import permutations

import pytest

from engine.state import State

def brute_force(numbers):
    """All positive values, with no pruning and no deduplication."""
    found = set(numbers)
    for i, j in permutations(range(len(numbers)), 2):
        a, b = numbers[i], numbers[j]
        rest = [n for k, n in enumerate(numbers) if k not in (i, j)]
        results = [a + b, a * b]
        if a >= b:
            results.append(a - b)
        if b != 0 and a % b == 0:
            results.append(a // b)
        for value in results:
            found |= brute_force(rest + [value])
    return found - {0}

def pruned_search(numbers):
    """All values our engine can reach, with pruning and deduplication."""
    start = State.start(numbers)
    stack, visited, found = [start], {start.key()}, set(numbers)
    while stack:
        for child in stack.pop().successors():
            found.add(child.numbers[-1])
            if child.key() not in visited:
                visited.add(child.key())
                stack.append(child)
    return found

@pytest.mark.parametrize("numbers", [
    [25, 6, 3, 1],
    [2, 2, 4, 4],
    [1, 5, 10, 25, 3],
])
def test_pruning_drops_no_values(numbers):
    assert pruned_search(numbers) == brute_force(numbers)