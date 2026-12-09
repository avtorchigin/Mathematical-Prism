# Mathematical Prism: Systematic Discovery of Mathematical Structures Through Representation Search

**A. V. Torchigin**  
Alexander Vladimirovich Torchigin, Independent Researcher  
ORCID: https://orcid.org/0009-0001-8021-1929  
Project: https://github.com/avtorchigin/Mathematical-Prism  
**Unpublished research draft — not externally peer reviewed**

## 1. Abstract

Mathematical Prism is a proposed methodology for investigating whether alternative representations make properties of the same mathematical object easier to discover, describe or prove. Its four organizational principles concern representation, composition, complexity and verification. We define exact encodings, property-sufficient projections and typed transformation chains, and describe a bounded computational prototype integrating registered representations with candidate search and counterexample checks. Recorded pilots recover known digit identities and compare representations on synthetic data and finite graph searches. Their results are mixed. In one twelve-task comparison, adaptive search used fewer charged transformation applications than breadth-first search but more predicate evaluations. A rule for constant sequences passed all registered finite sets while incorrectly accepting the arithmetic progression (1,2,3,4,5). This failure motivates structurally varied counterexamples and independently selected benchmarks. The evidence supports a reproducible exploratory workflow, not general superiority, established novelty or independent validation. All five conjectures in the first project preprint remain open.

**Keywords:** mathematical discovery; representation search; counterexamples; symbolic description; reproducibility; proof.

## 2. Introduction

The truth of a property is unchanged by a valid reformulation, yet a representation can alter which regularities are visible to a particular detector, how concise an expression is in a specified language and how a proof is organized. This observation is established mathematical practice, not a newly discovered theorem. Mathematical Prism proposes a common record of the original problem, representations and their composition, candidate generation, costs and verification. Its purpose is to study accessibility without confusing it with truth.

For example, the same positive integer is \(729_{10}=1011011001_2=1000000_3=3^6\). A detector that checks whether the ternary digit sum is one returns true for its canonical ternary encoding; the same digit-sum test on its binary or decimal encoding returns false. The underlying object remains 729, and its property of being a power of three does not depend on notation. The detector depends on its input representation and the base-dependent characterization; its unequal outputs do not change the mathematical truth. A base-three converter and digit-sum operation also have a cost. On all positive integers, not merely this example, the familiar ternary digit-sum-one criterion is equivalent to being a power of three; this is known mathematics, not a new discovery.

We distinguish truth of the property; discoverability by a specified search/detector under a budget; description complexity in a stated language; proof complexity in a fixed proof system; and actual computational cost including conversion, search and verification. None is automatically determined by the others.

The project distinguishes MP-A, exact mathematical discovery; MP-B, statistical pattern discovery; and MP-C, mathematical description and proof simplification. These objectives cut across an earlier distinction between research that preserves a fixed object or map and research that defines representation-dependent families. The latter must not be presented as a change of coordinates for the former. The principles and implementation are proposals and partial prototypes, not a guarantee of discoveries.

## 3. Scientific motivation and research questions

We ask: (i) when does a registered representation expose a property unavailable to an equally specified baseline; (ii) do composed transformations add value beyond comparably expressive individual operations; (iii) do search policies save resources when transformation, evaluation and verification costs are included; and (iv) what evidence is required to transfer a candidate back to the original problem? Our present experiments illustrate these questions but are too small and exposed to settle them generally.

## 4. Related work

Feature selection and construction are established fields [1,2]. AI Feynman exploits structure in symbolic regression [3], while deep symbolic regression uses learned search policies [4]. Counterexample-guided synthesis [5] and minimum description length [6] already address iterative refinement and explicit description accounting. AI-assisted conjecturing [7] and automated theorem proving [8] provide additional related contexts. Representation learning studies the role of encoded features [11], while the Ramanujan Machine generates conjectures from numerical matching [12]. These methods do not automatically prove that a new candidate holds universally. Mathematical Prism is presented as an integration of explicit representation chains, cost records and verification obligations; this preliminary literature review does not establish priority, exhaustive coverage or novelty for the integration.

