# CEG-001 results

## Refinement and generalization

The ordered grammar contains 56 generic predicates. D has 48 pairs, exhaustive exposed pool E has 3,536 pairs, structured/random pool S has 1,248 pairs, and held-out H has 4,096 pairs. These sets are pairwise disjoint as pairs. Across nine iterations, the finite CEGIS-style loop rejected eight residue predicates and selected the generic three-node predicate `digit_sum=1`. All eight exposed counterexamples and their rejected candidates are recorded in [REFINEMENT_HISTORY.json](REFINEMENT_HISTORY.json). The first rejected predicate was `digit_sum mod 5 = 1`, contradicted by (b,n)=(7,6): digit sum 6 is congruent to 1 modulo 5, but 6 is not a power of 7. It is first within the ordered E pool; global minimality is not asserted.

The discovery-only baseline selected that same five-node residue predicate without counterexample feedback. On unseen bases 9..12 with n=1..1024, it made 808 errors of 4,096 (accuracy 80.27%, sensitivity 14/14, specificity 3,274/4,082). The refined candidate made zero errors on those finite cases. This dataset is highly imbalanced, accuracy alone is misleading, and the same complete matrix was precomputed for both methods. This is a bounded contrast, not a general statistical performance estimate.

The selected digit-sum predicate is proved for every integer base b≥2 and positive n in [PROOFS.md](PROOFS.md). It is a known mathematical result recovered through a generic grammar; the expression was not returned by a target-specific special-case rule. Conversely, holding out bases 9..12 and finding no counterexample by itself would not prove the infinite theorem.

## Torchigin diagnostic

All 63 aligned suffix pairs for 103 and 117 at m=0..5 attained known cycles with zero disagreements and zero unknowns. The 155 prefix cases for 65,66,98,104,118 at m=0..4 all attained their expected known cycle, also with zero unknowns. There were 4,749 trajectory transitions; every step and endpoint is retained. These finite outcomes do not prove MP-004, any universal prefix rule or MP-005; previously recorded results cover stronger finite ranges.

## Resource and interpretation boundaries

The full search used 278,784 candidate-object evaluations, including the shared precomputed matrix and both held-out assessments. Matrix conversion time and each candidate's evaluation time are in run_CEG-001/results.json; held-out encoding and total timing are separately recorded, but refinement-loop overhead and formal proof complexity were not measured separately. Baseline and refinement use the same precomputed matrix allocation; this is not an operationally optimized equal-runtime comparison. The positional encoding cost and all generic feature operations remain implementation-dependent. No unbounded symbolic counterexample solver or formal theorem checker was used.
