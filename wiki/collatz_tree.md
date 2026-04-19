# Collatz Tree

## Summary

The Collatz tree (also: inverse Collatz tree, 3n+1 tree) is the tree formed by taking all positive integers as nodes and connecting each n to its predecessor(s) under the [[collatz_map]]. The root is 1 (or the cycle 1→4→2). The [[collatz_conjecture]] is equivalent to: every positive integer is a node in this tree.

## Structure

**Forward direction**: Each integer n has exactly one successor C(n). The sequence is deterministic and forms threads leading to the root.

**Inverse direction**: Each integer n may have multiple predecessors:
1. Always: 2n (even predecessor — halving step going backward)
2. Sometimes: (n-1)/3 if n ≡ 1 mod 3 and (n-1)/3 is odd and positive (odd predecessor — 3x+1 step going backward)

So every node has 1 or 2 predecessors, making the inverse Collatz map a **binary tree**.

## Algorithms (Schwob, Shiue, Venkat 2021)

Three algorithms are provided:
1. **Iteration analysis**: Generate the Collatz sequence forward from n.
2. **Peak analysis**: Find the peak value in the trajectory.
3. **Inverse binary tree generation**: Construct the inverse tree backwards from 1, generating all integers that eventually reach 1.

## Branching Numbers

**Chen (2025)** identifies **branching numbers** as odd multiples of 3: numbers of the form 3(2k+1). In the inverse tree:
- Regular odd n has two predecessors: 2n and (n-1)/3 (when valid).
- Branching numbers are terminal nodes in the inverse tree — they have no odd predecessor because (3(2k+1)-1)/3 = (6k+2)/3 is not an integer.

See [[branching_numbers]].

## Same-Root Concept (Chen 2025)

Chen defines a "Y relation": two numbers m and n have the **same root** (are Y-related) if their Collatz sequences share a common element (the point where their trajectories merge). Since the tree has one root (1), this eventually holds for all pairs if the conjecture is true.

Chen classifies:
- **Single transformation path**: direct ancestor-descendant relationship
- **Composite transformation path**: sequences merge at an intermediate node

See [[same_root]].

## Set-Theoretic View (Nishad T M 2021)

Nishad defines A_n = set of all values in the hailstone sequence starting from n. Then:
- A_m ∩ A_n ≠ ∅ for all m ≠ n (claimed proof — independent of the conjecture)
- The sets form a partial order under inclusion
- ∩ A_n = A_2 ⊃ A_0 = {1}
- A_5 is minimum element for odd-start sequences

This reformulates the conjecture as: all A_n contain 1, or equivalently, 1 ∈ ∩A_n.

## Contradiction / Note

- Nishad's claim that A_m ∩ A_n ≠ ∅ for all m ≠ n (independent of the conjecture) is suspicious — if true, it would be a significant partial result. The proof in that paper has not been independently verified.
- Schwob et al.'s inverse tree algorithm is well-defined but generating the full tree does not prove all integers appear.

## Related

- [[collatz_map]] — defines each directed edge
- [[hailstone_sequence]] — one path from leaf to root
- [[branching_numbers]] — terminal nodes in the tree
- [[same_root]] — Chen's intersection concept
- [[collatz_conjecture]] — equivalent to: tree contains all positive integers
