# Three rigorous known-result proofs

These are ordinary mathematical arguments, not machine-checked formal derivations. The shared auxiliary theorem is uniqueness of canonical positional expansion for each base b≥2. The comparisons below count three declared reasoning blocks per proof after that shared theorem, with unit weight per block. This coarse informal proxy omits the proof of the shared theorem, symbol lengths and formal inference details; it is not proof-complexity minimality or a formal system proof length.

## Binary one-bit criterion, EXB-001

For n≥1, n is a power of 2 iff its canonical binary expansion has exactly one digit 1.

1. Write n=Σ_{i=0}^m d_i 2^i with d_i∈{0,1}, d_m=1.
2. If exactly one digit is 1, say d_j=1, the sum equals 2^j.
3. If n=2^j, the expansion with a single 1 at j is canonical, and uniqueness rules out all others. ∎

## Ternary one-one/no-two criterion, EXB-002

For n≥1, n is a power of 3 iff its canonical ternary expansion contains exactly one digit 1 and no digit 2.

1. Write n=Σ_{i=0}^m d_i3^i with d_i∈{0,1,2}, d_m≠0.
2. If there is exactly one 1 and no 2, the sum has one nonzero term and equals 3^j.
3. If n=3^j, its single-1 expansion is canonical, and uniqueness gives the required digit counts. ∎

## Decimal digit sum criterion, EXB-003

For n≥1, 3 divides n iff 3 divides the sum of its canonical decimal digits.

1. Write n=Σd_i10^i with integer digits 0≤d_i≤9.
2. Since 10≡1 (mod 3), each 10^i≡1 (mod 3), hence n≡Σd_i (mod 3).
3. Two integers congruent modulo 3 are simultaneously divisible by 3. ∎

The decimal digit-sum proof is not a generally valid binary digit-sum criterion: 3 has binary digits 11, whose sum is 2. Equality of an empirical AST with a theorem requires checking the AST and representation exactly; other finite-fitting candidates are not automatically proved.

## Ternary least digit criterion, EXB-003

For n≥1, 3 divides n iff the least significant ternary digit is zero.

1. Write n=d_0+Σ_{i≥1}d_i3^i with d_0∈{0,1,2}.
2. The sum over i≥1 is divisible by 3, so n≡d_0 (mod 3).
3. Among 0,1,2 only 0 is divisible by 3; equivalently, because d_0≥0, the generated predicate d_0≤0 holds exactly when 3 divides n. ∎