## 5. Mathematical definitions

Let \(X\) be a domain, \(x\in X\), and \(P:X\to\{0,1\}\) a target property. A possibly partial representation \(R:D\subseteq X\to Y\) is an exact encoding on \(D\) if a decoder \(d\), with all needed parameters retained, satisfies \(d(R(x))=x\) for every \(x\in D\). A projection or derived feature need not be injective. For a fixed property, \(R\) is \(P\)-sufficient on \(D\) when a predicate \(Q\) on \(R(D)\) satisfies \(P(x)=Q(R(x))\) for all \(x\in D\); equivalently, \(P\) is constant on each fiber of \(R\). Property sufficiency does not recover the whole object.

If \(f_i\) are partial transformations, the chain \(C=f_k\circ\cdots\circ f_1\circ R\) is valid only where each output satisfies the next domain and all required parameters are retained. A detector can propose a predicate \(Q\), but agreement \(P(x)=Q(C(x))\) on a finite set is not universal equivalence. A counterexample is an allowed \(x\) for which the truth values differ. Proof requires both implications over the stated domain.

For example, canonical ternary digits with their base form an exact representation of positive integers. Binary population count is a lossy projection: 1 and 2 have the same count although they differ. It is nevertheless sufficient for the property “power of two,” because the count equals one exactly for that property; it is not sufficient for “equals one,” since it maps 1 and 2 alike. A valid chain can apply binary encoding followed by digit count only if the latter accepts the encoding's digit order and domain. Its validity merely establishes an executable composition. Property preservation requires the additional statement \(P(x)\leftrightarrow Q(C(x))\) on the declared domain. Discovering such a convenient Q is a search outcome; proving the equivalence is a separate obligation.

## 6. Methodological principles

**MP-P01 — Representation:** document the object, domain, assumptions, encoding and information loss. **MP-P02 — Composition:** check types and domain guards, and record property-preservation obligations for each chain. **MP-P03 — Complexity:** report representation construction, transformation, description, search, evaluation and proof costs separately under declared conventions. **MP-P04 — Verification:** preserve failures, test candidate correspondence and distinguish finite checks, informal proofs and actual formal checking. These are proposed practices, not proven guarantees.

## 7. Representation graphs and transformation chains

A directed graph represents registered types as nodes and applicable transformations as edges. Traversal is constrained by domains, compatible types, depth and resource budgets. A valid program path need not preserve \(P\): a lossy edge needs a property-specific argument. Different paths can be semantically redundant while having different costs. The recorded prototype contains positional encodings, digit features, residues, finite differences and selected trajectory operations; not every registry entry is executable or fully specified [9].

## 8. Mathematical discovery workflow

The proposed workflow defines the original problem; selects applicable representations; constructs valid chains; searches for structures; generates descriptions; seeks counterexamples; refines or rejects candidates; compares declared costs; establishes correspondence; attempts proof; and preserves results and limitations. These stages may iterate, but examples exposed during refinement are no longer independent tests. Current implementations cover bounded subsets rather than an integrated general-purpose mathematical reasoner [9].

![Figure 1. Workflow and evidence status.](figures/workflow.tex)

## 9. Quantitative evaluation framework

The proposed Pattern Visibility Matrix (PVM) indexes defined measurements such as detection probability, false-positive rate and uncertainty by task, representation and detector. Incompatible or unimplemented cells are missing, not failures. The Structural Complexity Matrix (SCM) separately records expression size, transformation cost, search and evaluation cost, proof description or proof-system length, and verification status. The shortest expression found under a bounded grammar is not necessarily a global minimum; unrestricted Kolmogorov complexity is not assumed computable.

For comparable error measures on the same objects and scope, and positive baseline error \(E_b\), a proposed Representation Gain is \(G=1-E_{new}/E_b\). It is undefined when \(E_b=0\). As an explicitly hypothetical example, 20 errors for a baseline and 15 for a new method on the same set give \(G=0.25\); this is not an experimental finding. Selective rules require common covered objects and separate coverage. Changes in detector, grammar or budget confound a representation-only interpretation. No universal score combines these distinct measurements.

