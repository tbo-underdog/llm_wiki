# Branching Numbers

## Summary

Branching numbers are **odd multiples of 3** — numbers of the form 3(2k+1) = 3, 9, 15, 21, 27, … They are identified by Chen (2025) as terminal/leaf nodes in the [[collatz_tree]]. They have no odd predecessor under the inverse Collatz map.

## Definition and Role (Chen 2025)

In the inverse [[collatz_map]], a node n has an odd predecessor if and only if (n-1)/3 is a positive odd integer. This requires:
- n ≡ 1 mod 3 (so that n-1 is divisible by 3)
- (n-1)/3 is odd

If n ≡ 0 mod 3 (i.e., n is divisible by 3), then n has **no odd predecessor**. All entries into n in the inverse tree come only via the even branch (2n). Hence numbers divisible by 3 have branching factor 1 (only one predecessor type) rather than 2.

Chen calls these **branching numbers** because in his paper they represent a "branch termination" in the transformation tree — sequences cannot continue backward through 3 via the 3n+1 rule.

Note: Powers of 2 (2, 4, 8, 16, ...) also have no odd predecessor (they enter only via 2n going backward), but they are handled separately via the [[noble_manifold]] concept.

## Relationship to mod 3 Structure

**Krishna (2023)** independently establishes that the **output** n_s of any odd transformation satisfies n_s ≢ 0 mod 3 (Corollary 3.0). This means no Collatz step ever lands on a multiple of 3 from an odd starting point. Combined with the inverse tree view, branching numbers (multiples of 3) can only be reached via the even branch (dividing an even multiple of 3 by 2).

## Implications

1. **Tree structure**: Every odd multiple of 3 is a "dead end" in the inverse tree — you cannot trace a purely-odd path backward through them.
2. **Factorization**: This limits which numbers can be ancestors in the odd-step tree, simplifying the structure of the conjecture.
3. **Chen's proof strategy**: He classifies all numbers by their relationship to branching numbers to establish the [[same_root]] property.

## Contradiction / Note

- Chen uses "branching number" in a specific technical sense. Other sources (notably the general graph theory literature) use "branching" differently.
- The role of odd multiples of 3 in the Collatz tree is well-established (not controversial), but Chen's specific use in a claimed proof remains unverified.

## Related

- [[collatz_tree]] — tree structure where branching numbers are leaf nodes
- [[same_root]] — Chen's concept depending on tree structure
- [[modular_classification]] — mod 3 analysis
- [[collatz_map]] — the function defining the tree edges
- [[noble_manifold]] — powers of 2 as the target attractor
