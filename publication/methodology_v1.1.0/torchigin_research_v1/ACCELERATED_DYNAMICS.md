# Accelerated odd-state dynamics

Let O be the positive odd integers. For n∈O set q(n)=n+s(n), v(n)=v2(q(n))≥0 and U(n)=q(n)/2^v(n), where s(n) is binary popcount. Unlike the usual accelerated Collatz map, v can be zero: when s(n) is even, T(n) is already odd and U(n)=T(n). The construction is an induced first-return map to odd states, with variable return time 1+v(n). It is not a step-by-step conjugacy.

For any positive starting integer x, strip its initial even steps to o(x)=x/2^v2(x). U iterates are precisely the odd states in the T trajectory from o(x), and each U edge expands to one odd T step followed by its exact number of even halvings. Every T cycle has an odd state. Projection to its odd states yields a U cycle, and expanding a U cycle gives a T cycle; these constructions are inverse up to cyclic rotation. Thus A1=(1,2) corresponds to U cycle (1), and A2=(5,7,10) to U cycle (5,7).

For i=1,2, x reaches Ai under T iff o(x) reaches its odd subcycle under U. Consequently MP-001 is equivalent to every positive odd U orbit eventually reaching {1,5,7}. This equivalence asserts no convergence. Actual first-hitting times depend on the target convention; with U odd states n_j and v_j=v2(n_j+s(n_j)), the T-time of the kth odd state from x is v2(x)+Σ_{j<k}(1+v_j). An even member such as 2 or 10 can be entered earlier than the next odd state; the formula concerns arrival at specified odd states, not first entry into the full T cycle.

Proofs and additional exact identities are in [PROOFS.md](PROOFS.md). Acceleration removes recorded intermediate states unless their return times are retained; it does not collapse unresolved basin questions.
