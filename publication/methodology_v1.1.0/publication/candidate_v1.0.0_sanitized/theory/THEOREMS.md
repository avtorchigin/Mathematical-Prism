# Proven statements

Let T and the basins B1, B2 be as in [DEFINITIONS](DEFINITIONS.md). No statement below assumes that these basins cover the positive integers.

## THM-001–THM-004 — Basic facts

The identifiers THM-001–THM-004 were assigned editorially in v0.5.0 to previously unnumbered basic facts; they are not historical theorem numbers.

**THM-001.** A1=(1,2) and A2=(5,7,10) are distinct cycles. **Proof.** T(1)=2, T(2)=1, T(5)=7, T(7)=10 and T(10)=5; their elements are disjoint. □

**THM-002.** B1∩B2=∅. **Proof.** Once a deterministic trajectory reaches one cycle it stays there, so it cannot reach the other disjoint cycle. □

**THM-003.** For each i, n∈Bᵢ if and only if T(n)∈Bᵢ. **Proof.** Prepend one step in one direction; in the other, either the trajectory reaches the cycle later or n is already on it, in which case T(n) is also on it. □

**THM-004.** For each i, n∈Bᵢ if and only if 2n∈Bᵢ. **Proof.** Apply THM-003 to T(2n)=n. □

## THM-005 — Boundary reduction

Fix p≥1, M≥0 and one rule R among A1, A2 and SPECIAL. Set s(0)=0 and

G(p,m)={0} ∪ {r: max(0,2ᵐ−m−s(p))≤r<2ᵐ}.

If R correctly assigns an actual known basin to every p·2ᵐ+r with r∈G(p,m), for every 0≤m≤M, then R correctly assigns the basin for every 0≤r<2ᵐ and every 0≤m≤M. A1 and A2 assign the corresponding basin everywhere; SPECIAL assigns B1 at r=0 and B2 for r>0.

**Proof.** Induct on m. For m=0, r=0 is the only suffix and is in G. Assume the assertion for all smaller m. For the current m≥1, use strong descending induction on r from 2ᵐ−1 to 0; all r∈G are covered by the premise. If r is interior, then r>0 and r<2ᵐ−m−s(p), so 2ᵐ−m−s(p)>0.

If r is even, T(p·2ᵐ+r)=p·2ᵐ⁻¹+r/2. Here 0<r/2<2ᵐ⁻¹; the outer induction hypothesis gives the assigned basin. The even transition preserves the positive-suffix case of SPECIAL.

If r is odd, s(r)≤m and s(p)≥1, so t=r+s(p)+s(r) satisfies r<t<2ᵐ: indeed r<2ᵐ−m−s(p), hence t≤r+m+s(p)<2ᵐ. The binary blocks are disjoint, s(p·2ᵐ+r)=s(p)+s(r), and T(p·2ᵐ+r)=p·2ᵐ+t. The strong descending hypothesis applies to t. Both r and t are positive, so SPECIAL assigns the same basin before and after the step. The constant rules also agree across the step. Basin invariance transfers the assigned membership back to n. This completes both inductions. □

The induction uses actual boundary membership in a known basin, not just termination within a step limit or equal labels. The m=0 case is separate; all interior even suffixes are strictly positive. Carries need not be analyzed inside the induction because those suffixes are included in G.

## THM-006 — Finite classification from boundary checks

For any finite set P of distinct prefixes of the same bit length and a fixed M, suppose that, for each p∈P, one fixed rule satisfies the hypotheses of THM-005 for every m≤M. Then all |P|(2ᴹ⁺¹−1) integers p·2ᵐ+r, p∈P, 0≤m≤M, 0≤r<2ᵐ, are classified by their respective rules.

**Proof.** THM-005 applies to each prefix. For each fixed m there are 2ᵐ suffixes. Equal-length prefixes have disjoint binary cylinders at that m. Different m produce different total bit lengths, so their numbers are disjoint. The geometric sum is Σₘ₌₀ᴹ2ᵐ=2ᴹ⁺¹−1. □

