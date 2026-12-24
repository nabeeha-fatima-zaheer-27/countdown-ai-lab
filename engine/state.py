from dataclasses import dataclass
from itertools import combinations

OPERATORS = ("+", "-", "*", "/")

def apply_operator(a: int, b: int, op: str) -> int | None:
    """Return the result of a op b, or None if the move is illegal."""
    if op == "+":
        return a + b
    if op == "*":
        return a * b
    if op == "-":
        return a - b if a > b else None
    if op == "/":
        return a // b if b != 0 and a % b == 0 else None
    raise ValueError(f"Unknown operator: {op}")

@dataclass(frozen=True)
class State:
    numbers: tuple[int, ...]
    expressions: tuple[str, ...]
    steps: tuple[str, ...] = ()

    @classmethod
    def start(cls, numbers):
        return cls(tuple(numbers), tuple(str(n) for n in numbers))

    def apply(self, i: int, j: int, op: str):
        """Combine the numbers at positions i and j. Return a new State or None."""
        a, b = self.numbers[i], self.numbers[j]
        value = apply_operator(a, b, op)
        if value is None:
            return None
        rest = [k for k in range(len(self.numbers)) if k not in (i, j)]
        expression = f"({self.expressions[i]} {op} {self.expressions[j]})"
        return State(
            tuple(self.numbers[k] for k in rest) + (value,),
            tuple(self.expressions[k] for k in rest) + (expression,),
            self.steps + (f"{a} {op} {b} = {value}",),
        )

    def successors(self):
        """Yield every state reachable in one legal move."""
        for i, j in combinations(range(len(self.numbers)), 2):
            if self.numbers[i] < self.numbers[j]:
                i, j = j, i  # larger number goes first
            for op in OPERATORS:
                                
                if op in ("*", "/") and self.numbers[j] == 1:
                    continue  # x * 1 and x / 1 change nothing
                child = self.apply(i, j, op)
                if child is not None:
                    yield child
    def key(self):
        """States with the same numbers are duplicates, in any order."""
        return tuple(sorted(self.numbers))