# Modular Classification

## Summary

Modular classification organizes integers by their residues mod m (for various m = 2, 4, 8, 9, 27, etc.) to understand the structure of [[collatz_map]] orbits. Several papers in this collection exploit modular arithmetic as a key tool.

## Classification mod 4

The most fundamental split beyond odd/even:

- **4k (≡ 0 mod 4)**: even, halve twice to reach k.
- **4k+1 (≡ 1 mod 4)**: odd. Schwob et al. Theorem 3: numbers of the form 4k+1 reach a number < themselves within 3 steps.
- **4k+2 (≡ 2 mod 4)**: even, halve once to get 2k+1 (odd).
- **4k+3 (≡ 3 mod 4)**: odd.

**Peak structure** (Schwob et al.): If p is a peak value in a [[hailstone_sequence]], then p ≡ 0 mod 4, and the odd number u immediately before the peak satisfies u ≡ 1 mod 4.

**Fazeli (2025)**: Classifies all numbers as 4k, 4k+1, 4k+2, 4k+3 and proves:
- 4k+1 → 6k+2 (next value in sequence)
- 4k+3 → 6k+5 (next value)
- 13 lemmas track subsequent steps

## Classification mod 8

Further refinement for odd numbers:
- **8k+1**: odd, ≡ 1 mod 8
- **8k+3**: odd, ≡ 3 mod 8 (Trent: B ≡ 3 mod 8 → at most 1 growth step before restoring)
- **8k+5**: odd, ≡ 5 mod 8
- **8k+7**: odd, ≡ 7 mod 8 (Trent: B ≡ 7 mod 8 → at most 2 growth steps)

## Classification mod 3 and mod 9

**Krishna (2023)** establishes deep mod 3 structure:
- **Corollary 3.0**: The output of any transformation n_s ≢ 0 mod 3 (outputs are never divisible by 3).
- **Theorem 3.0**: If n_s ≡ 2 mod 3 then b (halvings) is odd; if n_s ≡ 1 mod 3 then b is even. The parity of the halving count determines the residue class of the output.
- **Corollary 5.0**: The sequence of n_x mod 3 is always cyclic: 0 → 1 → 2 → 0 → 1 → 2 → …
- **Theorem 5.0**: n_x mod 9 is well-distributed — each residue class mod 9 (excluding multiples of 3) appears with equal frequency 1/9 of the odd universe.

**Chen (2025)**: Branching numbers (odd multiples of 3) play a special role as terminal nodes in the [[collatz_tree]]. See [[branching_numbers]].

## Classification mod m (Jackson 2015)

Jackson studies Collatz sequences **reduced mod m** (computing each term mod m before the next step). Key findings:
- Reducing mod m produces chaotic-appearing sequences even though the original is deterministic.
- **Result 1**: Conditions for 4, 2, 1 to appear in reduced trajectories before the actual sequence reaches it.
- **Result 2**: Starting from 2^{3k} reduced mod 7 immediately gives repeating 4, 2, 1.
- **Theorem 1**: If a_i is even and a_i ≡ a_{i+1} mod m, then a_i ≡ 0 mod m.
- **Theorem 2**: If a_i is odd, a_i ≡ a_{i+1} mod m iff m is odd and a_i ≡ -2^{-1} mod m.
- **Special case mod 3**: Numbers 35·2^{2k+1} produce k+6 pairs of residues (1,2) mod 3 followed by infinite repetitions.

## Classification mod 27

Krishna (2023) Table 2.0 classifies all residues mod 9 and mod 27, establishing that every residue class appears. This supports Theorem 5.0 (equidistribution mod 9).

## Contradiction / Note

- Fazeli (Sohag 2025) and Krishna (2023) both use mod 4 classification but reach different levels of completeness. Fazeli claims a full proof via 13 lemmas; Krishna achieves distribution results but not full convergence.
- Jackson's mod m work is explicitly exploratory and does not claim proof.

## Related

- [[collatz_map]] — the map whose residues are studied
- [[peak_values]] — peaks ≡ 0 mod 4
- [[branching_numbers]] — odd multiples of 3
- [[2_adic_valuation]] — determines halving count
- [[noble_manifold]] — powers of 2 in mod context
- [[collatz_conjecture]] — main conjecture
