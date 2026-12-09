# Proof of the recovered power criterion

**Statement.** For integers b≥2 and n≥1, n=b^k for some integer k≥0 iff the sum of the canonical base-b digits of n is 1.

**Proof.** By the positional representation theorem, n has a unique expansion n=Σ_{i=0}^m d_i b^i, where each digit is an integer satisfying 0≤d_i<b and the leading digit is nonzero. If n=b^k, uniqueness identifies its canonical expansion as one 1 at position k and zeros elsewhere, so the digit sum is 1. Conversely, if Σd_i=1, nonnegativity and integrality of all digits imply that exactly one digit is 1 and every other digit is 0. Hence the expansion equals b^k for that digit's index. ∎

This known result applies to all integer bases b≥2, not merely those tested. The grammar produced `sum=None,1` as the generic digit-sum equality `sum(digits)=1`; the informal theorem covers exactly that predicate. The proof assumes canonical expansion and ordinary integer arithmetic. It is not a machine-checked formal proof and no statement about shortest proof length is made.