For prefixes of different lengths, uniqueness needs a separate prefix-free or other disjointness argument. The experiment-specific conclusions and their computational premises are in [EXPERIMENTS](EXPERIMENTS.md); the theorem alone does not establish that a historical program actually ran correctly.

## THM-007 — Equal-weight prefix symmetry

Let p,q≥1 with s(p)=s(q), and M≥0. Suppose that for every 0≤m≤M and r∈G(p,m)=G(q,m), both p·2ᵐ+r and q·2ᵐ+r actually reach the same one of A1,A2. Then this is true for every m≤M and every 0≤r<2ᵐ.

**Proof.** At m=0, r=0 is covered by the premise. Induct on m and, within each m, strongly downward on r. Boundary suffixes satisfy the premise. An even interior r>0 maps both integers to their respective prefixes with suffix r/2 at length m−1; the outer hypothesis gives the same known basin, and basin invariance transfers it back. For odd interior r, the equal popcounts make both additions equal to s(p)+s(r). The resulting common suffix t=r+s(p)+s(r) satisfies r<t<2ᵐ by the bound in THM-005, so neither addition carries into its prefix. The descending hypothesis gives the same known basin for the images; basin invariance gives the result for the originals. □

In an application, a missing r=0 boundary check may be established separately by proving p and q reach the same known cycle and using T(2n)=n. This does not excuse omission of any other required boundary case.

## THM-008 — Prefix carry identity

Let p≥1, m≥0, 1≤d≤2ᵐ, r=2ᵐ−d and n=p·2ᵐ+r. Then

s(r)=m−s(d−1).

If n is odd, then

T(n)=(p+1)·2ᵐ + m+s(p)−d−s(d−1).

Write a=m+s(p)−d−s(d−1). The addition reaches or crosses the original boundary (p+1)·2ᵐ exactly when a≥0, equivalently d+s(d−1)≤m+s(p). It lands in the immediately following prefix block exactly when 0≤a<2ᵐ. It reaches prefix p+2 or beyond exactly when a≥2ᵐ; in that case the prefix increment is 1+⌊a/2ᵐ⌋.

**Proof.** Since 0≤d−1<2ᵐ, the m-bit representation of 2ᵐ−1−(d−1)=2ᵐ−d is the bitwise complement of that of d−1, including leading zeroes. Its weight is m−s(d−1); this includes m=0, d=1. The p and r blocks do not overlap, hence s(n)=s(p)+s(r). For odd n, substitution into T(n)=n+s(n) gives the formula. The boundary and block conditions follow by comparing the integer a to 0 and 2ᵐ, and Euclidean division gives the prefix increment. For m≥1, n is odd exactly when d is odd; for m=0, d=1 and n=p, so p must be odd. For example p=7, m=1, d=1 gives n=15 and T(n)=19, crossing from prefix 7 to prefix 9. □

For even n the odd-step formula and its carry conditions do not describe T; the actual step is n/2.

## THM-009 — Coverage and scale convergence

MP-005 implies MP-003, which implies MP-002. Moreover, MP-003 alone implies uniform convergence of Fₖ on [1,2]. Under MP-005 the limiting profile is F(x)=(q+∫₁ˣh(t)dt)/x, where h:[1,2]→{0,1} is measurable and q=∫₁²h(t)dt.

**Proof.** Write I(n)=1 if n∈B1 and 0 otherwise, including unknown outcomes. For x≤y, with N=⌊x2ᵏ⌋ and L=⌊y2ᵏ⌋, the count increment is at most L−N. Thus

|D1(L)−D1(N)|≤2(L−N)/N≤2(y−x)+2·2⁻ᵏ.

