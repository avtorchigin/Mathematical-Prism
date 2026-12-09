import json
import time
from pathlib import Path

def attractor(n):
    seen = set()

    while n not in (1, 2, 5, 7, 10):
        if n in seen or len(seen) >= 100000:
            raise RuntimeError(f"Anomaly: {n}")

        seen.add(n)
        n = n // 2 if n % 2 == 0 else n + n.bit_count()

    return 1 if n in (1, 2) else 2

started = time.perf_counter()
results = []
total = 0
failures = 0

for m in range(129):
    base = 2**m
    checked = 0
    mismatches = 0
    first_mismatch = None

    for r in range(max(0, base - m - 5), base + 1):
        a = 103 * base + r
        b = 117 * base + r

        fa = attractor(a)
        fb = attractor(b)

        checked += 1

        if fa != fb:
            mismatches += 1
            if first_mismatch is None:
                first_mismatch = [a, b, fa, fb]

    total += checked
    failures += mismatches

    results.append({
        "suffix_bits": m,
        "checked_pairs": checked,
        "mismatches": mismatches,
        "first_mismatch": first_mismatch
    })

    if m % 8 == 0 or mismatches:
        print(
            f"m={m:3d} | "
            f"pairs={checked:4d} | "
            f"mismatches={mismatches}",
            flush=True
        )

output = {
    "hypothesis_id": "MP-001",
    "experiment_id": "EXP-008",
    "max_suffix_bits": 128,
    "total_pairs": total,
    "mismatches": failures,
    "elapsed_seconds": time.perf_counter() - started,
    "results": results
}

file = Path(__file__).resolve().parent.parent
file = file / "results" / "experiment_008.json"
file.write_text(json.dumps(output, indent=4))

print("Total pairs:", total)
print("Total mismatches:", failures)
print("Results saved:", file)
