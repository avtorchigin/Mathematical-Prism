import json
import time
from pathlib import Path

memo = {1: 1, 2: 1, 5: 2, 7: 2, 10: 2}

def attractor(n):
    path = []
    seen = set()

    while n not in memo:
        if n in seen or len(path) >= 100000:
            raise RuntimeError(f"Anomaly: {n}")

        seen.add(n)
        path.append(n)
        n = n // 2 if n % 2 == 0 else n + n.bit_count()

    group = memo[n]

    for value in path:
        memo[value] = group

    return group

results = []
started = time.perf_counter()

for k in range(12, 24):
    base = 2**k
    start = 103 * base // 64
    shift = 7 * base // 32
    length = base // 64

    matches = 0
    mismatches = 0
    first_mismatch = None

    for n in range(start + 1, start + length + 1):
        a = attractor(n)
        b = attractor(n + shift)

        if a == b:
            matches += 1
        else:
            mismatches += 1
            if first_mismatch is None:
                first_mismatch = [n, n + shift, a, b]

    result = {
        "power": k,
        "shift": shift,
        "tested_pairs": length,
        "matches": matches,
        "mismatches": mismatches,
        "match_percentage": matches / length * 100,
        "first_mismatch": first_mismatch
    }

    results.append(result)

    print(
        f"k={k:2d} | "
        f"pairs={length:7d} | "
        f"matches={matches:7d} | "
        f"mismatches={mismatches:7d} | "
        f"{matches / length * 100:.6f}%",
        flush=True
    )

output = {
    "hypothesis_id": "MP-001",
    "experiment_id": "EXP-007",
    "elapsed_seconds": time.perf_counter() - started,
    "results": results
}

file = Path(__file__).resolve().parent.parent
file = file / "results" / "experiment_007.json"
file.write_text(json.dumps(output, indent=4))

print("Results saved:", file)
