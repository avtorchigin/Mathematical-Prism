# Binary boundary transitions

This framework concerns actual positive-integer trajectories and does not assume MP-001. Proofs of the stated results are in [THEOREMS](THEOREMS.md).

## Exact carry and bounds

For p≥1, m≥0, 1≤d≤2ᵐ and r=2ᵐ−d, if n=p·2ᵐ+r is odd, THM-008 gives T(n)=(p+1)·2ᵐ+a, where a=m+s(p)−d−s(d−1). The addition carries exactly when a≥0. In that case THM-011 gives 0≤a≤m+s(p)−1. For fixed p, 2ᵐ>m+s(p)−1 eventually, so only a single-prefix carry is possible for all sufficiently large m. The explicit inequality is sufficient, not necessary.

Let t=⌈log₂(m+s(p))⌉ when m+s(p)≥1. If t≤m and the displayed inequality holds, then 0≤a<2ᵗ and the image has the exact representation ((p+1)·2ᵐ⁻ᵗ)·2ᵗ+a. The suffix length is now t, logarithmic in m for fixed p, but the new prefix depends on m and can grow. This representation does not by itself yield a well-founded induction.

For every known basin Bᵢ, membership of the preimage is equivalent to membership of its exact image. If a≥2ᵐ, Euclidean division must be used: a=t·2ᵐ+v, and the new prefix is p+1+t, not necessarily p+1. For m≥1 oddness is equivalent to d odd; for m=0 it requires odd p. For even n, halving gives the relevant exact recurrence.

## Universal reduction and certificates

THM-010 upgrades boundary reduction to an equivalence: a fixed prefix rule holds for every finite suffix if and only if its boundary obligations hold for every m. The equivalence still has infinitely many obligations. THM-013 gives a sufficient well-founded certificate principle, but it does not show that a finite certificate exists for any candidate. A symbolic certificate must prove its parameter coverage, exact transitions, preservation of labels and strict descent of a well-founded rank; circular rule dependencies are insufficient.

The six initial candidates remain unproved universally: A2 for 65, 66, 68 and SPECIAL for 98, 104, 118. EXP-010/011 provide finite support subject to the computational limitations in [EXPERIMENTS](EXPERIMENTS.md). The principal obstruction is to close all odd carry boundary cases at unbounded m under a finite, label-preserving, well-founded system. A shorter suffix alone does not solve this because its prefix grows with m.

A tempting guess that prefix 1 is universally SPECIAL is false: 43=1·2⁵+11 has a positive suffix but 43→47→52→26→13→16→8→4→2, reaching A1. This counterexample does not disprove any of the six initial candidates.

THM-014 gives conditional progress for three A2 candidates: universal A2 for 66 implies it for 65, universal A2 for 67 implies it for 66, and universal A2 for 69 implies it for 68. These hypotheses remain unproved. A naive strategy of assuming all successive prefixes are A2 cannot work indefinitely: prefix 70 is not universal A2, since 567=70·2³+7 follows 567→573→579→583→588→294→147→151→156→78→39→43→47→52→26→13→16→8→4→2 and reaches A1. This refutes the proposed supporting rule for 70, not the candidates 65, 66 or 68.

## Symmetry and inheritance

If 104 and 118 are both universal SPECIAL, THM-012 proves MP-004. For m≥3, a carry from 103 and 117 is necessarily single-block; the common value a is zero for both or positive for both. The cases m≤2, including any multiple-prefix carry, are checked explicitly in the proof. Without both universal premises, this is a conditional theorem, not a proof of MP-004.

THM-010 proves inheritance of universal rules. A finite set of proved universal prefixes supplies a rigorous lower bound on Cₖ equal to the measure of their cylinder union; use a prefix-free minimal set to avoid double counting. No finite-test acceptance alone contributes a proved universal cylinder. MP-005 requires these union measures to tend to 1, not merely a positive lower bound.

## Explicit trajectory verifier

The independent [verifier](../verification/verify_boundary_certificates.py) accepts JSON with schema `mp-boundary-trajectories-v1` and an array of objects containing integer `prefix`, `suffix_bits`, `suffix`, `attractor` (A1 or A2), and a complete `trajectory`. It validates the suffix domain and boundary membership, the exact starting number, every T step, and an endpoint in the named known cycle. It uses binary-string popcount and does not assume MP-001. Output is created exclusively, with input and code SHA-256, UTC time, run ID, parameters, platform, Python version, duration, outcomes, and limitations.

A verified file certifies only the trajectories it supplies. It does not assert completeness of G(p,m), any unlisted case, or universal classification. A step limit or absent endpoint cannot certify divergence or membership. The [small fixture](../verification/certificates/task003-smoke.json) and its [recorded result](../verification/results/task003-smoke-20261208.json) cover only the zero-suffix cases 103 and 117 at m=0. See TASK-003-REPORT for diagnostic checks.
