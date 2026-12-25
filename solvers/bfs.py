import time
from collections import deque

from engine.result import SearchResult
from engine.state import State

def bfs(numbers, target, max_nodes=200_000, time_limit=10.0):
    start_time = time.perf_counter()
    start = State.start(numbers)
    queue = deque([start])
    visited = {start.key()}
    nodes_expanded = 0

    best_value = min(numbers, key=lambda n: abs(n - target))
    best_expression, best_steps = str(best_value), ()
    capped = False

    while queue and best_value != target:
        if nodes_expanded >= max_nodes or time.perf_counter() - start_time >= time_limit:
            capped = True
            break

        state = queue.popleft()
        nodes_expanded += 1

        for child in state.successors():
            value = child.numbers[-1]  # the newly made number
            if abs(value - target) < abs(best_value - target):
                best_value = value
                best_expression = child.expressions[-1]
                best_steps = child.steps
            if child.key() not in visited:
                visited.add(child.key())
                queue.append(child)

    if best_value == target:
        status = "EXACT"
    else:
        status = "TIMEOUT" if capped else "CLOSEST"

    return SearchResult("BFS", target, best_value, best_expression, status,
                        nodes_expanded, time.perf_counter() - start_time,
                        list(best_steps))