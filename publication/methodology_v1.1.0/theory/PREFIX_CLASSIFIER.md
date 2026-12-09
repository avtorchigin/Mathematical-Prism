# Prefix classifier

For p≥1 and m≥0, define G(p,m)={0}∪{r: max(0,2ᵐ−m−s(p))≤r<2ᵐ}. A1 and A2 predict their named known basin for every suffix; SPECIAL predicts B1 at r=0 and B2 for r>0. MIXED means that all three candidates were rejected by examples found, not that no other rule exists.

[THM-005](THEOREMS.md) proves that, for a fixed rule and prefix, actual correctness on G for every m≤M implies correctness on every suffix for every m≤M. The descending inner induction is valid because an odd interior step increases the suffix without carrying, and an even positive suffix maps to a positive suffix at length m−1. This is an analytical finite reduction, not a proof of the computational premises or of unbounded suffix lengths.

[THM-010](THEOREMS.md) extends this to all m as an equivalence with infinitely many boundary obligations and proves inheritance of universal rules. No finite universal certificate has been established for the initial candidates. See [BOUNDARY_TRANSITIONS](BOUNDARY_TRANSITIONS.md).

EXP-010 and the accepted EXP-011 and EXP-012 nodes test the required G sets; the precise finite conclusions and qualifications are in [EXPERIMENTS](EXPERIMENTS.md). EXP-012 splits only MIXED nodes; accepted nodes are not retested at greater prefix depths. Its 61.4898681640625% at depth 16 is the weight 1−12619/2¹⁵ of cylinders accepted under finite checks. It is not universal coverage C₁₆, natural density, or a classification of MIXED cylinders.

For every accepted node with bit length ℓ∈[7,16], its rule applies to suffix lengths 0…32, conditional on the recorded computational result. For all total lengths L∈[16,39], every accepted node has 0≤L−ℓ≤32. Thus all accepted rules apply throughout that common range, but the 12,619 MIXED level-16 nodes remain unresolved. Beyond 39 bits the seven-bit accepted nodes alone are not all covered by their m≤32 tests.

EXP-008 checks a different boundary range and includes r=2ᵐ, outside the standard m-bit suffix domain. Its missing zero-suffix premises are proved separately using doubling; see [EXPERIMENTS](EXPERIMENTS.md).
