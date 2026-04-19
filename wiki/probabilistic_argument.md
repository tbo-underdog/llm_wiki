# Probabilistic Argument

## Summary

The probabilistic (or heuristic) argument for the [[collatz_conjecture]] shows that Collatz sequences should shrink on average, providing strong evidence (but not proof) that all sequences converge.

## The Argument

Treating the parity of successive values as random, the odd step 3n+1 multiplies by ~3, and each subsequent halving divides by 2. The expected number of halvings before reaching the next odd number is:
- P(exactly one halving) = 1/2
- P(exactly two halvings) = 1/4
- etc.

The **average multiplicative factor per odd-to-odd step** is:

(3/2)^{1/2} · (3/4)^{1/4} · (3/8)^{1/8} · … = 3/4 < 1

**Source**: Van Bendegem (2005), Logic and Logical Philosophy 14:7-23.

This is derived as: the product converges to 3^{∑ k·(1/2^k)} / 2^{∑ k·(1/2^k)} = 3^1/2^1... actually the exponent of 3 is ∑_{k≥1} (1/2^k)·(1/k)... wait — more precisely, over a long sequence the log of the growth per step averages log(3)/2 - log(2) = log(3/2)/2... the Van Bendegem paper computes the geometric mean as 3/4 directly.

**Key consequence**: Since 3/4 < 1, sequences should shrink geometrically on average, making divergence (outcome 3) extremely unlikely.

## Why This Is Not a Proof

1. "On average" does not exclude specific sequences that always experience worst-case growth (only one halving each time, multiplying by 3/2 each step).
2. The assumption that parity is "random" is false — parity of Collatz iterates has deterministic structure.
3. The argument only rules out **almost all** counterexamples, not all.

Tao's 2019 result (not in this collection) made this rigorous: almost all Collatz orbits attain values arbitrarily close to 1. But "almost all" ≠ "all."

## Trifaro's Exponent Analysis

Trifaro (2025) formalizes a related idea using β = ln(3)/ln(2) ≈ 1.585. For each step in his reformulated sequence {v_l}, the exponent satisfies γ_l = ln(3 + 1/v_{l-1})/ln(2) → β as v → ∞. Since β > ln(2) = 1, each 3n+1 step multiplies by 2^γ where γ > 1, but since exponents α_i ≥ 2 with high probability (each step divides by at least 4 often), the net effect is shrinkage. His Conjectures 2.1/2.2 formalize the condition under which this leads to boundedness.

## Related

- [[mathematical_induction]] — why induction fails (complement approach)
- [[stopping_time]] — practical measure of convergence speed
- [[reformulated_sequence]] — odd-only steps make the 3/4 factor natural
- [[2_adic_valuation]] — the halving count per step
- [[collatz_conjecture]] — the statement this supports
