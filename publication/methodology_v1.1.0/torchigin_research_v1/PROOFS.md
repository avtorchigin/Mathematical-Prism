# Exact statements and proofs

These are mathematical proofs, not formally machine-checked results. Local identifiers T16-I01–I04 do not renumber historical THM-001–THM-014. No scientific priority is asserted.

## T16-I01: induced dynamics, cycles and basins

For odd n, T(n)=q=n+s(n)>0. Write q=2^v u with u odd; applying exactly v even T steps gives u, including v=0 when q is already odd. Therefore U(n)=u=T^{1+v}(n), and no earlier state after the first step is odd when v>0. Repeating establishes the odd subsequence and return-time formula in ACCELERATED_DYNAMICS.md.

Every T cycle contains an odd state: an all-even cycle would strictly decrease at each step. Traversing the odd vertices of a T cycle under first return gives a U cycle. Conversely, expand each U edge into its original T path. If an intermediate state were shared by distinct edges, deterministic forward iteration would merge them and force repetition of an odd vertex before the stated U cycle completes; a repeated state inside one edge would similarly force a strictly decreasing all-even cycle. Thus expansion gives a T cycle, inverse up to rotation. Stripping initial even steps proves equivalence of known-basin membership. The two stated odd subcycles and the MP-001 equivalence follow. ∎

## T16-I02: exact one-step magnitude sign

For odd n>1, U(n)<n iff s(n) is odd, and U(n)>n iff s(n) is even; U(1)=1.

**Proof.** If s(n) is even, q=n+s(n) is odd and s(n)≥2, so v2(q)=0 and U(n)=q>n. If s(n) is odd, q is even. For n>1, s(n)<n: in the binary expansion at least one set bit has weight 2^j>1, so the sum of positional weights exceeds their count. Hence q<2n, and U(n)≤q/2<n. For n=1, q=2 and U(1)=1. ∎

## T16-I03: a two-U-step descent family

For each integer k≥3 and n=2^k+1, U(n)=2^k+3>n and U²(n)=2^(k-1)+3<n.

**Proof.** The binary expansion of n has two 1s, so T(n)=n+2=2^k+3, which is odd and equals U(n). For k≥3, 2^k+3 has exactly three 1s. Its T image is 2^k+6=2(2^(k-1)+3), whose factor in parentheses is odd. Hence the next U state is 2^(k-1)+3. It is less than 2^k+1 because 2^(k-1)>2. ∎

This establishes an infinite family with a temporary increase and later strict decrease; it does not prove a global bound on descent time. The k=2 exception is the known cycle 5→7→5 under U; k=1 gives 3→5→7.

## T16-I04: exact equality boundary for MP-004

Let m≥1 and odd 0≤r<2^m satisfy r+5+s(r)=2^m. Since s(103)=s(117)=5 and r occupies disjoint low bits, the first odd T steps of 103·2^m+r and 117·2^m+r are respectively 104·2^m and 118·2^m. Their U images are odd(104)=13 and odd(118)=59. Since s(13)=3 and s(59)=5, U(13)=odd(16)=1 and U(59)=odd(64)=1. Both original states therefore reach A1. ∎

This is a narrow exact subcase of the known boundary framework, not proof of the remaining carry cases or novelty. For example, m=4,r=9 satisfies the equality. On noncarry odd suffixes t=r+5+s(r) with 0<t<2^m, j=v2(t)<m is the common valuation and the two U images retain the same suffix t/2^j at length m−j. At equality the two valuations can differ; synchronized accelerated states need not preserve equal-length prefixes.
