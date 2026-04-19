# Noble Manifold (PNBA Framework)

## Summary

The Noble Manifold is a concept introduced by Russell Trent (2026) in "The Collatz Conjecture as a Noble Convergence Problem." It refers to the set of all powers of 2: {1, 2, 4, 8, 16, …} = {2^k : k ≥ 0}. These are the "noble" numbers toward which all Collatz sequences are argued to converge.

## PNBA Framework

Trent's framework decomposes every positive integer n as:

**n = 2^v × B**

where:
- **v** = [[2_adic_valuation]] of n (largest power of 2 dividing n)
- **B** = odd part of n (the body; always odd, B ≥ 1)
- **τ = B/2^v** = "torsion" (a rational number measuring deviation from noble)
- **Noble manifold** = {n : B = 1} = {2^k} = pure powers of 2

A number is "noble" iff its odd part is 1, iff it is a power of 2. The Collatz conjecture then becomes: every positive integer's orbit eventually reaches the noble manifold.

## Finite Escape Theorem

Trent's central result: **growth steps (v' = 1) cannot persist indefinitely.**

A "growth step" occurs when applying 3B+1 (scaled appropriately) increases the torsion — i.e., the odd part becomes larger relative to the 2-adic component.

**Wiki note — empirical counterexample found**: The wiki previously stated "at most 2 consecutive growth steps for B≡7 mod 8." This is false. Empirical check: n=255≡7 mod 8 produces 7 consecutive growth steps (255→383→575→863→1295→1943→2915→...), and n=127 produces 6. The mod 8 class 7 is closed under growth steps when (v-7)/8 is odd, producing arbitrarily long chains.

The actual behavior: v≡7 mod 8 maps to:
- v≡7 mod 8 (another growth step) when (v-7)/8 is odd
- v≡3 mod 8 (still possibly a growth step) when (v-7)/8 is even

Consecutive growth chains from B≡7 mod 8 are bounded only in the sense that arbitrarily long chains starting from small numbers are not dense — but no fixed finite bound holds for all n.

**What Trent's paper likely actually states** is a weaker or differently quantified version of escape. The Lean 4 formal proof (if correct) resolves this — the wiki description may have over-simplified the theorem. Pending community audit of the Lean 4 proof.

The argument: indefinitely many growth steps would require B₀ ≡ −D_n mod 2^n for all n simultaneously, which would require infinite precision — impossible for a finite integer. This argument bounds *infinite* chains, not finite ones of arbitrary length.

## Formal Verification

Trent claims a Lean 4 formal proof with:
- 27+ theorems
- 0 "sorry" (no unproven gaps)
- DOI: 10.5281/zenodo.18719748

This is the only paper in this collection claiming a machine-verified formal proof.

## Contradiction / Notes

- The Finite Escape Theorem (at most 2 growth steps) is the key claim. If correct, it bounds the "upward drift" and forces eventual descent to 1. However:
  - Bounding consecutive growth steps does not immediately imply convergence — sequences can still have unboundedly many non-consecutive growth steps.
  - Trent's full argument requires showing the total measure of growth is dominated by restoring steps. This part is more subtle.
- The Lean 4 proof, if verified by the community, would be the strongest result in this collection.
- The PNBA/torsion framework closely parallels Kiemes' d(n) distance and the [[collatz_phase_representation]] Ketsu length H_K — all measure "distance from powers of 2."

## Relationship to Other Papers

| Concept | Trent | Kiemes | Ueoka et al. |
|---|---|---|---|
| Distance from 2^k | Torsion τ = B/2^v | d(n) = l(n) - t(n) | H_K (total Ketsu length) |
| Target state | Noble manifold {2^k} | t(n) = l(n), d=0 | μ(n) = 1, single Ren unit |
| Mechanism | Finite escape of growth steps | Leading vs trailing bit race | Structural simplification by NCO |

## Related

- [[2_adic_valuation]] — the v in n = 2^v × B
- [[collatz_map]] — the map whose orbits approach the Noble manifold
- [[binary_representation]] — Kiemes' parallel structural view
- [[collatz_phase_representation]] — Ueoka et al.'s parallel structural view
- [[collatz_conjecture]] — equivalent to: all orbits reach Noble manifold