An actual SCM cell in SC-001 for EXB-001 in binary reports a three-node count-of-one equality with zero recorded holdout and adversarial mismatches and a separately documented universal proof [9]. This is a bounded shortest-discovered candidate, not an end-to-end transformation or proof-cost optimum. Table 1 also illustrates a shorter, false training fit; no proof or total-cost minimum follows from syntax size. Actual PVM cells for SYN-001 appear in Table 3. Search efficiency is specified by resource counts or time to an operationally accepted candidate, not the retrospective first candidate that passes hidden data. Counterexample resistance is always relative to a stated generator, domain and budget: zero found counterexamples never proves universal correctness. Verification status records finite fit, rejection, conditional proof, informal universal proof or successful formal checking separately.

**Table 1. Structural Complexity Matrix examples from SC-001 [9].** The columns give the recorded shortest training fit in the bounded grammar. A dash means not recorded or not mechanically measured, not zero.

| Target and base | Candidate | Nodes / depth | Holdout / adversarial mismatches | Verification status |
| --- | --- | --- | --- | --- |
| Power of two; base 2 | count(1) = 1 | 3 / 2 | 0 / 0 | Informal universal proof |
| Power of three; base 3 | digit sum modulo 9 = 1 | 5 / 3 | 1 / 28 | Refuted; n=242 |
| Divisibility by three; base 10 | digit sum modulo 3 = 0 | 5 / 3 | 0 / 0 | Informal universal proof |

Per-candidate transformation cost: —; formal proof length: —. Aggregate encoding and interpreter times exist in the source but use differing workloads and are not comparable per-candidate measurements. The false base-three fit is not the separate seven-node correct criterion. Source: the SC-001 matrix and associated proofs [9].

![Figure 2. Representation graph and typed chains.](figures/graph.tex)

## 10. Computational implementation

The research prototypes include representation and transformation registries, bounded typed graph traversal, scalar predicate detectors, a separate typed expression generator, a finite counterexample-guided loop and independent arithmetic or trajectory checkers [9]. They are versioned experimental components, not a single complete theorem prover. Historical implementation defects are retained: the initial pilot mislabeled eight low ternary digits as a lossless representation; a corrected full encoding was introduced later without rewriting the frozen run.

## 11. Experimental design

The results below are selected from frozen project protocols and complete recorded results [9]. Statistical comparisons use registered synthetic generators and controls; graph-search comparisons specify task sets, policies and budgets. Existing data exposure, small samples, differences in false-positive rates, detector selection, grammars and costs limit causal attribution. Independent replay of calculations is not independent external peer review. No new experiments were run for this manuscript.

## 12. Experimental results

**Known integer property.** For integers \(b\ge2\) and \(n\ge1\), the canonical base-\(b\) digit sum is one exactly when \(n=b^k\) for some integer \(k\ge0\). Indeed, nonnegative digits sum to one precisely when one digit equals one and the others vanish. A bounded counterexample-guided study recovered this known identity: it rejected eight candidates across nine iterations; the discovery-only baseline made 808 errors on 4,096 held-out pairs, while the refined predicate made none. Both methods used the same precomputed candidate matrix, and the held-out set contained only 14 positive pairs; this is not a fair general runtime or balanced-accuracy superiority claim [9].

**Synthetic representation sensitivity.** In a new-seed periodicity experiment at sample size 512, amplitude 0.8 and noise 1.0, an eight-candidate detector reported 89.5% detection for raw values and 73.8% for signs, with observed false-positive rates 6.25% and 4.00%, respectively. The 15.75 percentage-point paired difference had an approximate 95% interval of 11.34–20.16 points. The differing false-positive rates, fixed thresholds and detector choices limit interpretation [9].

