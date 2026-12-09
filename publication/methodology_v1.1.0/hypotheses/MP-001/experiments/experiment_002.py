import json
import time
from collections import Counter
from pathlib import Path

LIMIT = 1_000_000

def transform(n):
    if n % 2 == 0:
        return n // 2
    return n + n.bit_count()

def run_experiment(limit):
    memo = {}
    counts = Counter()
    started = time.perf_counter()

    for n in range(1, limit + 1):
        x = n
        path = []
        seen = {}

        while x not in memo and x not in seen:
            seen[x] = len(path)
            path.append(x)
            x = transform(x)

        if x in memo:
            cycle = memo[x]
        else:
            cycle = path[seen[x]:]
            i = cycle.index(min(cycle))
            cycle = tuple(cycle[i:] + cycle[:i])
            print("Discovered cycle:", cycle)

        for value in path:
            memo[value] = cycle

        counts[cycle] += 1

    elapsed = time.perf_counter() - started

    result = {
        "hypothesis_id": "MP-001",
        "experiment_id": "EXP-002",
        "tested_numbers": limit,
        "elapsed_seconds": elapsed,
        "cycles": [
            {
                "cycle": list(cycle),
                "count": count,
                "percentage": count / limit * 100
            }
            for cycle, count in sorted(counts.items())
        ]
    }

    output = Path(__file__).resolve().parent.parent
    output = output / "results" / "experiment_002.json"
    output.write_text(json.dumps(result, indent=4))

    print(json.dumps(result, indent=4))
    print("Results saved:", output)

if __name__ == "__main__":
    run_experiment(LIMIT)
