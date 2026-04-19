# Collatz Map

## Summary

The Collatz map (also called the Collatz function or 3x+1 function) is the rule that defines the [[collatz_conjecture]]. It maps any positive integer to a successor.

## Definition

$$C(n) = \begin{cases} n/2 & \text{if } n \equiv 0 \pmod{2} \\ 3n+1 & \text{if } n \equiv 1 \pmod{2} \end{cases}$$

Equivalent notation used across papers:
- `f(n)` — Zhang Yue, Krishna
- `T(n)` — Schwob et al.
- `C(k)` — Jackson

## Variants

**Total stopping time form**: iterate C until reaching 1. The **trajectory** (Jackson) or **orbit** is the full sequence.

**Syracuse / odd-only form**: compose 3n+1 with repeated halving to always land on an odd number. Called the **transformation** by Krishna. Formally: if n is odd, apply 3n+1 then divide by 2^v(n) where v is the [[2_adic_valuation]]. Used by Trifaro (reformulated sequence {v_l}), Orús-Lacort & Jouis, and Kiemes.

**Reduced Collatz Conjecture (RCC)**: Ren's reduction (not in this collection) to a smaller equivalent problem.

## Properties Proved in the Collection

- **No fixed point other than 1**: Krishna's Proposition 2.a proves n_s ≡ n_s requires n_s = 1. Trifaro Section 5.1 proves the only cycle of length 1 is value (1).
- **No cycle of length 2 or 3**: Trifaro Theorems 5.2 and 5.3.
- **No cycle of length t ≥ 4**: Trifaro Theorem 5.3 — proved using irrationality of β = ln(3)/ln(2).
- **n_s ≢ 0 mod 3**: Krishna Corollary 3.0 — any output of the odd transformation cannot be divisible by 3.
- **For b > 1, n_s < n_x**: Krishna Corollary 1.0 — after a "deep" transformation (b ≥ 2 halvings), the result is smaller than the input.
- **Peak values ≡ 0 mod 4**: Schwob et al. Theorems 4–10.

## Relationship to Binary Representation

Kiemes (2025) reformulates: working only on odd mantissas m(n) = n/2^{t(n)}, the map becomes a_{i+1} = 3a_i + 2^{t(a_i)}. The leading bit grows at rate log₂(3) ≈ 1.585 per step while trailing bits grow ~2 per step stochastically — the "race to one." See [[binary_representation]].

## Related

- [[hailstone_sequence]] — the trajectory under repeated application
- [[stopping_time]] — how many steps to reach 1
- [[peak_values]] — maximum value in a trajectory
- [[reformulated_sequence]] — odd-only variant
- [[2_adic_valuation]] — role of 2-adic structure
- [[collatz_conjecture]] — the conjecture about this map
