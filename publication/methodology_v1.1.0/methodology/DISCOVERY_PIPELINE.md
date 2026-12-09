# Reproducible discovery pipeline

1. **Problem definition:** record the object, domain, fixed map, equality, question, target label and conjecture status; state assumptions and known prior results.
2. **Representation generation:** register typed encodings and features, domains, decoders or loss, parameters, costs and implementation hashes. Check conversions and transition commutation on small cases; this is a test, not a universal proof.
3. **Pattern discovery:** use only the discovery partition; log all representations, searches, budgets, seeds, exclusions and failed candidates. Separate inputs, labels, code and results. Disclose AI involvement.
4. **Candidate formulation:** express each proposed rule with domain, quantifiers, prediction/abstention, assumptions and a frozen selection policy; register version and timestamp before opening validation.
5. **Independent validation:** use a separately implemented labeler and preassigned disjoint validation starts; freeze candidate first, record data exposure and shared-trajectory dependencies. A separate program alone is not external review.
6. **Counterexample search:** specify a finite search domain and budget; save every anomaly and exact witness. A found valid witness disproves a universal claim; absence of one in a finite search does not prove it.
7. **Mathematical proof:** attempt a proof independently of numeric observations, including boundary cases. Preserve gaps and failed routes. Formal proof checking or independent expert review, where available, strengthens assurance but is not assumed.
8. **Documentation:** archive code, cryptographic hashes, data, certificates, environment, commands, run IDs, UTC times, durations, resources, seeds and all outcomes; distinguish data observations from proven statements. Use new paths and IDs, never overwrite historical outputs.

Iterate only by declaring a new version and treating previously seen validation as discovery. Stop on unverifiable labels and classify them unknown, not as counterexamples, nontermination, or a new attractor. The [experiment specification](EXP-PRISM-001.md) implements a restricted proposed instance; no run is authorized by this document.
