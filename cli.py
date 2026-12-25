import argparse

from solvers.bfs import bfs
from solvers.dfs import dfs
from solvers.hill_climbing import hill_climbing
from solvers.ids import ids

def main():
    parser = argparse.ArgumentParser(description="Countdown AI Lab solvers")
    parser.add_argument("target", type=int)
    parser.add_argument("numbers", type=int, nargs=6)
    parser.add_argument("--no-restart", action="store_true",
                        help="run Hill Climbing only once")
    args = parser.parse_args()

    results = [solve(args.numbers, args.target) for solve in (bfs, dfs, ids)]
    options = {"max_restarts": 1} if args.no_restart else {}
    results.append(hill_climbing(args.numbers, args.target, **options))

    for r in results:
        print(f"{r.algorithm:4} {r.status:8} value={r.best_value:<5} error={r.error:<4} "
              f"nodes={r.nodes_expanded:<7} time={r.time_seconds:.3f}s")
        print(f"     {r.expression}")

if __name__ == "__main__":
    main()