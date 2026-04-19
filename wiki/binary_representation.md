# Binary Representation (Bit-Race)

## Summary

Kiemes (2025) reformulates the [[collatz_conjecture]] using binary (base-2) representation, viewing the problem as a "race" between the leading bit and trailing bit of iterates. This gives an alternative structural perspective complementary to the [[2_adic_valuation]] approach.

## Key Definitions (Kiemes 2025)

For any positive integer n written in binary:
- **t(n)** = trailing bit = number of trailing zeros = v₂(n) (the [[2_adic_valuation]])
- **l(n)** = leading bit = position of the most significant 1-bit = ⌊log₂(n)⌋
- **m(n)** = mantissa = n / 2^{t(n)} (the odd part of n)
- **d(n)** = distance = l(n) - t(n) = bit-width of the odd core

## Reformulated Sequence

Working only on odd mantissas, the sequence becomes:

a_{i+1} = 3a_i + 2^{t(a_i)}

(This is equivalent to the standard odd-step: 3a_i + 1 then factor out the exact power of 2, but expressed to keep a_{i+1} odd.)

Actually more precisely: Kiemes works with odd values only. If a_i is odd, the standard step gives (3a_i + 1) / 2^{v(3a_i+1)} which is the next odd value, and this equals 3a_i/2^{...}... The key insight is tracking l and t separately.

## The Race

- **Leading bit growth**: Each 3n+1 step multiplies by approximately 3, so l(n) grows by log₂(3) ≈ 1.585 bits per step.
- **Trailing bit growth**: Stochastic — on average grows by ~2 bits per step (since v(3n+1) ≥ 1 always, and often ≥ 2).

Since trailing bits grow faster than leading bits on average, the distance d(n) = l(n) - t(n) must eventually decrease, forcing the sequence to simplify.

## Proof Strategy (Kiemes)

1. Assume for contradiction there exists a non-converging set V with minimum distance d₀.
2. Show d(a_i) eventually falls below d₀ for any sequence starting in V.
3. Contradiction — so V cannot exist and all sequences converge.

**Equidistribution Theorem** (Kiemes): 5-bit windows (consecutive 5-bit patterns) are equidistributed in Collatz sequences. This is used to rule out patterns that could sustain non-convergence.

## Collatz Phase Representation Connection

Ueoka, Hyuga, Yamadori (2025) develop a closely related structural view: **Collatz Phase Representation** (CPR). See [[collatz_phase_representation]]. In CPR:
- Ketsu K(d) = d consecutive zeros = 2-adic gap
- The n/2 operation is "positional translation" shifting the focus digit toward the most significant bit
- The 3n operation changes local unit structure

Both approaches track the "zero content" (Ketsu total length H_K in CPR, or trailing zeros t(n) in Kiemes) as the key measure of structural complexity.

## Contradiction

Kiemes' equidistribution theorem and proof by contradiction appear more rigorous than many other attempts in this collection. However, the proof has not been peer-reviewed and the equidistribution argument for 5-bit windows requires independent verification.

## Related

- [[2_adic_valuation]] — t(n) = trailing zeros
- [[collatz_phase_representation]] — parallel structural approach
- [[reformulated_sequence]] — odd-only step where binary structure is clearest
- [[probabilistic_argument]] — heuristic version of the same convergence intuition
- [[collatz_conjecture]] — the statement being proved
