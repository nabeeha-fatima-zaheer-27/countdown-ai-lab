import time

from engine.result import SearchResult
from engine.state import State

def ids(numbers, target, max_nodes=200_000, time_limit=10.0):
    start_time = time.perf_counter()
    start = State.start(numbers)
    nodes_expanded = 0  # shared budget across all depths

    best_value = min(numbers, key=lambda n: abs(n - target))
    best_expression, best_steps = str(best_value), ()
    capped = False

    for depth_limit in range(1, len(numbers)):
        stack = [start]
        visited = {start.key()}  # reset for every depth

        while stack and best_value != target:
            if nodes_expanded >= max_nodes or time.perf_counter() - start_time >= time_limit:
                capped = True
                break

            state = stack.pop()
            nodes_expanded += 1

            for child in state.successors():
                value = child.numbers[-1]
                if abs(value - target) < abs(best_value - target):
                    best_value = value
                    best_expression = child.expressions[-1]
                    best_steps = child.steps
                if len(child.steps) < depth_limit and child.key() not in visited:
                    visited.add(child.key())
                    stack.append(child)

        if capped or best_value == target:
            break

    if best_value == target:
        status = "EXACT"
    else:
        status = "TIMEOUT" if capped else "CLOSEST"

    return SearchResult("IDS", target, best_value, best_expression, status,
                        nodes_expanded, time.perf_counter() - start_time,
                        list(best_steps))