**Chains and search.** A two-edge first-difference/distinct-count chain recovered the arithmetic-sequence condition in a small graph where the registered original and one-edge strategies did not. A two-edge ternary encoding/digit-sum chain recovered the power-of-three criterion in a later finite search. These are known-result recoveries relative to the available grammar, not proofs that all single-step alternatives are inferior [9].

In a twelve-task operational pilot, adaptive search accepted candidates on seven tasks versus five for breadth-first search; those totals each include an incorrect universal rule. Adaptive used 92 visits and 776 charged transformation applications versus 109 and 896 for breadth-first search, but 2,936 predicate-object evaluations versus 1,480. Exhaustive search was a separately costed reference and stopped on acceptance. Equal visit limits were not equal total work [9].

**Table 2. Known-property recovery; SC-001 and CEG-001 [9].** Node counts are grammar-specific; proof status is independent of finite agreement.

| Target | Representation and predicate | Evidence | Status |
| --- | --- | --- | --- |
| Power of two | Binary count of ones = 1 | SC-001 EXB-001; 3 nodes; no recorded held-out mismatches | Known identity; informal universal proof |
| Power of b, b >= 2 | Base-b digit sum = 1 | CEG-001; selected from generic grammar | Known identity; informal universal proof |

**Table 3. Actual PVM entries, PVM-002 [9].** SYN-001, N=512, amplitude 0.8, noise 1.0; 400 positive and 400 negative evaluation series per condition.

| Representation; detector | Detection | Observed FPR | Limitation |
| --- | --- | --- | --- |
| Raw; eight lags | 89.5% | 6.25% | Fixed thresholds |
| Signs; eight lags | 73.75% | 4.00% | FPR differs from raw |

**Table 4. Counterexample-guided refinement, CEG-001 [9].** The 4,096 held-out pairs contain only 14 positives; both methods used a shared precomputed candidate matrix.

| Selection | Selected description | Exposed rejections | Held-out errors |
| --- | --- | --- | --- |
| Discovery only | digit sum modulo 5 = 1 | Not applied | 808 / 4096 |
| Counterexample-guided | digit sum = 1 | 8 across 9 iterations | 0 / 4096 |

**Table 5. Representative recorded chain recoveries [9].** The baseline and comparison are restricted to the registered graph and detector grammar.

| Experiment and target | Chain | Result | Scope |
| --- | --- | --- | --- |
| ARS-017-001 arithmetic sequence | first differences, then distinct count = 1 | Zero held-out errors | Known equivalence, 2 edges |
| ARS-019-001 power of three | ternary encoding, then digit sum = 1 | Found by full reference | Known equivalence, 2 edges; 3 static work units |
| ARS-019-001 constancy | first differences, then distinct count = 1 | Accepted but false universally | Counterexample (1,2,3,4,5) |

**Table 6. TASK-018 ARS-018-001 search comparisons [9].** Values are retrospective first held-out-correct visit / actual paths; a dash means none. Random column is successes out of ten seeds.

| Task | BFS | Adaptive | Beam | Random |
| --- | --- | --- | --- | --- |
| Powers of two | 4 / 12 | 3 / 12 | 3 / 7 | 7 / 10 |
| Divisible by three | none / 12 | 6 / 12 | none / 7 | 7 / 10 |
| Arithmetic sequence | 6 / 8 | 3 / 8 | 5 / 6 | 10 / 10 |
| T(n) < n | 6 / 12 | 5 / 12 | none / 7 | 8 / 10 |

The sequence space exhausted before the 12-path cap. Retrospective first correctness is not a permissible operational stopping oracle; random seeds do not represent ten independent mathematical families.

**Table 7a. TASK-019 ARS-019-001 outcomes [9].** Correctness counts below are subsequent mathematical assessment, not search-time acceptance.

| Strategy | Accepted tasks / 12 | Universally justified | Incorrect universal rule |
| --- | --- | --- | --- |
| Original | 0 | 0 | 0 |
| BFS | 5 | 4 | 1 |
| Beam | 4 | 3 | 1 |
| Adaptive | 7 | 6 | 1 |
| Full reference | 8 | 7 | 1 |

