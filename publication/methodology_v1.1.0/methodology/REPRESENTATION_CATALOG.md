# Representation catalog

Status: proposed catalog v1.1.0. IDs are project-local, stable, append-only identifiers, not claims of external standards. Never reuse an ID or silently change its meaning. Register owner, object/domain, exact encoding, assumptions, inverse or information loss, parameters, implementation version/hash, and citations; add a new version or ID for a semantic change. The entries below specify positive integers unless otherwise stated. Performance claims require the separate [protocol](EXP-PRISM-001.md).

| ID | Family and precise example | Information status |
| --- | --- | --- |
| REP-001 | Canonical base-2 digits, no leading zeros | Lossless, decoder Σdᵢ2ⁱ. |
| REP-002 | Canonical base-10 digits, no leading zeros | Lossless, decoder Σdᵢ10ⁱ. |
| REP-003 | Canonical base-b digits, integer b≥2, no leading zeros | Lossless, b is part of the representation specification. |
| REP-004 | Prime factorization as sorted prime/exponent pairs, with empty list for 1 | Lossless by the fundamental theorem of arithmetic; encoding cost can be high. |
| REP-005 | n mod m, fixed m≥2 | Projection: non-injective on positive integers. |
| REP-006 | Binary Hamming weight popcount₂(n) | Derived feature: non-injective, e.g. 1 and 2. |
| REP-007 | Bit length ⌊log₂ n⌋+1 | Derived feature: non-injective, e.g. 2 and 3. |
| REP-008 | Finite T-trajectory prefix (n,T(n),…,Tᵏ(n)), k≥0 | Lossless because n is retained; label access and cost must be controlled. |
| REP-009 | Known-cycle attainment label with explicit finite step cap | Lossy derived observation with unknown outcome; not an oracle for nontermination. |
| REP-010 | Binary prefix p with suffix length m and suffix r, n=p2ᵐ+r, p≥1, 0≤r<2ᵐ | Lossless only when all three components are retained. |

Graph, geometric, algebraic and other structures can be cataloged by the same typed schema; do not extend integer-specific decoding to them without proof. Composite features inherit no automatic injectivity. Equality of digit weights or residues is not equality of integers. [Equivalence and invariants](REPRESENTATION_EQUIVALENCE.md) give the precise criteria.
