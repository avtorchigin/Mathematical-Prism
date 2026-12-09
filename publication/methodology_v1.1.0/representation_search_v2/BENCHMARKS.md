# Registered benchmarks

All integer examples are positive. Development range is 1..64 and evaluation range 65..256 for integer and dynamical tasks.

* B018-INT, development family: n is a power of two, truth `n & (n-1) == 0`. Binary digit count equals one exactly for this property.
* B018-DIV, development family: n divisible by three, truth `n % 3 == 0`. The base-ten digit sum is congruent to n modulo three.
* B018-SEQ, held-out family: integer lists of length five; truth is that all four successive differences agree. For each of four starts, two steps and perturbations zero or one added to the final entry, development has 16 sequences; evaluation shifts the start by 20. This gives balanced classes and disjoint examples. First differences followed by distinct count equals one exactly for this property.
* B018-DYN, held-out family: original Torchigin T on positive integers. Truth T(n)<n; this holds exactly for even n because even n halves and odd n increases by positive popcount. A trajectory followed by differences yields T(n)-n; parity is a separate one-step sufficient feature.

All are known-result recovery tasks, not new conjectures. Exact proof arguments are independent of their finite tests. Integer development and held-out examples reuse values between tasks, and the historical problems are exposed; transfer is not independent peer review.