**Table 7b. TASK-019 ARS-019-001 recorded costs [9].**

| Strategy | Paths | Transformation charges | Predicate checks |
| --- | --- | --- | --- |
| Original | 12 | 0 | 320 |
| BFS | 109 | 896 | 1480 |
| Beam | 74 | 824 | 1752 |
| Adaptive | 92 | 776 | 2936 |
| Full reference | 218 | 2352 | 4904 |

Charged transformation applications are conservative budget units, not timing. The reference has different path limits and stops on acceptance. More visited paths can require fewer predicate checks if fewer visited representations admit scalar detectors; conversion, intermediate evaluation and verification have their own costs.

## 13. Negative results and verification failures

The synthetic complementarity study did not establish a general advantage for combined representations; comparisons had different observed false-positive rates and detector designs. Neither the finite graph studies nor their short timing measurements establish general adaptive-search superiority.

For the constant-sequence task, the accepted predicate was “all consecutive differences are equal.” Every constant sequence satisfies it, but the nonconstant sequence \((1,2,3,4,5)\) does too. Therefore the predicate is necessary but not sufficient for constancy. It passed all registered discovery, counterexample and final examples because these disjoint sets shared a narrow construction template. Fourteen of 74 accepted runs had this same false universal rule; repeated seeds are not independent mathematical tasks. Benchmark families were selected by the same assistant after inspection of the graph, and historical nonexposure was not established [9]. This case illustrates why held-out agreement and a finite counterexample budget cannot substitute for proving the reverse implication.

Let P mean constancy and Q mean equal consecutive differences. A proof of necessity establishes \(P\Rightarrow Q\); sufficiency requires \(Q\Rightarrow P\); equivalence requires both. In TASK-019 each split shifted the values of constant positives and changed only the last element of negative examples, so distinct tuples still shared the same structural blind spot: no nonconstant arithmetic progression occurred as a negative. Proposed follow-up checks include independently selected nonconstant arithmetic progressions, edge lengths, structured boundary values, and different construction families. Their general effectiveness has not been validated; finite resistance remains distinct from proof.

![Figure 3. Verification outcomes and counterexample.](figures/verification.tex)

## 14. Applications to discrete dynamical systems

The original Torchigin map is \(T(n)=n/2\) for even positive \(n\), and \(T(n)=n+s_2(n)\) for odd \(n\), with \(s_2\) the binary population count. For odd \(n\), define the induced odd-state map \(U(n)=(n+s_2(n))/2^{v_2(n+s_2(n))}\), where \(v_2\) is the exponent of two dividing its positive argument. One \(U\)-step corresponds to one odd \(T\)-step followed by \(v_2\) halvings; the number of original steps varies, so this is not stepwise conjugacy.

For odd \(n>1\), the documented proof gives \(U(n)<n\) exactly when \(s_2(n)\) is odd, and \(U(n)>n\) exactly when it is even; \(U(1)=1\). This one-step identity does not prove convergence. Nine tested ranking functions at each of four fixed horizons 1, 2, 4 and 8 all had finite counterexamples; this does not exclude other rankings or variable-time descent [9]. The first project article states five conjectures, all open [10].

## 15. Discussion

The power criterion illustrates that a compact representation-specific predicate can support a simple proof. The constant-sequence failure shows the converse risk: an apparently simple and empirically perfect predicate may express a weaker property. Claims about usefulness should therefore include the target property, available operations, transformation costs, failure modes and a proof obligation. Representation and detector choices were not generally isolated as causal factors in the recorded pilots.

## 16. Limitations

The test suites are small, partly historically exposed and not independently selected. Several detectors and representation families remain unimplemented; grammar and baseline expressiveness differ. The experiments do not establish global expression or proof minimality. Reported counterexample checks are bounded, and independent program implementations do not constitute independent external mathematical review. Statistical findings depend on nulls and calibration. The literature review is preliminary, and no scientific priority is claimed. The reported project proofs have not been claimed as formally machine-checked.

## 17. Open research questions

