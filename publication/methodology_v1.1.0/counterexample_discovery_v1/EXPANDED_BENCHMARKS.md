# Exact benchmarks and bounded scope

Primary CB-001 is `(b,n)` with integers b≥2,n≥1 and truth `∃k≥0: n=b^k`. Ground truth is computed by exact repeated division. It uses canonical positional encoding, a lossless representation with O(log_b n) digit operations in a unit-cost model; per-call bit costs grow with operands.

Registered but not synthesized in this run: CB-002 perfect squares `∃j≥1:n=j²`; CB-003 Fibonacci membership with F0=0,F1=1,Fk+2=Fk+1+Fk; CB-004 polynomial sequence n=k²+k+1; CB-005 modular divisibility n≡0 mod m, m≥2; CB-006 integer linear recurrence a0=2,a1=3,a(k+2)=a(k+1)+2a(k). These definitions do not claim new computations. Prime factorization, residue families, Zeckendorf, finite differences and generating functions are not newly implemented or searched. The original Torchigin map is investigated only through small bounded diagnostics and known identities in TORCHIGIN_NOTES.md.
