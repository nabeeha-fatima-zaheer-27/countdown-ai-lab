from dataclasses import asdict, dataclass, field

STATUSES = ("EXACT", "CLOSEST", "TIMEOUT")

@dataclass
class SearchResult:
    algorithm: str
    target: int
    best_value: int
    expression: str
    status: str
    nodes_expanded: int
    time_seconds: float
    steps: list[str] = field(default_factory=list)

    def __post_init__(self):
        if self.status not in STATUSES:
            raise ValueError(f"Invalid status: {self.status}")
        if (self.status == "EXACT") != (self.error == 0):
            raise ValueError("Status must be EXACT if and only if error is 0")

    @property
    def error(self) -> int:
        return abs(self.best_value - self.target)

    def to_row(self) -> dict:
        return {**asdict(self), "error": self.error}