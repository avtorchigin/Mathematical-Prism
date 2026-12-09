# Evaluation metrics

All metrics are proposed, conditional on a declared finite dataset U, computational budget, representation and candidate grammar. Report numerators, denominators, unresolved outcomes, ties, uncertainty assumptions, and per-split values. None proves an infinite assertion. Use paired input sets and equal evaluation budgets when comparing arms; representation preprocessing counts toward cost.

| Criterion | Operational measurement and limitation |
| --- | --- |
| Coverage | For an abstaining rule, fraction of all starts in U on which it predicts; separately report fraction with independently certified known labels. Overlap between rules is not additive. |
| Compression | Total bits of an explicitly specified, decodable representation including parameter, model and residual/exception encoding, divided by a fixed baseline's total bits on identical inputs. Prefix-free code and decoder must be specified. Lower is not inherently better for proof. |
| Predictive accuracy | Correct predictions divided by predicted starts with independently certified labels; also report errors, unknown labels and their count over all predictions. For deterministic intervals this is descriptive, not a sampling confidence guarantee. |
| Computational cost | Wall and CPU time, peak memory, input size, hardware, software, runs and preprocessing included; record timeouts and cap. Compare same hardware and resource limit. |
| Simplicity | Predeclared token count under a published grammar, including constants, operators and parameters. It depends on the grammar; do not confuse it with shortest proof or Kolmogorov complexity. |
| Proof utility | Record the number of proposed claims for which an independently checkable proof was completed, divided by claims pursued, plus time and failed attempts; report reviewer criteria and both counts. This is an outcome measure, not a real-time measure of mathematical depth. |
| Generalizability | Paired performance on a frozen disjoint numeric interval and separately on a larger-length interval; report per-stratum coverage and accuracy, error counts, drift and unknowns. One map cannot establish transfer across mathematical domains. |

Undefined denominators are reported as NA, never zero or perfect. Do not drop unknown trajectories without reporting them; report identified-label accuracy alongside worst-case bounds correct/all-predicted through (correct+unknown)/all-predicted. Features derived from the target label or future trajectory are forbidden as predictor inputs. Compression and simplicity are separate; an information-losing feature alone is not a lossless compressed integer.
