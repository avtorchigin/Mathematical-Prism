# Representations of the same map

Existing REP-001 through REP-010 retain their historical meanings in [the catalog](../methodology/REPRESENTATION_CATALOG.md); the following `T16-REP-*` identifiers are local to this study and do not replace them.

| ID | Representation | Information and cost |
|---|---|---|
| T16-REP-01 | Original positive integer n, map T | Exact integer state; one unit T operation ignores bit-complexity of popcount and arithmetic. |
| T16-REP-02 | Odd part odd(n)=n/2^v2(n), map U on odd states | Projection loses the initial power of two unless v2(n) is retained. Each U step is a variable-length T path; storing its valuation or reconstructing q restores intermediate halving states. Not stepwise conjugacy. |
| T16-REP-03 | Canonical binary string, historical REP-001 | Lossless for positive n, O(bit length) conversion in a simple bit model. |
| T16-REP-04 | Binary run lengths starting with a 1-run | Lossless for a nonempty canonical binary string; O(bit length), and run count alone is lossy. |
| T16-REP-05 | n mod 2^k | Lossy fixed-width projection; low bits generally do not determine global popcount or T. |
| T16-REP-06 | Prefix p and suffix (m,r), historical REP-010 | Lossless only with all three parameters. Boundary re-encoding may increase prefix and does not itself give a decreasing rank. |
| T16-REP-07 | Directed functional graph with each original state labeled | Encodes deterministic trajectories but the full graph is infinite; an unlabeled finite subgraph is insufficient to reconstruct all states. |
| T16-REP-08 | Features (bit length, popcount, runs, residue, v2(n+s(n))) | Generally lossy. The valuation is a transition feature, not a certificate of convergence; computing it uses the original n and s(n). |

Historical exact carry formula THM-008 and bounds THM-011 retain their domains and meanings. Accelerated U is induced by original dynamics, not a replacement numeral-dependent map.
