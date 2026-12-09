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

MAX_BITS = 64
started = time.perf_counter()
results = []

for p in range(64, 128):
    candidates = {"A1", "A2", "SPECIAL"}
    checked = 0
    witnesses = {}

    for m in range(MAX_BITS + 1):
        base = 2**m
        width = m + p.bit_count()

        suffixes = {0}
        suffixes.update(
            range(max(0, base - width), base)
        )

        for r in sorted(suffixes):
            n = p * base + r
            actual = attractor(n)

            expected = {
                "A1": 1,
                "A2": 2,
                "SPECIAL": 1 if r == 0 else 2
            }

            checked += 1

            for rule in list(candidates):
                if actual != expected[rule]:
                    candidates.remove(rule)

                    witnesses[rule] = {
                        "suffix_bits": m,
                        "suffix": r,
                        "number": n,
                        "actual": actual
                    }

            if not candidates:
                break

        if not candidates:
            break

    rule = next(iter(candidates)) if candidates else "MIXED"

    results.append({
        "prefix": p,
        "binary": bin(p)[2:],
        "popcount": p.bit_count(),
        "rule": rule,
        "checked": checked,
        "rejected_rules": witnesses
    })

    print(
        f"p={p:3d} | "
        f"{p:07b} | "
        f"ones={p.bit_count()} | "
        f"{rule:7s} | "
        f"checked={checked}",
        flush=True
    )

summary = {}

for rule in ("A1", "A2", "SPECIAL", "MIXED"):
    summary[rule] = [
        r["prefix"] for r in results
        if r["rule"] == rule
    ]

output = {
    "hypothesis_id": "MP-004",
    "experiment_id": "EXP-011",
    "max_suffix_bits": MAX_BITS,
    "summary": summary,
    "results": results,
    "elapsed_seconds": time.perf_counter() - started
}

file = Path(__file__).resolve().parent.parent
file = file / "results" / "experiment_011.json"
file.write_text(json.dumps(output, indent=4))

print()
print("SUMMARY")

for rule, prefixes in summary.items():
    print(f"{rule}: {len(prefixes)} prefixes")
    print(prefixes)

print("Elapsed seconds:", output["elapsed_seconds"])
print("Results saved:", file)
