import random
import time

from engine.result import SearchResult
from engine.state import State

def hill_climbing(numbers, target, max_nodes=200_000, time_limit=10.0,
                  max_restarts=2000, seed=42):
    start_time = time.perf_counter()
    rng = random.Random(seed)  # fixed seed gives repeatable runs
    nodes_expanded = 0

    best_value = min(numbers, key=lambda n: abs(n - target))
    best_expression, best_steps = str(best_value), ()
    capped = False

    def remember(state):
        nonlocal best_value, best_expression, best_steps
        value = state.numbers[-1]
        if abs(value - target) < abs(best_value - target):
            best_value = value
            best_expression = state.expressions[-1]
            best_steps = state.steps

    for restart in range(max_restarts):
        if capped or best_value == target:
            break
        state = State.start(numbers)
        current = min(abs(n - target) for n in numbers)

        # after the first run, begin with a few random moves
        random_moves = rng.randint(1, 3) if restart else 0

        while best_value != target:
            if nodes_expanded >= max_nodes or time.perf_counter() - start_time >= time_limit:
                capped = True
                break
            children = list(state.successors())
            if not children:
                break
            nodes_expanded += 1

            if random_moves:
                state = rng.choice(children)
                random_moves -= 1
                current = min(abs(n - target) for n in state.numbers)
                remember(state)
                continue

            child = min(children, key=lambda c: abs(c.numbers[-1] - target))
            score = abs(child.numbers[-1] - target)
            remember(child)
            if score >= current:
                break  # stuck: restart
            state, current = child, score

    if best_value == target:
        status = "EXACT"
    else:
        status = "TIMEOUT" if capped else "CLOSEST"

    return SearchResult("HC", target, best_value, best_expression, status,
                        nodes_expanded, time.perf_counter() - start_time,
                        list(best_steps))