If Fₖ converges pointwise, its limit is 2-Lipschitz. A finite grid, the displayed asymptotic modulus and pointwise convergence at grid points imply uniform convergence. The individual Fₖ are step functions, so the family is not claimed to be equicontinuous in the ordinary sense. MP-003⇒MP-002 follows at x=1.

For MP-005, choose the minimal universally classified prefixes of length at most j. Their cylinders are disjoint, with union of measure Cⱼ. Identify the cylinder space with [1,2) using binary expansions, up to dyadic endpoints. Define hⱼ=1 on universal A1 cylinders and 0 elsewhere. A descendant of A1 or A2 has the same rule; a descendant of SPECIAL is SPECIAL when the appended suffix is all zero and A2 otherwise. Therefore hⱼ is consistent on previously covered cylinders and converges almost everywhere to a measurable h∈{0,1}. Further, ∫|h−hⱼ|≤1−Cⱼ.

On the grid n/2ᵏ∈[1,2), the B1 indicator agrees with hⱼ on covered cylinders except at the single all-zero suffix of each SPECIAL cylinder. For fixed j the proportion of exceptional grid points, including endpoint rounding, is O(2ʲ/2ᵏ). Hence, first letting k→∞ and then j→∞, the normalized partial counts in [2ᵏ,⌊x2ᵏ⌋) converge uniformly in x to ∫₁ˣh(t)dt. The full dyadic block fraction tends to q=∫₁²h(t)dt. If Aₖ counts B1 below 2ᵏ, then Aₖ₊₁/2ᵏ⁺¹ is the average of Aₖ/2ᵏ and the block fraction, so Aₖ/2ᵏ→q. Endpoint inclusion changes counts by at most one. Dividing the sum of the initial and partial-block counts by ⌊x2ᵏ⌋ gives the displayed F(x), uniformly on [1,2]. No total-basin assumption is used. □

## THM-010 — Universal reduction and inheritance

A prefix p satisfies one fixed rule universally if and only if it satisfies that rule on G(p,m) for every m≥0. Universal A1 and A2 pass unchanged to every descendant. For universal SPECIAL, the zero child 2p is SPECIAL and the one child 2p+1 is A2. More generally, an all-zero appended word preserves SPECIAL; an appended word containing a one gives A2.

**Proof.** Necessity is immediate. For sufficiency, any given m is covered by THM-005 with M=m. For inheritance, express a descendant as p·2ʲ+u and its arbitrary suffix as p·2ʲ⁺ᵐ+(u·2ᵐ+r). If u=0 this combined suffix is zero exactly when r=0; if u>0 it is always positive. The constant rules and SPECIAL therefore give precisely the stated descendants. □

## THM-011 — Carry bounds, shorter representation and recurrence

For an actual odd carry in THM-008, put w=s(p), B=2ᵐ and a=m+w−d−s(d−1). Then 0≤a≤m+w−1. If m+w−1<B, multiple-prefix carry is impossible. In the single-block case, for any ℓ with 0≤ℓ≤m, let u=⌊a/2ᵐ⁻ˡ⌋, v=a mod 2ᵐ⁻ˡ; then T(n)=((p+1)2ˡ+u)2ᵐ⁻ˡ+v. If additionally a<2ᵐ⁻ˡ, this is ((p+1)2ˡ)2ᵐ⁻ˡ+a, with a shorter suffix.

For either known basin Bᵢ, membership of n is equivalent to membership of this image. When a≥B, write a=tB+v, 0≤v<B; the exact image is (p+1+t)B+v, and the same membership equivalence holds. For even n the recurrence is instead n∈Bᵢ iff n/2∈Bᵢ.

**Proof.** An actual carry means a≥0; d≥1 and s(d−1)≥0 imply the upper bound. The sufficient condition makes a<B. The representations follow from Euclidean division and the exact THM-008 formula; basin equivalence is the basic step invariance. The bound is attained for d=1 when parity permits. □

These are exact recurrences, not by themselves a well-founded universal proof: re-encoding may increase prefix size and need not decrease a global rank.

