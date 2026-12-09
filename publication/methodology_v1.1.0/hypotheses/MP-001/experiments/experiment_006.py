import json
import time
import sys
from pathlib import Path

LIMIT = int(sys.argv[1]) if len(sys.argv) > 1 else 2**24
MAX_STEPS = 100_000

output = Path(__file__).resolve().parent.parent / "results"
memo = bytearray(LIMIT + 1)

for n in (1, 2):
    if n <= LIMIT:
        memo[n] = 1

for n in (5, 7, 10):
    if n <= LIMIT:
        memo[n] = 2

counts = [0, 0, 0]
checkpoints = []
targets = {
    2**k + j * 2**(k - 8)
    for k in range(20, 24)
    for j in range(257)
}
started = time.perf_counter()

def transform(n):
    return n // 2 if n % 2 == 0 else n + n.bit_count()

for n in range(1, LIMIT + 1):
    x = n
    path = []
    seen = set()

    while True:
        if x <= LIMIT and memo[x]:
            group = memo[x]
            break

        if x in seen or len(path) >= MAX_STEPS:
            reason = "unknown_cycle" if x in seen else "step_limit"
            result = {
                "reason": reason,
                "start": n,
                "trajectory": path,
                "last_value": x
            }
            file = output / f"anomaly_{LIMIT}.json"
            file.write_text(json.dumps(result, indent=4))
            print("ANOMALY:", reason, n, flush=True)
            sys.exit(1)

        seen.add(x)
        path.append(x)
        x = transform(x)

    for value in path:
        if value <= LIMIT:
            memo[value] = group

    counts[group] += 1

    if n in targets:
        checkpoint = {
            "power": n.bit_length() - 1,
            "normalized_n": n / 2**(n.bit_length() - 1),
            "n": n,
            "attractor_1": counts[1],
            "attractor_2": counts[2],
            "percentage_1": counts[1] / n * 100,
            "percentage_2": counts[2] / n * 100
        }
        checkpoints.append(checkpoint)
        print("CHECKPOINT:", checkpoint, flush=True)

    if n % 1_000_000 == 0:
        elapsed = time.perf_counter() - started
        print(f"{n:,} / {LIMIT:,} | {elapsed:.2f} sec", flush=True)

result = {
    "hypothesis_id": "MP-001",
    "experiment_id": "EXP-006",
    "tested_numbers": LIMIT,
    "checkpoints": checkpoints,
    "elapsed_seconds": time.perf_counter() - started,
    "cycles": [
        {
            "cycle": [1, 2],
            "count": counts[1],
            "percentage": counts[1] / LIMIT * 100
        },
        {
            "cycle": [5, 7, 10],
            "count": counts[2],
            "percentage": counts[2] / LIMIT * 100
        }
    ]
}

file = output / f"experiment_006_{LIMIT}.json"
file.write_text(json.dumps(result, indent=4))
print(json.dumps(result, indent=4))
print("Results saved:", file)
