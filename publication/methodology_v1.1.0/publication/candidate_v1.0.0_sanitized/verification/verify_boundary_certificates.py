#!/usr/bin/env python3
"""Verify explicit boundary trajectories without assuming global convergence."""

import argparse
import datetime
import hashlib
import json
import platform
import sys
import time
import uuid
from pathlib import Path


def reject_duplicate_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def integer(value, name, minimum):
    if type(value) is not int or value < minimum:
        raise ValueError(f"{name} must be an integer >= {minimum}")
    return value


def transform(n):
    return n // 2 if n % 2 == 0 else n + bin(n).count("1")


def verify(entry):
    if not isinstance(entry, dict):
        raise ValueError("certificate must be an object")
    p = integer(entry.get("prefix"), "prefix", 1)
    m = integer(entry.get("suffix_bits"), "suffix_bits", 0)
    r = integer(entry.get("suffix"), "suffix", 0)
    if m > 4096:
        raise ValueError("suffix_bits exceeds verifier limit 4096")
    base = 1 << m
    if r >= base:
        raise ValueError("suffix is outside its bit-length domain")
    if r != 0 and r < max(0, base - m - bin(p).count("1")):
        raise ValueError("suffix is not in the required boundary set")
    group = entry.get("attractor")
    if group not in ("A1", "A2"):
        raise ValueError("attractor must be A1 or A2")
    path = entry.get("trajectory")
    if not isinstance(path, list) or not path or len(path) > 100001:
        raise ValueError("trajectory must contain 1..100001 integers")
    for value in path:
        integer(value, "trajectory element", 1)
    if path[0] != p * base + r:
        raise ValueError("trajectory start does not match prefix and suffix")
    for index, (left, right) in enumerate(zip(path, path[1:])):
        if transform(left) != right:
            raise ValueError(f"invalid transition at index {index}")
    terminals = {"A1": (1, 2), "A2": (5, 7, 10)}
    if path[-1] not in terminals[group]:
        raise ValueError("trajectory does not end at the stated known cycle")
    return {"prefix": p, "suffix_bits": m, "suffix": r,
            "attractor": group, "steps": len(path) - 1, "status": "verified"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    parser.add_argument("--output", type=Path, required=True,
                        help="new result path; existing files are never overwritten")
    args = parser.parse_args()
    start = time.perf_counter()
    started = datetime.datetime.now(datetime.timezone.utc).isoformat()
    raw = args.certificate.read_bytes()
    metadata = {
        "experiment_id": None,
        "run_id": "boundary-certificate-" + str(uuid.uuid4()),
        "started_utc": started,
        "algorithm": "explicit T-step verification with binary-string popcount",
        "parameters": {"certificate": str(args.certificate),
                       "output": str(args.output), "max_suffix_bits": 4096,
                       "max_trajectory_elements": 100001},
        "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "input_sha256": hashlib.sha256(raw).hexdigest(),
        "python": sys.version,
        "platform": platform.platform(),
        "seed": None,
        "limitations": "Verifies supplied trajectories only; does not establish boundary-set completeness or universal coverage.",
    }
    outcomes = []
    error = None
    try:
        data = json.loads(raw.decode("utf-8"), object_pairs_hook=reject_duplicate_keys)
        if not isinstance(data, dict) or data.get("schema") != "mp-boundary-trajectories-v1":
            raise ValueError("unsupported certificate schema")
        entries = data.get("certificates")
        if not isinstance(entries, list) or not entries:
            raise ValueError("certificates must be a nonempty array")
        for index, entry in enumerate(entries):
            try:
                outcomes.append(verify(entry))
            except (ValueError, TypeError) as exc:
                outcomes.append({"index": index, "status": "invalid", "reason": str(exc),
                                 "certificate": entry})
    except (ValueError, UnicodeError, TypeError) as exc:
        error = str(exc)
    ok = error is None and all(item["status"] == "verified" for item in outcomes)
    metadata.update({"duration_seconds": time.perf_counter() - start,
                     "status": "verified" if ok else "invalid",
                     "error": error, "outcomes": outcomes})
    with args.output.open("x", encoding="utf-8", newline="\n") as out:
        json.dump(metadata, out, indent=2, ensure_ascii=False)
        out.write("\n")
    print(f"{metadata['status']}: {args.output}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
