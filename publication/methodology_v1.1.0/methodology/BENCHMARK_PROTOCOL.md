# Benchmark protocol

Status: design only; no data generated, model trained, or experiment run. The author must review and approve this task before large-scale experiments. Resource ceilings and a small pilot must be accepted before any large run; the numerical ceilings in this document are proposed maximums, not an authorization.

## Common task and baselines

Use the fixed original map from [METHODOLOGY](METHODOLOGY.md). For an integer n, an outcome label is A1 or A2 only if a finite exact trajectory reaches an element of that respective known cycle. Record the full witness or a separately verifiable chain with hashes. At a predeclared step cap, any other case is UNKNOWN; detecting a different cycle is recorded separately as an anomaly and is not labeled A1/A2. No assumption of basin exhaustiveness is made.

Representation arms must receive identical starts, label evidence, candidate-selection budget and output grammar. Compare canonical binary and ternary encodings, residue projection and popcount feature against constant and parity baselines. Lossless versus lossy is a property of the full representation, not a guarantee of prediction performance. Features may use only the starting integer, never the label, future steps or knowledge of the validation outcomes.

## Separation and exposure

Preassign D, V and S as specified in [EXP-PRISM-001](EXP-PRISM-001.md). They contain disjoint starting integers, but historical EXP-003 covered 1 through 10⁹ and other historical experiments sampled large prefixes. Thus D and V, and potentially S, are historically exposed; V and S are reserved for this protocol only and must not be described as historically untouched or statistically independent. Prefix or trajectory intersections and common cycle endpoints create dependence; a split of starts is not an independent-trajectory split. Record shared nonterminal trajectory nodes between D and each held-out split and report a secondary sensitivity analysis excluding starts whose witnessed paths intersect D before a known cycle; if none remain, report NA. Even that analysis does not prove independence. Do not query or inspect held-out labels while fitting or selecting candidates. Blind label generation can be delegated to an independent reviewer; current AI work is not external review.

To avoid data leakage, freeze code, exact source hashes, grammar, tie-breaks and candidate selections using D before calculating held-out metrics; register immutable snapshots and UTC timestamps. If V or S results guide any further selection, mark that partition consumed and define a newly registered holdout for future work. Any overlap with prior published or researcher-known observations must be disclosed. Separate independently implemented label checks from heuristic candidate generation. Do not assert unbiased inference or iid confidence intervals for deterministic integer intervals.

## Evidence and limits

Use exact integer arithmetic, independently check each stated known-cycle witness and preserve cap hits, observed other cycles, disagreements, failures and seeds. Report performance per arm, split and uncertainty status under [EVALUATION_METRICS](EVALUATION_METRICS.md); preserve all zero-coverage arms. A finite counterexample is useful only after independent verification. A finite success does not prove a universal rule, MP-001, or a density claim. One map and one fixed grammar cannot establish superiority of a representation as a general methodology.
