# Definitions and notation

For n ∈ ℕ⁺, let s(n) = popcount(n), T(n) = n/2 when n is even, and T(n) = n+s(n) when n is odd. The author proposes the name **A. V. Torchigin Map** for this map; this is provisional author-assigned terminology, not a claim of established usage or priority. See [PRIOR_ART](PRIOR_ART.md). Set s(0)=0 for suffix calculations. Define T⁰(n)=n and Tᵏ⁺¹(n)=T(Tᵏ(n)). A cycle is a finite nonempty periodic orbit. Let A1=(1,2) and A2=(5,7,10).

Bᵢ={n: there exists k≥0 such that Tᵏ(n) ∈ Aᵢ}. This definition does not assume B1 ∪ B2 = ℕ⁺. The outcome of a trajectory remains unknown unless it has been shown to reach one of these cycles or another cycle. A step limit does not establish divergence.

For N≥1, let Dᵢ(N)=|Bᵢ∩[1,N]|/N. The binary subsequence Dᵢ(2ᵏ) and the natural density lim N→∞ Dᵢ(N) are distinct questions. For a prefix p and m≥0, a number has the form p·2ᵐ+r, 0≤r<2ᵐ. A signature is the sequence of actually established basin memberships for a given m.
