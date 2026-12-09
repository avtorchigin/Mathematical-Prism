# Counterexample engine

The engine compares a candidate predicate to exact integer ground truth and preserves mismatches. Discovery, counterexample-search and final evaluation sets have disjoint `(base,n)` pairs. The counterexample pool combines ordered exhaustive bounded integers, boundary values, structured powers and neighbors, large numbers and seeded pseudorandom numbers. Every counterexample used for refinement becomes exposed; the independent final set is never fed back. The candidate search and representation conversion are bounded and costs recorded.

A mismatch in the enumerated finite counterexample pool is a valid mathematical counterexample. The first is minimal only within the explicitly sorted finite pool, not over all positive integers or all bases. Failure to find one proves only agreement on the examined pool. Symbolic solving is not implemented because no suitable solver is available; manual reasoning is separate.
