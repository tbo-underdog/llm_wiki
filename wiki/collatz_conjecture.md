# Collatz Conjecture

## Summary

The Collatz Conjecture (also called the 3n+1 problem, Syracuse problem, Hasse's algorithm, Kakutani's conjecture, or Ulam's conjecture) states: for any positive integer n, repeatedly applying the rule n → n/2 (if n even) or n → 3n+1 (if n odd) eventually reaches 1.

Proposed by Lothar Collatz circa 1937. Shared at the 1950 International Congress of Mathematics. Still unproven as of 2025.

## Explanation

The conjecture has three mutually exclusive outcomes for any starting integer:
1. The sequence reaches 1 (conjectured universal).
2. The sequence enters a cycle other than 1→4→2→1.
3. The sequence diverges to infinity.

Computational verification rules out outcomes 2 and 3 for all n up to approximately 2^68 (Oliveira e Silva, 2008). Van Bendegem (2005) cites 3.24×10^17; Jackson (2015) cites 2^58. The conjecture remains unproven for all integers.

Notable commentary:
- **Paul Erdős**: "Mathematics is not yet ready for such problems."
- **Jeffrey Lagarias** (2010): "an extraordinarily difficult problem, completely out of reach of present-day mathematics."
- **Richard Guy**: "Don't try to solve these problems!"

## Key Formulations

**Standard (Collatz map):** See [[collatz_map]]

**Odd-only (Syracuse map):** Skip even steps — apply (3n+1)/2^v where v is the 2-adic valuation. Sequence stays in odd integers. See [[reformulated_sequence]].

**Cycle criterion:** The conjecture is equivalent to: the only positive integer cycle of the Collatz map is {1, 4, 2}. Trifaro (2025) and Krishna (2023) both prove no non-trivial cycles exist (with caveats — see [[cycles_and_loops]]).

## Proof Approaches in This Collection

| Paper | Author | Strategy | Verdict |
|---|---|---|---|
| JMPES 2022 | Zhang Yue | Mathematical induction | Flawed — circular inductive step |
| MDPI Math 2022 | Orús-Lacort & Jouis | Complete induction + limits | Case 2 requires unproven limit |
| Hindawi 2021 | Schwob, Shiue, Venkat | Supporting theorems only | Not a proof claim |
| Logic & Log. Phil. 2005 | Van Bendegem | Philosophical analysis | Explains why induction fails |
| HIGHTISTIC 2026 | Trent | 2-adic / noble manifold | Claims Lean 4 formal proof |
| Acad. J. Math. Sci. 2025 | Chao Chen | Same-root / tree | Claimed proof |
| Sohag J. Math. 2025 | Fazeli | Number theory mod 4 | Claimed proof |
| arXiv 2025 | Kiemes | Binary bit-race | Claimed proof |
| IJMTT 2021 | Nishad T M | Set theory ∩ | Claimed proof |
| arXiv 2023 | Gaurav R. Krishna | r_b sequences / mod analysis | Partial — rules out infinity + loops |
| arXiv 2025 | Fabrice Trifaro | Exponent sums + cycles | Claimed proof (circular conjecture proof) |
| GSU Thesis 2015 | Micah Jackson | Mod m explorations | Not a proof |
| July 2025 | Ueoka, Hyuga, Yamadori | Collatz Phase Representation | Claimed proof |

## Contradictions Between Papers

- **Verification bound**: Van Bendegem (2005) states 3.24×10^17; Jackson (2015) states 2^58 ≈ 2.88×10^17; Krishna (2023) states 2^68. These reflect different dates of writing.
- **Provability outlook**: Van Bendegem explicitly says "forget about mathematical induction." Zhang Yue, Orús-Lacort, and others use induction anyway.
- **"Proof" claims**: Multiple papers (Chen, Fazeli, Kiemes, Trifaro, Ueoka et al.) claim proof. None has been accepted by the mainstream mathematical community. Each has flaws or unverified steps.

## Related

- [[collatz_map]] — the formal function definition
- [[hailstone_sequence]] — trajectory / orbit
- [[stopping_time]] — iterations to reach 1
- [[peak_values]] — maximum in a trajectory
- [[mathematical_induction]] — induction-based attempts
- [[probabilistic_argument]] — heuristic 3/4 < 1
- [[2_adic_valuation]] — 2-adic structure
- [[collatz_tree]] — inverse tree structure
- [[modular_classification]] — mod 4, 8, 9 analysis
- [[binary_representation]] — bit-race perspective
- [[noble_manifold]] — Trent's framework
- [[collatz_phase_representation]] — Ueoka et al. framework
- [[same_root]] — Chen's intersection concept
- [[branching_numbers]] — odd multiples of 3
- [[reformulated_sequence]] — odd-only Syracuse map
