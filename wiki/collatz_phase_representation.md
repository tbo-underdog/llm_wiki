# Collatz Phase Representation (CPR)

## Summary

Collatz Phase Representation (CPR) is a novel numerical model introduced by Ueoka, Hyuga, and Yamadori (July 2025) that describes positive natural numbers using **signs and consecutive zeros** rather than conventional positional notation. It provides a structural language for analyzing the [[collatz_conjecture]].

## Basic Components

CPR has three building blocks:

### Ketsu K(d)
- Name from Japanese for "connection"
- K(d) represents d consecutive zeros (d ≥ 0)
- Numerically: multiplies the entire right-hand element by 2^d
- Represents the "potential" or "space" of a number
- Deeply involved in carry-over and cancellation during Collatz operations

### Tan T(sign)
- Name from Japanese for "single/unit"
- T(p): positive Tan, corresponds to positional value +1
- T(m): negative Tan, corresponds to positional value -1
- Always appears after a Ketsu K(d), forming a unit K(d)T(sign)
- Terminal element of the representation

### Ren R(k, initial_sign, final_sign)
- Name from Japanese for "sequence/continuation"
- Represents a sequence of k alternating signs (p and m)
- Always follows a Ketsu K(d), forming K(d)R(k, init, final)
- Internal structure follows specific rules for cancellation and connection patterns

## Conversion

Numbers are represented in CPR via their **alternating binary representation** (ABR): any natural number N = ∑ aᵢ·2^i where aᵢ ∈ {-1, 0, +1}, non-adjacent nonzero. Then:
- aᵢ = +1 → sign p
- aᵢ = -1 → sign m  
- aᵢ = 0 → contributes to a Ketsu K(d)

Consecutive zeros are grouped as Ketsu. Signs alternate by the ABR non-adjacency property.

**Example**: 5 = 8 - 4 + 2 - 1 = pmpm in CPR
**Example**: 1 = 2 - 1 = pm in CPR

## Normalization Rules

- 0pp = pmp (cancellation of consecutive same signs through zero)
- 0mm = mpm
- Signs in CPR always appear alternating — no pp or mm in normalized form

## Complexity Measures

For an odd number N with CPR:
- **H_K**: total length of all Ketsu (total count of zeros)
- **H_R**: total length of all Ren components
- **μ_K**: number of Ketsu units
- **μ_R**: number of Ren units
- **μ_T**: number of Tan units
- **μ(n)** = μ_T(n) + μ_R(n) = total number of units

## Core Theorem

**Evaluation Inequality** (Proposition 3.3.1): For any odd n with CPR, after the 3n+1 operation:

H_K(3n) ≥ H_K(n) + H_R(n) - 3μ_R(n) - 2μ_T(n) ≥ H_K(n) - 2μ(n)

This means H_K doesn't increase unboundedly — structural cancellations during 3n dominate.

## NCO Algorithm and Convergence

The **New Collatz Operation (NCO)** algorithm: repeatedly apply Collatz operations to reduce μ(n) (the number of units) until μ = 1. Once μ = 1, the number has a "single Ren unit" CPR form (like pmpm or pm), meaning:
- Applying 3n+1 once gives a power of 2
- Powers of 2 trivially converge: 2^x → 2^{x-1} → … → 1

**Convergence claim**: NCO always terminates (always reduces μ) because:
1. H_K stays bounded by the inequality above
2. The structure must simplify
3. Eventually μ = 1 → power of 2 → reaches 1

## Parallel with Other Frameworks

| CPR | Noble Manifold (Trent) | Kiemes |
|---|---|---|
| Ketsu H_K | v (2-adic valuation) | Trailing zeros t(n) |
| μ(n) = number of units | Deviation from noble manifold | Distance d(n) |
| μ = 1 (single unit) | Noble = power of 2 | d = 0, t = l |
| NCO reduces μ | Finite Escape Theorem | Trailing bit wins race |

## Contradiction / Notes

- CPR is a genuinely novel and creative approach. The alternating binary representation is well-known in number theory, but using it as a structural language for Collatz analysis is new.
- The paper is by independent researchers (one a high school student), not peer-reviewed.
- The key step "NCO always reduces μ" needs rigorous proof — the evaluation inequality gives a lower bound on H_K but not a direct proof that μ decreases monotonically.
- The approach is the most structurally sophisticated of the "claimed proofs" in this collection.

## Related

- [[binary_representation]] — Kiemes' parallel structural approach
- [[noble_manifold]] — Trent's parallel structural approach
- [[2_adic_valuation]] — Ketsu K(d) represents v(n)
- [[collatz_map]] — the operations analyzed in CPR
- [[collatz_conjecture]] — the statement being proved
