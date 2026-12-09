import json
import time
from pathlib import Path
from functools import lru_cache

@lru_cache(maxsize=200000)
def attractor(n):
    seen = set()

    while n not in (1, 2, 5, 7, 10):
        if n in seen or len(seen) >= 100000:
            raise RuntimeError(f"Anomaly: {n}")

        seen.add(n)
        n = n // 2 if n % 2 == 0 else n + n.bit_count()

    return 1 if n in (1, 2) else 2

constant_prefixes = [
    65, 66, 68,
    67, 69, 100, 112,
    99, 102, 105, 106, 108,
    113, 114, 116, 120,
    107, 109, 110, 115, 121, 122,
    111, 119, 123
]

special_prefixes = [98, 104]
prefixes = constant_prefixes + special_prefixes

MAX_BITS = 256
started = time.perf_counter()
results = []

for p in prefixes:
    checked = 0
    mismatches = 0
    first_mismatch = None

    for m in range(MAX_BITS + 1):
        base = 2**m
        width = m + p.bit_count()

        suffixes = {0}
        suffixes.update(
            range(max(0, base - width), base)
        )

        for r in sorted(suffixes):
            n = p * base + r

            expected = (
                1 if p in special_prefixes and r == 0
                else 2
            )

            actual = attractor(n)
            checked += 1

            if actual != expected:
                mismatches += 1

                if first_mismatch is None:
                    first_mismatch = {
                        "suffix_bits": m,
                        "suffix": r,
                        "number": n,
                        "expected": expected,
                        "actual": actual
                    }

    result = {
        "prefix": p,
        "binary": bin(p)[2:],
        "checked": checked,
        "mismatches": mismatches,
        "first_mismatch": first_mismatch
    }

    results.append(result)

    print(
        f"p={p:3d} | "
        f"binary={p:07b} | "
        f"checked={checked:6d} | "
        f"mismatches={mismatches}",
        flush=True
    )

output = {
    "hypothesis_id": "MP-004",
    "experiment_id": "EXP-010",
    "max_suffix_bits": MAX_BITS,
    "total_checked": sum(r["checked"] for r in results),
    "total_mismatches": sum(r["mismatches"] for r in results),
    "elapsed_seconds": time.perf_counter() - started,
    "results": results
}

file = Path(__file__).resolve().parent.parent
file = file / "results" / "experiment_010.json"
file.write_text(json.dumps(output, indent=4))

print("Total checked:", output["total_checked"])
print("Total mismatches:", output["total_mismatches"])
print("Elapsed seconds:", output["elapsed_seconds"])
print("Results saved:", file)
