import random

LARGE = [25, 50, 75, 100]
SMALL = list(range(1, 11)) * 2

def random_board(rng=random):
    """Return six Countdown numbers and a target from 100 to 999."""
    large_count = rng.randint(0, 4)
    numbers = rng.sample(LARGE, large_count) + rng.sample(SMALL, 6 - large_count)
    return numbers, rng.randint(100, 999)