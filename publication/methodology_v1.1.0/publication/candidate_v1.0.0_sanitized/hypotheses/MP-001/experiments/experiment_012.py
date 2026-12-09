import json
import time
from pathlib import Path
from functools import lru_cache

MAX_PREFIX_BITS = 16
MAX_SUFFIX_BITS = 32

@lru_cache(maxsize=500000)
def attractor(n):
    seen = set()

    while n not in (1, 2, 5, 7, 10):
        if n in seen or len(seen) >= 100000:
            raise RuntimeError(f"Anomaly: {n}")

        seen.add(n)
        n = n // 2 if n % 2 == 0 else n + n.bit_count()

    return 1 if n in (1, 2) else 2


def classify(p):
    candidates = {"A1", "A2", "SPECIAL"}

    for m in range(MAX_SUFFIX_BITS + 1):
        base = 2**m
        width = m + p.bit_count()

        suffixes = {0}
        suffixes.update(
            range(max(0, base - width), base)
        )

        for r in sorted(suffixes):
            actual = attractor(p * base + r)

            expected = {
                "A1": 1,
                "A2": 2,
                "SPECIAL": 1 if r == 0 else 2
            }

            candidates = {
                rule for rule in candidates
                if actual == expected[rule]
            }

            if not candidates:
                return "MIXED"

    return next(iter(candidates))


started = time.perf_counter()

active = list(range(64, 128))
resolved = []
summary = []

for bits in range(7, MAX_PREFIX_BITS + 1):
    next_active = []
    counts = {
        "A1": 0,
        "A2": 0,
        "SPECIAL": 0,
        "MIXED": 0
    }

    for p in active:
        rule = classify(p)
        counts[rule] += 1

        if rule == "MIXED":
            next_active.extend([2*p, 2*p+1])
        else:
            resolved.append({
                "prefix": p,
                "binary": bin(p)[2:],
                "bits": bits,
                "rule": rule
            })

    unresolved = counts["MIXED"] / 2**(bits-1)
    coverage = (1 - unresolved) * 100

    result = {
        "prefix_bits": bits,
        "tested": len(active),
        "counts": counts,
        "coverage_percentage": coverage
    }

    summary.append(result)

    print(
        f"bits={bits:2d} | "
        f"tested={len(active):6d} | "
        f"A1={counts['A1']:5d} | "
        f"A2={counts['A2']:5d} | "
        f"SPECIAL={counts['SPECIAL']:5d} | "
        f"MIXED={counts['MIXED']:5d} | "
        f"coverage={coverage:.6f}%",
        flush=True
    )

    active = next_active

    if not active:
        break

output = {
    "hypothesis_id": "MP-004",
    "experiment_id": "EXP-012",
    "max_prefix_bits": MAX_PREFIX_BITS,
    "max_suffix_bits": MAX_SUFFIX_BITS,
    "summary": summary,
    "resolved_prefixes": resolved,
    "elapsed_seconds": time.perf_counter() - started
}

file = Path(__file__).resolve().parent.parent
file = file / "results" / "experiment_012.json"
file.write_text(json.dumps(output, indent=4))

print("Resolved prefixes:", len(resolved))
print("Elapsed seconds:", output["elapsed_seconds"])
print("Results saved:", file)
