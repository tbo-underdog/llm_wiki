# Cycles and Loops

## Summary

A **cycle** in the Collatz dynamical system is a finite set of positive integers {n₁, n₂, …, n_t} such that applying the [[collatz_map]] repeatedly cycles through them: n₁ → n₂ → … → n_t → n₁. The [[collatz_conjecture]] requires that the only cycle is {1, 4, 2} (or equivalently {1} in the odd-only [[reformulated_sequence]]).

## Known Cycle: {1, 4, 2}

The sequence 1 → 4 → 2 → 1 is the only known positive integer cycle. In the odd-only reformulation {v_l}, this corresponds to the fixed point v_l = 1 for all l from some rank onward.

## No-Cycle Theorems

### Cycle of Length 1 (Fixed Points)
**Trifaro (Theorem 5.1)**: The only cycle of length 1 in the odd-only sequence {v_l} is v_l = 1. Proof: v_l = q is a fixed point iff q = (3q+1)/2^{α₀}, which gives q = 1/(2^{α₀}-3). For q to be a positive odd integer, 2^{α₀} - 3 = 1 → α₀ = 2, q = 1.

**Krishna (Proposition 2.a)**: In the full sequence, n_s ≡ n_s requires n_s = 1. Proof: 3n_s + 1 = n_s · 2^b → n_s(2^b - 3) = 1 → 2^b = 4, b = 2, n_s = 1.

### Cycle of Length 2 and 3
**Trifaro (Theorem 5.2)**: The odd-only sequence {v_l} has no cycle of length 2 or 3. Proved by writing the cycle condition algebraically and showing the resulting equation has no positive odd integer solutions (for length 2: q = (3+2^{α₀})/(2^{α₀+α₁}-9), needs denominator > numerator but fails; for length 3: similar integrality constraints fail).

### Cycle of Length t ≥ 4
**Trifaro (Theorem 5.3)**: No cycle of length t ≥ 4 in the odd-only sequence. 

Key step: the cyclicity condition can be written as 2^{e₁} · A = 3^t · B where A is odd and B is even. Since gcd(2,3) = 1 and factorization is unique, A = 3^t · m and B = 2^{e₁} · m for some odd m ≥ 1. Then B grows exponentially as the number of repetitions k → ∞ while 2^{e₁} · m is fixed, giving a contradiction.

## Cyclicity Condition (Full)

For a general cycle of length t in the odd-only sequence with exponents (α₀, α₁, …, α_{t-1}), the cyclicity condition is:

q = [3^{t-1} + ∑_{i=0}^{t-2} 3^{t-2-i} · 2^{∑_{j=0}^{i} α_j}] / [2^{∑_{i=0}^{t-1} α_i} - 3^t]

For q to be a positive odd integer, the denominator must be positive and divide the numerator.

## Conclusion: Stationarity (Trifaro Theorem 6.1)

Combining:
1. {v_l} is upper bounded (Theorem 3.1)
2. {v_l} maps ℕ to a finite subset of ℕ (from the upper bound)
3. Pigeonhole principle → some value repeats → cycle exists
4. Only possible cycle is {1} (from Theorems 5.1–5.3)
5. Therefore {v_l} → 1 from some rank onward

## Remaining Gap

Trifaro's proof of step (1) — that the sequence is upper bounded — depends on Conjectures 2.1 and 2.2, whose proof in Section 4 is problematic: it relies on knowing that specific values (1, 3, 5, 7, 9, …) already reach the cycle, which assumes parts of the conjecture.

## Related

- [[reformulated_sequence]] — the {v_l} sequence in which cycles are analyzed
- [[collatz_map]] — the map whose cycles are excluded
- [[hailstone_sequence]] — the full sequence reaching the unique cycle {1,4,2}
- [[collatz_conjecture]] — equivalent to: {1,4,2} is the only cycle
