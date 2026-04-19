# Mathematical Induction (Collatz Proof Attempts)

## Summary

Mathematical induction is the most commonly attempted proof strategy for the [[collatz_conjecture]] among amateur and semi-professional authors. All known induction-based attempts have critical flaws, and Van Bendegem (2005) explicitly warns the problem "does well to forget about mathematical induction."

## Why Induction Is Tempting

The conjecture is a universal statement over all positive integers ("for all n, …"), which is exactly the form induction proves. The structure — every even number reduces, every odd number grows then reduces — suggests an inductive case structure.

## Why Induction Fails

**The core obstacle** (Van Bendegem 2005): To prove a Collatz sequence reaches 1, you need to control the entire orbit, not just the next step. An induction step that says "if n works, then n+1 works" fails because the orbit of n+1 does not simply extend the orbit of n — they are largely unrelated trajectories.

**Standard induction gap**: You cannot induct on the value of n because 3n+1 > n for odd n, so the orbit leaves the inductive hypothesis's range.

**Strong/complete induction gap**: Even assuming all k < n reach 1, showing n reaches some k < n requires already knowing the orbit eventually descends, which is what we're trying to prove.

## Specific Papers and Their Flaws

### Zhang Yue (2022) — JMPES 3(2):67-68
**Strategy**: Claims proof by mathematical induction. Key argument: if k is odd, then 3k+1 = (k+1) + 2k, so 3k+1 is even, and halving will eventually yield something ≤ k.

**Flaw**: The inductive step assumes that (k+1) + 2k eventually reduces to reach k — but this is essentially the conjecture itself. The step that "halving will eventually yield something ≤ k" cannot be established without proving convergence. The argument is circular.

### Orús-Lacort & Jouis (2022) — MDPI Mathematics 10:1972
**Strategy**: Complete induction with an explicit general term formula:

x_{r1+r2+...+rk+k} = (3^k·n + 3^{k-1} + 3^{k-2}·2^{r1} + …) / 2^{r1+…+rk}

**Case 1** (next step is even, m+1 is even): Proved cleanly and correctly. No issues.

**Case 2** (next step is odd): Requires showing (3/4)^k → 0 as k → ∞. This limit holds, but invoking k → ∞ implicitly assumes the sequence has infinitely many odd steps — which presupposes the sequence never terminates, essentially assuming it diverges in order to prove it converges. The argument is incomplete/circular.

### Fazeli (2025) — Sohag J. Math 12(1):1-8
**Strategy**: 13 lemmas tracking numbers through groups 4k, 4k+1, 4k+2, 4k+3 and powers of 2.

**Status**: Claimed proof. Key insight that all numbers trace back to powers of 2 is valid as a heuristic but the chain of 13 lemmas has not been independently verified.

## Key Theorem (Van Bendegem)

The probabilistic argument provides the clearest heuristic for why convergence should hold: the average growth factor per odd-to-odd step is:
(3/2)^{1/2} · (3/4)^{1/4} · (3/8)^{1/8} · … = 3/4 < 1

This means sequences should shrink on average. But this is a **heuristic**, not a proof, because "on average" does not rule out exceptional sequences that always hit the worst case. See [[probabilistic_argument]].

## Contradiction

Van Bendegem (2005) and the papers using induction (Zhang, Orús-Lacort) are in direct tension: one says forget induction, others attempt it anyway. All induction attempts in this collection fail.

## Related

- [[collatz_conjecture]] — the statement to be proved
- [[probabilistic_argument]] — heuristic support
- [[reformulated_sequence]] — reduces problem to odd-only steps
- [[modular_classification]] — alternative structural approach
