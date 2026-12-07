# The A. V. Torchigin Conjectures: Binary Population Count Dynamics, Attractors, and Prefix Symmetries

**Alexander Vladimirovich Torchigin** (published as A. V. Torchigin)  
Independent Researcher · Mathematical Prism  
ORCID: [0009-0001-8021-1929](https://orcid.org/0009-0001-8021-1929)

**Mathematical Prism v1.0.0 — research preprint presenting five open conjectures.**

## Abstract

We study iteration on the positive integers of the map sending even n to n/2 and odd n to n+s₂(n), where s₂ counts binary ones. Two cycles are known: (1,2) and (5,7,10). We formulate five open conjectures concerning basin coverage, dyadic basin density, scale profiles, a specific prefix symmetry, and coverage by universally classified prefixes. Proven finite and universal boundary reductions, carry identities, inheritance rules, and conditional implications between conjectures organize the evidence. Historical computations include a recorded range through 10⁹ and selected boundary checks; the largest finite prefix classification follows analytically from boundary checks, not from individual testing of every classified integer. We describe reproducibility limitations, preliminary prior art, and human-directed AI assistance. Neither universal convergence nor scientific priority is asserted.

**Keywords:** discrete dynamics; population count; binary digit sum; Collatz-type maps; attraction basins; open conjectures; prefix classification.

## 1. Introduction

Let s₂(n) denote the number of ones in the base-two representation of n. Iterating a parity-dependent integer map with an increment determined by s₂ yields a deterministic system with two immediately verifiable cycles and a complicated assignment of starting integers to their basins. Our purpose is to formulate open problems and document rigorous finite deductions, not to claim that all trajectories reach the two cycles.

The author proposes the names “A. V. Torchigin Map” and “The A. V. Torchigin Conjectures.” These are provisional author-assigned names, not established terminology or a claim of priority. The complete literature search remains open.

## 2. Related work

Lagarias surveys the classical 3x+1 problem and its generalizations [1]. Choi considers a different family of generalized Collatz functions and their base-b representations [2]. Spiegelhofer and Wallner study binary digit sums under fixed additive shifts [3], relevant to binary carries but not to this parity-dependent iteration. OEIS A352895 records a binary-weight statistic for classical Collatz trajectories [4]. A public discussion by VectObt considers n+popcount(n) [5], the present odd branch as a stand-alone operation. None of these inspected sources is asserted to define the complete present map.

The prior-art review is preliminary: direct searches in several catalogs and OEIS sequence-by-terms search were unavailable. Failure to find an exact analogue establishes neither originality nor priority; see [prior-art record](../../theory/PRIOR_ART.md).

## 3. Map, cycles, and basins

For n∈ℕ⁺ define

\[
T(n)=\begin{cases}n/2,&n\text{ even},\\ n+s_2(n),&n\text{ odd}.\end{cases}
\]

The two known cycles follow directly: 1→2→1 and 5→7→10→5. Let Bᵢ be the set of positive integers that actually reach Aᵢ. These basins are disjoint, and n∈Bᵢ iff T(n)∈Bᵢ iff 2n∈Bᵢ. We do not assume B1∪B2=ℕ⁺. An unclassified trajectory, a step-limit termination, and a divergent trajectory are distinct notions.

For N≥1 let D1(N)=|B1∩[1,N]|/N. For p≥1, m≥0 and 0≤r<2ᵐ, write n=p·2ᵐ+r. Rule A1 or A2 assigns every suffix to the corresponding basin; SPECIAL assigns r=0 to B1 and r>0 to B2.

## 4. Five conjectures

All five statements below are **open**.

- **MP-001 — A. V. Torchigin Two-Attractor Conjecture.** Every positive integer eventually reaches A1 or A2.
- **MP-002 — A. V. Torchigin Binary Density Conjecture.** The limit limₖ→∞D1(2ᵏ) exists. The recorded value approximately 0.18623 at one scale is not a proven limit.
- **MP-003 — A. V. Torchigin Scale Similarity Conjecture.** For x∈[1,2], Fₖ(x)=D1(⌊x·2ᵏ⌋) converges pointwise for every x as k→∞.
- **MP-004 — A. V. Torchigin Prefix Symmetry Conjecture.** For every m≥0 and 0≤r<2ᵐ, 103·2ᵐ+r and 117·2ᵐ+r reach the same one of the known attractors.
- **MP-005 — A. V. Torchigin Prefix Coverage Conjecture.** On infinite binary sequences whose first bit is 1 and whose remaining bits are independent fair bits, a prefix is universally classified if one fixed rule A1, A2, or SPECIAL holds for every finite suffix of every length. Let Cₖ be the measure of the union of cylinders of universally classified prefixes of length at most k. Then limₖ→∞Cₖ=1.

These are the statements in the [conjecture register](../../theory/CONJECTURES.md); universal classification is not finite experimental acceptance.

## 5. Mathematical foundations

The complete statements, conditions and proofs are in the accompanying [THEOREMS.md](../../theory/THEOREMS.md). Identifiers THM-001–004 were assigned editorially in v0.5.0 to previously unnumbered basic results; they are not historical theorem numbers.

| ID | Proven content and status |
|---|---|
| THM-001 | Direct verification of the two cycles. |
| THM-002 | B1 and B2 are disjoint. |
| THM-003 | Membership in a known basin is invariant under one step. |
| THM-004 | Doubling preserves known-basin membership. |
| THM-005 | Correct boundary values for one fixed rule through M imply that rule for all suffixes through M. |
| THM-006 | Conditional finite classification and exact counting for distinct equal-length prefixes. |
| THM-007 | Conditional equal-weight prefix symmetry from boundary cases. |
| THM-008 | Binary complement and exact odd-step carry formula. |
| THM-009 | MP-005 ⇒ MP-003 ⇒ MP-002; MP-003 pointwise convergence implies uniform convergence. These are implications, not proofs of the conjectures. |
| THM-010 | Universal boundary equivalence and inheritance of universal rules. |
| THM-011 | Carry bounds, shorter-suffix representation, and exact basin recurrences. |
| THM-012 | Conditional: universal SPECIAL rules for both 104 and 118 imply MP-004. |
| THM-013 | A well-founded certificate principle, subject to its stated premises. |
| THM-014 | Conditional A2 propagation to a prefix from its successor, with a finite base and carry bound. |

The theorems do not assume MP-001. Their proofs and limitations are not replaced by this summary.

## 6. Computational experiments

The historical programs and JSON data are documented in the [experiment audit](../../theory/EXPERIMENTS.md). EXP-001 and EXP-002 discover cycles through trajectory repetition; EXP-003–006 seed the two known cycles and abort on a detected anomaly or step limit. The following counts are recorded outcomes, not independent replay of the full runs.

| Experiment | Starting integers | A1 count | A2 count | A1 share |
|---|---:|---:|---:|---:|
| EXP-001 | 1–100,000 | 23,828 | 76,172 | 23.828% |
| EXP-002 | 1–1,000,000 | 192,877 | 807,123 | 19.2877% |
| EXP-003 | 1–1,000,000,000 | 197,805,604 | 802,194,396 | 19.7805604% |
| EXP-004 | 1–2²⁷ | 24,995,514 | 109,222,214 | 18.62310916% |
| EXP-005/006 | 1–2²⁴ | 3,123,564 | 13,653,652 | 18.61789227% |

EXP-002 and EXP-003 at 10⁶ agree; EXP-005 and EXP-006 agree at 2²⁴. These are consistency checks, not independent replications. A direct independent implementation checked all starts through 100,000. EXP-004 records dyadic checkpoints; EXP-005 records normalized scale profiles. These finite observations do not establish MP-002 or MP-003.

## 7. Prefix classification, reduction, and carry

Let

\[
G(p,m)=\{0\}\cup\{r:\max(0,2^m-m-s_2(p))\le r<2^m\}.
\]

THM-005 uses increasing induction in m and descending induction in r: positive even suffixes reduce to length m−1; odd interior suffixes increase without a carry. Actual boundary attainment of the stated known cycle is required. THM-010 gives the all-m equivalence, but not a finite certificate for the infinite family.

EXP-010 records 922,578 directly checked boundary numbers for 27 seven-bit prefixes and 0≤m≤256, with zero disagreements. Conditional on the correctness and completion of that historical run, THM-006 classifies exactly 27(2²⁵⁷−1) ≈ 6.25×10⁷⁸ distinct integers. These integers were **not individually tested**. EXP-011 gives 25 accepted A2 and four SPECIAL rules through m=64 under its recorded-run premise. EXP-012 has 971 accepted prefix-free nodes and 12,619 MIXED nodes at level 16; the common total-length range for accepted rules is 16–39 bits. Its 61.4898681640625% is a finite-test cylinder weight, not a universal coverage or natural density.

For r=2ᵐ−d with 1≤d≤2ᵐ, s₂(r)=m−s₂(d−1). If n=p·2ᵐ+r is odd, set a=m+s₂(p)−d−s₂(d−1); then T(n)=(p+1)2ᵐ+a. A carry occurs iff a≥0; multiple-prefix carries occur iff a≥2ᵐ. These formulas require the parity restrictions in THM-008. The [boundary framework](../../theory/BOUNDARY_TRANSITIONS.md) gives exact recurrences and their limitations.

EXP-008's 9,019 recorded pairs were independently recomputed; 103 and 117 both reach A2, which supplies the zero-suffix boundary premise missing for most m. THM-007 establishes the resulting 2¹²⁹−1 distinct pairs for m≤128. This is finite. Under the unproved universal SPECIAL hypotheses for 104 and 118, THM-012 proves MP-004; it handles small lengths separately and excludes multiple carries in the remaining range.

## 8. Relationships and open problems

THM-009 proves MP-005 ⇒ MP-003 ⇒ MP-002. Under MP-005 its limiting profile is F(x)=(q+∫₁ˣh(t)dt)/x with q=∫₁²h(t)dt, where h:[1,2]→{0,1} is the measurable almost-everywhere limit constructed in THM-009. The implications do not establish their premises. Even MP-003's pointwise convergence implies uniform convergence by the proved asymptotic modulus; natural density is not thereby asserted.

Universal rules for A2 candidates 65, 66, 68 and SPECIAL candidates 98, 104, 118 remain open. No finite well-founded symbolic certificate was found. Prefix 1 is not universally SPECIAL: 43→47→52→26→13→16→8→4→2. Prefix 70 is not universally A2: 567→573→579→583→588→294→147→151→156→78→39→43→…→2. These failed routes do not refute the six candidate rules. Independent proofs, counterexamples, verified finite certificates and improved prior-art searches are invited.

## 9. Figures and tables

The accompanying reproducibly generated SVG figures are [known cycles and trajectory](figures/cycles_trajectories.svg), [dyadic basin proportions](figures/binary_density.svg), [scale profiles](figures/scale_similarity.svg), [sampled prefix-pair agreement](figures/prefix_symmetry.svg), [finite tree coverage](figures/finite_coverage.svg), [logical implications](figures/conjecture_implications.svg), and [boundary reduction](figures/boundary_reduction.svg). The basin table above and this section provide captions and context. Values in the plots are from EXP-004, EXP-005, EXP-007 and EXP-012 JSON, with no extrapolation. Connecting lines are visual guides between recorded points, not claims about unmeasured values.

## 10. Reproducibility

The historical code and results are separate project artifacts. Many historical JSON files lack run ID, Python version, platform and code hash; rerunning the historical scripts in place risks overwriting results. The independent [boundary trajectory verifier](../../verification/verify_boundary_certificates.py) checks explicit starts, steps and known-cycle endpoints without assuming MP-001; it does not prove complete coverage of unlisted cases. Its fixture and recorded diagnostic are in the verification directory. Figure generation uses [generate_figures.py](generate_figures.py) and the existing JSON. Build instructions appear in [BUILD.md](BUILD.md).

## 11. Research limitations

No conjecture is proved. Prior-art searches and independent human review are incomplete. Historical billion-number and large prefix computations have not been independently replayed in full, and historical provenance is incomplete. Conditional deductions must be read with their computational premises. No proof of a universal rule for the six candidates is currently claimed.

## 12. AI-assisted research disclosure

This is human-directed, AI-assisted research. The author confirms that OpenAI ChatGPT contributed to initial mathematical exploration, formulation of the map and conjectures, identification of numerical patterns, computational experiment design, development of mathematical arguments, and research planning. Codex subsequently contributed to software implementation, mathematical auditing, proof development, computational verification, reproducibility infrastructure, scientific documentation, and manuscript preparation. The author retains responsibility for published scientific claims; neither AI system is an author. The author's confirmation is the source for the account of the earlier ChatGPT work; detailed authorship and provenance of individual historical runs are not independently established. Independent external mathematical review remains outstanding. See [AI_DISCLOSURE.md](../../AI_DISCLOSURE.md).

## 13. Licensing and recommended citation

Copyright 2026 Alexander Vladimirovich Torchigin. Original software for which the author holds the necessary rights is licensed under MIT; original scientific materials for which he holds the necessary rights are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Third-party materials retain their applicable terms; see the [licensing policy](../../LICENSING.md).

Torchigin, A. V. (2026). *The A. V. Torchigin Conjectures: Binary Population Count Dynamics, Attractors, and Prefix Symmetries*. Mathematical Prism, version 1.0.0, unpublished research preprint. No DOI has been assigned.

## 14. References

1. J. C. Lagarias, *The 3x+1 Problem: An Overview*, arXiv:2111.02635, 2021. https://doi.org/10.48550/arXiv.2111.02635.
2. J. Y. Choi, “A Generalization of Collatz Functions and Jacobsthal Numbers,” *Journal of Integer Sequences* 21 (2018), Article 18.5.4. https://cs.uwaterloo.ca/journals/JIS/VOL21/Choi/choi10.pdf.
3. L. Spiegelhofer and M. Wallner, *The binary digits of n+t*, arXiv:2005.07167v3, 2022. https://doi.org/10.48550/arXiv.2005.07167.
4. A. Karttunen, OEIS A352895, 2022. https://oeis.org/A352895/internal.
5. VectObt, “The value of N+popcount(N) in binary,” Mathematics Stack Exchange, 2025. https://math.stackexchange.com/questions/5025729/the-value-of-n-textpopcountn-in-binary.