## THM-012 — A conditional proof of MP-004

If 104 and 118 are both universal SPECIAL prefixes, then MP-004 holds.

**Proof.** Both 103 and 117 have weight 5. Their trajectories reach A2, respectively through 103→108→54→27→31→36→18→9→11→14→7 and 117→122→61→66→33→35→38→19→22→11→14→7. Thus their zero-suffix pairs reach A2 for every m by repeated halving.

For m=0,1,2, all remaining pairs reach A2: at m=1, r=1, 207→213→218→109→114→57→61 and 235→241→246→123→129→131→134→67→70→35→38→19; at m=2, r=1, 413→419→424→212→106→53→57 and 469→475→482→241; r=2 reduces to the m=1, r=1 pair; r=3, 415→422→211→216→108 and 471→478→239→246. The endpoints 61, 19, 57, 241, 108 and 246 reach A2 by the displayed paths and their continuations 61→66→33→35→38→19→22→11→14→7 and 241→246→123→129→131→134→67→70→35. These are finite direct checks.

For each m≥3, assume the statement for smaller m and use strong descending induction over r. Zero is handled above. A positive even r reduces to m−1. For odd r, equal weights give the same added amount in both trajectories. If there is no carry, the new common suffix is larger and descending induction applies. If there is a carry, THM-011 gives 0≤a≤m+4<2ᵐ for m≥3. The images are 104·2ᵐ+a and 118·2ᵐ+a. Their assumed SPECIAL rules assign both to A1 if a=0, otherwise both to A2. Thus basin invariance proves the pair. The inequality excludes multiple-prefix carries at m≥3; m≤2 was checked separately. □

## THM-013 — Well-founded certificate principle

Let S be a set of positive integers, with a proposed basin label i(n)∈{1,2}, and let ρ:S→W map to a well-ordered set. Suppose each n∈S has a finite, nonempty sequence of exact T steps ending either in Aᵢ₍ₙ₎ or in y∈S with i(y)=i(n) and ρ(y)<ρ(n). Then every n∈S reaches its proposed known cycle.

**Proof.** If the conclusion failed, choose a failing n of minimal rank. Its exact steps cannot end in the assigned cycle. They end at y of smaller rank with the same label, which must reach the cycle by minimality, a contradiction. □

This principle allows finitely described symbolic transition systems only when their coverage, exact transitions, preserved labels and well-founded rank are proved for every parameter value. A finite list of checked trajectories or an unranked cycle of symbolic rules is not such a certificate. No finite universal certificate for the TASK-003 candidates has been established.

## THM-014 — Conditional propagation of A2 across adjacent prefixes

Let p≥1, and let m₀≥1 satisfy m+s(p)−1<2ᵐ for all m≥m₀. If p+1 is universally A2 and every p·2ᵐ+r with 0≤m<m₀ and 0≤r<2ᵐ reaches A2, then p is universally A2.

**Proof.** Strong induction on m and descending induction on r applies. The assumed finite base covers m<m₀. For m≥m₀, r=0 reaches A2 because p does, by the m=0 base and repeated halving. A positive even r reduces to a suffix at m−1. For odd r, a noncarry step increases the suffix and the descending induction applies. A carry has 0≤a<2ᵐ by THM-011 and the assumed bound; the image (p+1)2ᵐ+a reaches A2 by the universal premise. Basin invariance transfers the result back. □

For p=65,66,68, s(p)=2 and m₀=2 is valid. The required base cases all reach A2: 65→67→70→35→38→19→22→11→14→7; 66→33→35; 68→34→17→19; and 131→134→67, 133→136→68, 137→140→70. The other m=1 numbers are even doubles of p. Consequently universal A2 for 66 implies it for 65; universal A2 for 67 implies it for 66; and universal A2 for 69 implies it for 68. These are conditional statements, not proofs of the premises.