Can independently selected adversarial task families reveal stable benefits under matched operation and verification budgets? When do chains outperform equally expressive composite operations? How can transformation and proof costs be compared across formal languages? Which counterexample procedures expose necessary-but-insufficient conditions? Can representation and detector effects be isolated in factorial designs? These are proposed research questions, not established results.

## 18. Conclusion

Mathematical Prism offers a structured, testable research organization for representation search, not an assurance of discovery. The recorded examples show both useful recovery of known descriptions and a serious false acceptance. Future evaluation must preserve original problem semantics and account for evidence, costs and failures together.

## 19. Reproducibility and data availability

The public project repository contains the first release [10]. The later TASK-007–020 research materials, frozen protocols, intermediate data, source versions, negative results and independent replay programs used for this unpublished draft are presently local project records [9]; their public availability is not asserted. A separately assembled local candidate reproducibility package and the evidence map accompany the draft for review. Release of those materials requires separate authorization and completion of privacy and licensing review. The previous-publication DOI supplied by the author is recorded in [10], but its resolver and Zenodo metadata could not be independently accessed during preparation and must be checked before release.

## 20. Author contributions and AI assistance

A. V. Torchigin directed the project, set research objectives and restrictions, made research decisions and retains responsibility for the manuscript's scientific claims. The author confirmed that OpenAI ChatGPT contributed to initial exploration, map and conjecture formulation, pattern identification, experimental planning and mathematical arguments. Codex contributed implementation, auditing, proof development, computational checks, reproducibility infrastructure and documentation, including this draft. Detailed attribution of every historical run is not independently reconstructed. AI systems are research assistants, not authors; independent external mathematical review remains outstanding.

## 21. References

[1] I. Guyon and A. Elisseeff, “An Introduction to Variable and Feature Selection,” *JMLR* 3 (2003), 1157–1182. https://jmlr.org/papers/v3/guyon03a.html

[2] W. Fan et al., “Generalized and Heuristic-Free Feature Construction for Improved Accuracy,” 2010. https://doi.org/10.1137/1.9781611972801.55

[3] S.-M. Udrescu and M. Tegmark, “AI Feynman: a Physics-Inspired Method for Symbolic Regression,” *Science Advances* 6 (2020), eaay2631. https://arxiv.org/abs/1905.11481

[4] B. K. Petersen et al., “Deep symbolic regression: Recovering mathematical expressions from data via risk-seeking policy gradients,” ICLR 2021. https://arxiv.org/abs/1912.04871

[5] A. Solar-Lezama, *Program Synthesis By Sketching*, PhD dissertation, University of California, Berkeley, 2008. https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-176.html

[6] P. Grünwald, “A tutorial introduction to the minimum description length principle,” 2004. https://arxiv.org/abs/math/0406077

[7] A. Davies et al., “Advancing mathematics by guiding human intuition with AI,” *Nature* 600 (2021), 70–74. https://doi.org/10.1038/s41586-021-04086-x

[8] T. H. Trinh et al., “Solving olympiad geometry without human demonstrations,” *Nature* 625 (2024). https://doi.org/10.1038/s41586-023-06747-5

[9] Mathematical Prism project, TASK-007–020 experimental and theoretical records, unpublished local project materials; see [claims and evidence](CLAIMS_AND_EVIDENCE.md) and [reproducibility](REPRODUCIBILITY.md).

[10] A. V. Torchigin, *The A. V. Torchigin Conjectures: Binary Population Count Dynamics, Attractors, and Prefix Symmetries*, Mathematical Prism v1.0.0, public repository release. Author-supplied DOI: https://doi.org/10.5281/zenodo.24958234 (metadata verification pending). https://github.com/avtorchigin/Mathematical-Prism

[11] Y. Bengio, A. Courville and P. Vincent, “Representation Learning: A Review and New Perspectives,” 2013. https://arxiv.org/abs/1206.5538

[12] G. Raayoni et al., “The Ramanujan Machine: Automatically Generated Conjectures on Fundamental Constants,” 2019. https://arxiv.org/abs/1907.00205
