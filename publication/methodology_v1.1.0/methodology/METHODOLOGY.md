# Mathematical Prism methodology — development v1.1.0

Status: proposed research framework, not a claim of novelty or demonstrated effectiveness. [Catalog](REPRESENTATION_CATALOG.md) · [equivalence](REPRESENTATION_EQUIVALENCE.md) · [metrics](EVALUATION_METRICS.md) · [pipeline](DISCOVERY_PIPELINE.md) · [benchmark](BENCHMARK_PROTOCOL.md) · [prior art](PRIOR_ART.md) · [open problems](OPEN_PROBLEMS.md).

## Object and two directions

Fix a mathematical structure X, its domain, operations, equality, and a question Q. A representation is an explicitly typed map e:X→R together with its interpretation, domain, and, where claimed, decoder. A feature or projection f:X→Y can discard information. Representations are tools for obtaining observations and formulating statements about X; they do not in themselves change a definition or constitute a proof.

**Direction A, primary:** keep X, Q and every operation fixed. If e is lossless with decoder d on e(X), express a map T:X→X on encoded objects as Tₑ=e∘T∘d. For all x∈X, Tₑ(e(x))=e(T(x)). This identity follows by d(e(x))=x and is a correctness condition, not an experimental result. An efficient specialized implementation must be shown to implement this transported map. Non-injective features can reveal patterns, but in general cannot reconstruct T or x. Do not equate correlations between features with structural equivalence.

**Direction B:** specify a family {T_b} whose definition itself depends on representation parameter b. This is a different research question. For example, replacing binary popcount by base-b digit sum produces a new family, not a representation change of the original map. Comparing dynamics requires separately stating b, domain, transition, and any conjugacy actually proved. Direction B is outside EXP-PRISM-001.

## Status and practice

Separate definitions and formal consequences from proposed techniques, observed finite facts, hypotheses, counterexamples and theorems with proofs. Keep undefined, censored and unresolved cases visible. Freeze data construction and candidate-selection rules before independent validation; retain negative results and failed approaches. Review mathematical transitions independently and make computational certificates available. AI assistance and autonomous systems can generate and examine ideas but do not constitute independent external peer review. Publish only after authorization and rights review. Project licenses and attribution remain applicable.

The original map is fixed throughout Direction A: T(n)=n/2 for even n, otherwise n+popcount₂(n). Both displayed known cycles are fixed; no assumption that all trajectories reach either is allowed. The name is author-assigned, not established terminology. See [the project definitions](../theory/DEFINITIONS.md).
