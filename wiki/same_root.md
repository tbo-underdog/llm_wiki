# Same Root (Y Relation)

## Summary

The "same root" concept (Y relation) is introduced by Chao Chen (2025) in "Proof of the Collatz Conjecture." Two positive integers m and n have the **same root** if their [[hailstone_sequence]]s share at least one common element — i.e., if they eventually merge into the same trajectory in the [[collatz_tree]].

## Definition (Chen 2025)

**Y relation**: m Y n (read "m and n have the same root") if and only if there exists a positive integer p such that p appears in both the Collatz sequence starting from m and the Collatz sequence starting from n.

Since the Collatz tree is a tree (every node has exactly one forward successor), once two sequences share a node they share all subsequent nodes. So if m Y n, the sequences merge and follow the same path to 1 thereafter.

## Properties

1. **Reflexivity**: Every n has the same root as itself (trivially).
2. **Symmetry**: If m Y n then n Y m.
3. **Transitivity**: If m Y n and n Y p, then m Y p (all three sequences merge at some common node).
4. **Equivalence classes**: Y is an equivalence relation partitioning all positive integers.

Under the [[collatz_conjecture]], all positive integers form a **single equivalence class** (since all sequences eventually reach 1, every pair of sequences merges at 1 at the latest).

## Transformation Path Types

Chen classifies the "transformation path" from one number to its root descendant:
- **Single transformation path**: m is a direct ancestor of n (m appears in the sequence starting from n, or vice versa).
- **Composite transformation path**: sequences from m and n merge at some intermediate ancestor p that is neither m nor n.

## Branching Numbers Role

[[Branching_numbers]] (odd multiples of 3) are terminal nodes in the inverse tree — they can only be reached via the even branch. This constrains which numbers can be on the same "composite path" and allows Chen to enumerate possible path types.

## General Term Formula

Chen derives a matrix formula for the general terms of interrelated same-root sequences, tracking how two sequences diverge in the inverse tree and when they must eventually meet.

## Connection to Other Papers

- **Nishad (2021)**: The set-theoretic approach (A_n = set of terms in sequence n) is equivalent: m Y n iff A_m ∩ A_n ≠ ∅. Nishad claims to prove this intersection is always non-empty (independent of the conjecture), which would make Y a universal equivalence relation even without proving all sequences reach 1.

## Contradiction / Note

- Chen's claimed proof using Y-relation has not been independently verified.
- The key step — showing all equivalence classes under Y must be a single class — requires establishing universal connectivity of the Collatz tree, which is essentially the conjecture.

## Related

- [[collatz_tree]] — the tree structure in which Y-related sequences merge
- [[branching_numbers]] — leaf nodes constraining same-root paths
- [[hailstone_sequence]] — the sequence defining Y membership
- [[collatz_conjecture]] — equivalent to: Y has one equivalence class
