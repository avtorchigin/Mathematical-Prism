# Prior art and verification tools

Public sources consulted 2026-12-09 before protocol freeze: Solar-Lezama, *Program Synthesis By Sketching* (2008), describes counterexample-guided inductive synthesis: https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-176.html . Alur et al., *Syntax-Guided Synthesis* (2013), specify grammar-constrained synthesis: https://escholarship.org/uc/item/1g67m7hp . This pilot is a finite oracle-guided instance, not a new synthesis paradigm and not a complete verifier.

Lean documentation describes formal proofs and verification: https://lean-lang.org/theorem_proving_in_lean4/index.html . Lean was not found on the current PATH; SymPy and Z3 were also not available as Python modules in the preflight check. No installation was attempted, so no formal machine-checked proof or SMT-based counterexample claim is made. Abstracts and documentation, not the complete literature, were reviewed.
