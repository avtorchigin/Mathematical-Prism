# Frozen experiment: CEG-001

## Candidate grammar and truth

Inputs are pairs (b,n), integers b≥2,n≥1. Canonical base-b digits; target is exact repeated-division membership in powers of b. Enumerate in fixed order all Boolean typed predicates `digit_sum mod k = c` for k=2..12, c=0..3, followed by `feature=c` for feature digit_sum, count_ones and count_nonzero and c=0..3. Constants and operations are expression-tree nodes with unit weights: direct equality 3 nodes, modulo equality 5 nodes, no nesting or arbitrary per-number exceptions. Grammar length 56. This generic grammar contains the known criterion as an ordinary candidate, not an outcome-specific branch.

## Disjoint data and comparison

Discovery D={(b,n): b=2..5,n=1..12}. Exhaustive counterexample E={(b,n): b=2..8,n=13..512} ∪ {(b,n): b=6..8,n=1..12}, sorted by (n,b). Structured extra S={(b,b^k+d):b=2..8,k=1..15,d∈{-1,0,1},n>512}; add n=2^80±1 and 2^80 for b=2..8 and 1000 pseudorandom integers from [10^6,10^12] with bases 2..8, seed 15015. Deduplicate S and keep E/S disjoint. Both are exposed counterexample-search data. Final holdout H={(b,n):b=9..12,n=1..1024}; H is pairwise disjoint from D,E,S and is not used for synthesis or refinement.

Compute the complete 56×(D∪E∪S) candidate/label matrix once, with candidate-object evaluations counted. The CEGIS loop uses the precomputed matrix as an oracle: select the first remaining discovery-consistent candidate, find its first mismatch in sorted E followed by sorted S, add it as an exposed constraint, and repeat ≤20 iterations. All rejected candidates and first counterexamples are recorded. Baseline uses the same computed matrix but chooses the first discovery-consistent candidate without using E/S labels; its output is evaluated against the same H only after both selections are frozen. Exact same maximum/actual matrix allocation does not imply equal real-world compute efficiency. Final H is evaluated only for the two selected expressions; if they coincide, each is separately counted. No data-dependent grammar changes.

Record all 56 candidate IDs, ASTs, nodes/depth, full discovery error counts, counterexample histories, all matrix errors, holdout accuracy and confusion counts, evaluation/encoding wall times and expression calls. Every candidate has a separate E first-mismatch found by exhaustive ordered pool scan; this is minimal within E's (n,b) order only, not globally. Record random seed, disjointness and content hashes. Max 5,000,000 expression evaluations; supervisor timeout 600 seconds, sampled peak child memory target 2 GiB and output target 512 MiB, checkpoint after matrix and before diagnostics. No adaptive conclusions from H.

## Bounded Torchigin diagnostic

For MP-004 compare p=103,117 and all suffixes m=0..5 with T unchanged. Run at most 300 transitions per number; classify only actual attainment of A1 or A2, otherwise unknown. Store trajectory certificates; finite agreement is not a universal proof and unknown outcomes are not divergence. For MP-005 inspect candidate prefix rules p=65,66,98,104,118, all suffixes m=0..4, same limit; report finite agreement, unknowns and errors only. These are tiny diagnostics and not a re-run of historical large experiments. Count transitions separately from expression evaluations. No stochastic/Bitcoin data is loaded.
