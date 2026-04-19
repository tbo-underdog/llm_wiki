# Contradictions and Tensions Across Papers

## Summary

The 13 papers in this collection span 2005–2026 and represent diverse approaches. Several make incompatible claims or reach conclusions that conflict.

## Direct Contradictions

### 1. Is Induction Viable?

| Paper | Position |
|---|---|
| Van Bendegem (2005) | Explicitly: "forget about mathematical induction" — explains why induction cannot work |
| Zhang Yue (2022) | Uses induction, claims success |
| Orús-Lacort & Jouis (2022) | Uses complete induction, claims Case 1 proved, Case 2 "follows" |
| Fazeli (2025) | Uses induction-adjacent lemma chains, claims proof |

**Verdict**: Van Bendegem's analysis is correct. The induction attempts fail for the reasons he identifies.

### 2. Verification Bound

| Paper | Bound |
|---|---|
| Van Bendegem (2005) | 3.24 × 10^17 |
| Jackson (2015) | 2^58 ≈ 2.88 × 10^17 |
| Krishna (2023) | 2^68 ≈ 2.95 × 10^20 |
| Ueoka et al. (2025) | 2^68 |

These reflect different publication dates and sources. The current record (Oliveira e Silva, ~2020) is approximately 2^68.

### 3. Proof Status

Every paper except Van Bendegem (2005), Schwob et al. (2021), and Jackson (2015) claims to prove the conjecture. These claims are mutually independent (each uses a different approach) but the mathematical community has not accepted any of them. The most rigorous claimed proof is Trent (2026) with Lean 4 formalization — but peer review is pending.

### 4. Role of Multiples of 3

| Paper | Claim |
|---|---|
| Chen (2025) | Odd multiples of 3 are "branching numbers" — terminal nodes in the inverse tree with no odd predecessor |
| Krishna (2023, Corollary 3.0) | No Collatz output n_s is ≡ 0 mod 3 — forward sequences never land on multiples of 3 from odd inputs |

**These are compatible**: the forward map never hits multiples of 3 (via odd steps), and the inverse map cannot pass backward through them in the odd-step tree. Both are correct observations about complementary directions.

### 5. Continuous Growth vs. All Growth

| Paper | Claim |
|---|---|
| Krishna (2023, Prop 1.0) | No number can grow to infinity **continuously** (i.e., b=1 at every transformation step) |
| Krishna (2023, end of §Corollary 2) | "The question of discontinuous growth to infinity remains valid and thus open" |

This is an explicit self-acknowledged limitation — Krishna's results rule out continuous escape but not intermittent growth. **This is the gap between the partial result and a full proof.**

### 6. Circular Proofs of Boundedness

| Paper | Method | Issue |
|---|---|---|
| Orús-Lacort (2022) | Assumes k → ∞ to invoke geometric limit | Presupposes infinitely many odd steps (non-termination) |
| Trifaro (2025, §4) | "Proves" Conjectures 2.1/2.2 using known values that already reach 1 | Circular — uses the conjecture to prove the conjecture |
| Nishad (2021) | Claims A_m ∩ A_n ≠ ∅ independently | Suspicious — if true it would be significant but appears to assume what it proves |

## Tensions (Not Direct Contradictions)

### Structural vs. Analytic Approaches

- **Trent, Kiemes, Ueoka et al.**: Focus on structural properties of number representations (2-adic, binary, CPR). Argue convergence follows from structural simplification.
- **Trifaro, Orús-Lacort**: Focus on analytic properties of the reformulated sequence, using limits and geometric series. Argue convergence follows from asymptotic behavior.

Neither approach is incompatible — they may be proving the same thing from different angles. But they make different assumptions and have different gaps.

### Formality Level

- **Trent (2026)**: Claims machine-verified Lean 4 proof. If correct, this is categorically stronger than all other papers.
- **All others**: Human-written proofs with unverified gaps.

The community cannot simultaneously accept Trent's proof as verified and maintain "the conjecture is open." This tension will resolve when the Lean 4 proof is audited.

## Summary Table of Gaps

| Paper | Claimed | Gap |
|---|---|---|
| Zhang Yue (2022) | Full proof | Circular inductive step |
| Orús-Lacort (2022) | Full proof | Case 2 assumes non-termination |
| Trent (2026) | Full formal proof | Lean 4 not yet community-audited |
| Chen (2025) | Full proof | Y-relation doesn't force single class |
| Fazeli (2025) | Full proof | Lemma chain unverified |
| Kiemes (2025) | Full proof | Equidistribution unverified |
| Nishad (2021) | Full proof | Circular intersection claim |
| Trifaro (2025) | Full proof | Conjectures 2.1/2.2 proved circularly |
| Krishna (2023) | Partial | Only rules out continuous growth |
| Ueoka et al. (2025) | Full proof | NCO termination unproved rigorously |

## Related

- [[collatz_conjecture]] — overview of all approaches
- [[mathematical_induction]] — why induction fails
- [[reformulated_sequence]] — shared framework of several proofs
- [[cycles_and_loops]] — where Trifaro's approach is strongest
