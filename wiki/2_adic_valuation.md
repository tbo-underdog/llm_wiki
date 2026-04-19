# 2-Adic Valuation

## Summary

The 2-adic valuation v(n) (also written v₂(n) or t(n)) of a positive integer n is the largest power of 2 dividing n — i.e., v(n) = k where 2^k | n but 2^{k+1} ∤ n.

In the [[collatz_map]], v(n) counts exactly how many times you halve an even number before reaching an odd number. It is central to the structure of the Collatz map.

## Formal Definition

v(n) = max{k ∈ ℕ : 2^k divides n}

Examples:
- v(12) = 2 (12 = 4·3)
- v(32) = 5 (32 = 2^5)
- v(7) = 0 (7 is odd)

Every positive integer n has a unique decomposition n = 2^{v(n)} · m where m is odd. This m is sometimes called the "odd part" of n.

## Role in the Collatz Map

When C applies 3n+1 to an odd n, the result 3n+1 is always even. The sequence then halves v(3n+1) times before reaching the next odd number. The total **odd-to-odd step** multiplies by 3/2^{v(3n+1)}.

In the [[reformulated_sequence]]:
- α_i = v(3v_{i-1}+1) counts halvings at step i
- The sum ∑ α_i grows, and the ratio 3^l / 2^{∑α_i} determines whether the sequence grows or shrinks

## Trent's PNBA Framework (2026)

Trent decomposes n = 2^v · B where B is the odd part. He calls:
- v = 2-adic valuation of n
- B = "body"
- τ = B/2^v = "torsion" (a rational number)
- **Noble manifold** = {2^k : k ≥ 0} = numbers with B = 1, i.e., pure powers of 2

Under the Collatz map, if B ≡ 1 mod 4 → immediate return step (restoring step); if B ≡ 3 mod 8 → at most 1 growth step; if B ≡ 7 mod 8 → at most 2 growth steps. See [[noble_manifold]].

## Kiemes' Trailing Bit (2025)

Kiemes defines t(n) as the number of trailing zeros in the binary expansion of n — identical to v(n). His **distance** d(n) = l(n) - t(n) where l(n) is the position of the leading bit. The proof strategy involves showing this distance must eventually decrease. See [[binary_representation]].

## Krishna's b-Parameter (2023)

Krishna uses b to denote the number of halvings in a transformation. His Corollary 1.0:
- b = 1: n_s > n_x (the output is larger — growth step)
- b > 1: n_s < n_x (the output is smaller — shrinkage step)
- Corollary 2.0: r₁(s) = (3/2)r₁(x), meaning growth is at most factor 3/2 per transformation, bounded.

## Related

- [[collatz_map]] — uses v(n) to count halvings
- [[reformulated_sequence]] — odd-only steps parameterized by {α_i}
- [[noble_manifold]] — powers of 2 = {n : v(n) = full n}
- [[binary_representation]] — trailing zeros = v(n)
- [[probabilistic_argument]] — expected value of v(3n+1)
