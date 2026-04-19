# Reformulated Sequence (Odd-Only / Syracuse Map)

## Summary

The reformulated Collatz sequence tracks only the **odd values** in the [[hailstone_sequence]], skipping even steps. Several papers (Trifaro 2025, Orús-Lacort & Jouis 2022, Kiemes 2025, Krishna 2023) work with this variant because it eliminates trivial halvings and exposes the essential dynamics.

## Definition

Let f = 2^α · p where p is odd (the starting number's odd part). The reformulated sequence {v_l} for l ∈ ℕ is:

- v_0 = (3p+1) / 2^{α_0} (first odd value after the initial 3p+1 step)
- v_{l+1} = (3v_l + 1) / 2^{α_l} where α_l = v₂(3v_l + 1)

Here α_l ∈ {1, 2, 3, …} counts how many times to divide by 2 to reach the next odd value. This is exactly the [[2_adic_valuation]] of 3v_l + 1.

**General term** (Trifaro 2025, Definition 1.1 / Orús-Lacort & Jouis 2022):

v_l = [3^l(3p+1) + ∑_{i=0}^{l-1} 3^{l-1-i} · 2^{∑_{j=0}^{i} α_j}] / 2^{∑_{i=0}^{l} α_i}

Split as v_l = A_l + B_l where:
- A_l = 3^l(3p+1) / 2^{∑α_i} (decays to 0 since 3/2^β < 1 for β = ln(3)/ln(2))
- B_l = ∑_{i=0}^{l-1} 3^i / 2^{∑_{j=l-i}^{l} α_j} (a geometric-like accumulation)

## Key Properties

**Boundedness (Trifaro Theorem 3.1)**: Assuming Conjectures 2.1/2.2, the sequence {v_l} is upper bounded — there exists M^p ∈ 2ℕ+1 such that v_l ≤ M^p for all l. This uses the fact that both A_l → 0 and B_l converges when exponents sum faster than β(l+1).

**No non-trivial cycles**: Trifaro Theorems 5.1–5.3 prove:
- Only cycle of length 1 is v_l = 1 (Theorem 5.1)
- No cycle of length 2 or 3 (Theorem 5.2) — using integrality constraints
- No cycle of length t ≥ 4 (Theorem 5.3) — key uses: irrationality of β = ln(3)/ln(2), unique prime factorization

**Convergence (Trifaro Theorem 6.1)**: Upper bounded + no non-trivial cycles + pigeonhole principle → sequence is eventually periodic → only cycle is {1} → sequence becomes stationary at 1.

## Orús-Lacort & Jouis Version (2022)

Same general formula but used in a complete induction framework. Case 1 (m+1 even): clean proof. Case 2 (m+1 odd): requires (3/4)^k → 0, which is valid but invoking k → ∞ implicitly assumes the odd-to-odd subsequence is infinite (i.e., the sequence doesn't terminate), making the argument circular. See [[mathematical_induction]].

## Krishna's Transformation View (2023)

Krishna defines each "transformation" as exactly one application of 3n+1 followed by maximum halvings. He proves:
- b = 1 (one halving): output > input (growth)
- b ≥ 2 (two or more halvings): output < input (reduction)
- No value can grow **continuously** — after any b=1 growth, the value 3r₁(x) divided by 2 always forces b ≥ 2 in the next step (Corollary 2.0: r₁(s) = (3/2)r₁(x))
- Therefore continuous growth to infinity is impossible (Proposition 1.0)

## Contradiction / Note

- Trifaro's proof is the most complete in structure but relies on Conjectures 2.1 and 2.2 which he "proves" in Section 4 by a circular argument (using the fact that certain values reach 1 as evidence the sequence is bounded).
- Krishna's result (no continuous growth to infinity) is valuable but does not rule out **discontinuous** (intermittent) growth to infinity.

## Related

- [[collatz_map]] — the map whose odd-only subsequence this tracks
- [[2_adic_valuation]] — the α_i halving counts
- [[probabilistic_argument]] — statistical behavior of {α_i}
- [[mathematical_induction]] — induction on this reformulation
- [[stopping_time]] — length of {v_l} until reaching 1
- [[collatz_conjecture]] — equivalent to: {v_l} always reaches 1
