import json
import time
from pathlib import Path
from collections import defaultdict
from functools import lru_cache

@lru_cache(maxsize=500000)
def attractor(n):
    seen = set()

    while n not in (1, 2, 5, 7, 10):
        if n in seen or len(seen) >= 100000:
            raise RuntimeError(f"Anomaly: {n}")

        seen.add(n)
        n = n // 2 if n % 2 == 0 else n + n.bit_count()

    return 1 if n in (1, 2) else 2

started = time.perf_counter()
groups = defaultdict(list)

M = 10
base = 2**M

for p in range(64, 128):
    signature = bytes(
        attractor(p * base + r)
        for r in range(base)
    )

    key = (p.bit_count(), signature)
    groups[key].append(p)

results = []

for (weight, signature), prefixes in groups.items():
    if len(prefixes) < 2:
        continue

    result = {
        "popcount": weight,
        "prefixes": prefixes,
        "binary": [bin(p)[2:] for p in prefixes],
        "attractor_1_count": signature.count(1),
        "attractor_2_count": signature.count(2),
        "constant_signature": len(set(signature)) == 1
    }

    results.append(result)

    print(
        f"Prefixes: {prefixes} | "
        f"ones={weight} | "
        f"A1={signature.count(1)} | "
        f"A2={signature.count(2)}",
        flush=True
    )

output = {
    "hypothesis_id": "MP-004",
    "experiment_id": "EXP-009",
    "suffix_bits": M,
    "tested_prefixes": 64,
    "tested_numbers": 64 * base,
    "matching_groups": results,
    "elapsed_seconds": time.perf_counter() - started
}

file = Path(__file__).resolve().parent.parent
file = file / "results" / "experiment_009.json"
file.write_text(json.dumps(output, indent=4))

print("Matching groups:", len(results))
print("Results saved:", file)
