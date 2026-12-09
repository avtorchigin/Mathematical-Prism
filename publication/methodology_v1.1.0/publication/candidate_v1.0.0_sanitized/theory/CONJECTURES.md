# Conjecture register

The following statements are the formal versions specified in TASK-002. The author proposes the family name **The A. V. Torchigin Conjectures** and the individual names below. These are author-assigned provisional names, not established community terminology or a claim of priority; see [PRIOR_ART](PRIOR_ART.md). They are open unless an implication is explicitly proved below. B1 and B2 are defined by actual attainment of the known cycles; unknown outcomes are allowed.

## MP-001 — A. V. Torchigin Two-Attractor Conjecture

For every n∈ℕ⁺ there exist i∈{1,2} and t≥0 with Tᵗ(n)∈Aᵢ. This is equivalent to B1∪B2=ℕ⁺. Finite recorded checks do not prove it.

## MP-002 — A. V. Torchigin Binary Density Conjecture

Let D1(N)=|B1∩[1,N]|/N. The limit limₖ→∞D1(2ᵏ) exists. EXP-004 records D1(2²⁷)≈0.18623; this is an observation at one finite scale, not a proven limit.

## MP-003 — A. V. Torchigin Scale Similarity Conjecture

For x∈[1,2], let Fₖ(x)=D1(⌊x·2ᵏ⌋). For every x in this interval, limₖ→∞Fₖ(x) exists. Pointwise convergence alone does not assert uniform convergence or existence of natural density.

## MP-004 — A. V. Torchigin Prefix Symmetry Conjecture

For all m≥0 and 0≤r<2ᵐ, 103·2ᵐ+r and 117·2ᵐ+r reach the same one of A1 and A2. THM-007 and the verified finite premises of EXP-008 establish the assertion through m=128, not for unbounded m.

## MP-005 — A. V. Torchigin Prefix Coverage Conjecture

On infinite binary sequences with first bit 1 and independent fair remaining bits, a prefix is universally classified if one fixed rule A1, A2 or SPECIAL is correct for every finite suffix of every length. A1 and A2 specify the respective known basin at every suffix; SPECIAL specifies B1 for suffix value zero and B2 otherwise. Let Cₖ be the measure of the union of cylinders of universally classified prefixes of length at most k. Conjecture limₖ→∞Cₖ=1. The union is finite at each k and Cₖ is nondecreasing. Finite test acceptance is not universal classification.

## Proven relationships

[THM-009](THEOREMS.md) proves MP-005 implies MP-003 implies MP-002, and that pointwise convergence in MP-003 is uniform. These implications do not establish the conjectures. [THM-012](THEOREMS.md) proves that universal SPECIAL rules for 104 and 118 together imply MP-004; neither premise is established. No converse or implication to MP-001 is asserted.
