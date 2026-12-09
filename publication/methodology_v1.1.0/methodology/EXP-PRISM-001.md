# EXP-PRISM-001 — comparative representation benchmark

Status: preregistration proposal, not executed. ID is separate from EXP-001–EXP-012 and must not overwrite those results. Fixed Direction A target: T(n)=n/2 for even n, otherwise n+popcount₂(n). Known cycles A1=(1,2), A2=(5,7,10); actual attainment only. Prior observations in historical runs are not new experiment results.

## Preassigned datasets

Starting integers: discovery D={1,…,4096}; validation V={4097,…,8192}; length-shift evaluation S={2³⁰,…,2³⁰+4095}. Each has 4096 distinct starts, pairwise disjoint; no random sampling or seed. D and V lie inside a previously reported historical range and S may overlap prior special tests. These are held out from *this protocol*, not demonstrably unseen by humans or prior experiments. Before execution, a reviewer must document prior exposure and approve the budgets and label-blinding plan. This specification uses fixed ranges, not claims about their outcomes.

## Labels and independent check

Generate at most 10,000 T applications per start using exact integers; test for membership in either cycle before each application and again after the last. Output A1/A2 only on attainment, else UNKNOWN; detect and separately record repeated non-known states if implemented. Store full trajectories or hash-addressed chain certificates; cap hits and non-known cycles remain unresolved for known-basin metrics. A second implementation, independently written without importing the first transition or cycle code, must check every reported T step, starting integer and endpoint. Report disagreements without deleting data. No result file is created by this specification.

## Reproducible candidate search

The outcome is a one-class selective rule: when predicate g(n) is true predict A1 or A2, otherwise abstain. Four arm-specific predicate grammars, with digits indexed from the least significant end and absent higher digits treated as 0:

- Binary: g(n) is bit j equals b, j∈{0,…,7}, b∈{0,1}; full representation REP-001.
- Ternary: g(n) is ternary digit j equals b, j∈{0,…,7}, b∈{0,1,2}; full representation REP-003 with b=3. T still uses binary popcount.
- Residue: g(n) is n mod 30 equals k, k∈{0,…,29}; REP-005.
- Weight feature: g(n) is popcount₂(n) mod 4 equals k, k∈{0,1,2,3}; derived from REP-006.

For each predicate and each predicted class separately, on D compute K = number covered with certified label, C = correctly predicted among these K, E=K−C, and U = covered UNKNOWN. Admit only candidates with K≥32 and C/K≥0.90. Select at most one per arm, maximizing lexicographically (C, −E, −U); break exact ties by the lexicographically smallest ASCII string `arm|predicate|class` with class `A1` or `A2`. If no candidate qualifies, output NONE. Unknowns never contribute to C or K. Freeze all four selected rules before opening V or S. This deliberately simple fixed search is a comparator, not an optimized representation-discovery algorithm. Also report the constant A1 and A2 predictors and both parity-based predicates with classes selected on D by the same criterion; freeze before validation.

## Evaluation and resource control

For each selected rule and each split report N, covered starts P, certified covered K, correct C, errors E, unknown U=P−K, coverage P/N, certified precision C/K where K>0, and interval [C/P,(C+U)/P] where P>0. These are worst-case accounting bounds, not statistical confidence intervals. Report per-stratum performance and the [benchmark dependency sensitivity](BENCHMARK_PROTOCOL.md). Measure time and peak memory including representation construction and output generation under identical hardware and software; record source and dataset SHA-256, machine, Python and OS versions, run ID, UTC start/end, elapsed time, operator, arguments, storage, limitations and all failures. The known-label trajectory generator may dominate cost and must be reported separately and identically across arms. Record new outputs under a unique run directory.

Before a future full run, estimate disk from pilot trajectory lengths, time from pilot throughput and the hard cap of 122,880,000 transition applications for 12,288 starts, plus independent verification; estimate memory from a streaming implementation and certificate bounds. No algorithm, implementation, experiment execution, or large-run approval is implied by this proposal. A separate bounded pilot needs its own run ID and output path; approval for a large run remains mandatory. No conclusion of superiority is currently claimed.
