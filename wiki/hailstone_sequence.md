# Hailstone Sequence

## Summary

The hailstone sequence (also: orbit, trajectory, Collatz sequence, Syracuse sequence) for a starting integer n is the sequence obtained by repeatedly applying the [[collatz_map]]: n, C(n), C²(n), C³(n), … until reaching 1.

The name "hailstone" comes from the sequence's behavior: values rise and fall erratically like hailstones in a thunderstorm, eventually falling to the ground (1).

## Examples

- n = 27: sequence peaks at **9232** after 77 steps, reaches 1 after 111 steps.
- n = 42: trajectory shape shows one sharp peak then descent (Jackson Fig. 10).
- n = 103: trajectory has multiple peaks, reaches ~9000 (Jackson Fig. 11).
- n = 2^j: trajectory descends immediately: 2^{j-1}, 2^{j-2}, …, 2, 1.
- n = 75: 226, 113, 340, 170, 85, 256, 128, 64, 32, 16, 8, 4, 2, 1.

## Key Properties

**Terminal cycle**: Under the conjecture, every hailstone sequence eventually enters the cycle 1 → 4 → 2 → 1 (repeating). The reformulated odd-only version [[reformulated_sequence]] has terminal cycle {1}.

**Set-theoretic view (Nishad T M)**: Define A_n = set of all terms appearing in the hailstone sequence starting at n. Then:
- A_m ∩ A_n ≠ ∅ for all m ≠ n (proven in that paper).
- ∩_{all n} A_n = A_2 ⊃ A_0 = {1}.
- A_5 is minimum element among odd-number hailstone sets.

**Modular behavior mod m (Jackson)**: Reducing each term mod m produces a chaotic residue sequence. For m = 3, special structure exists — numbers of the form 35·2^{2k+1} produce k+6 repetitions of (1,2) mod 3.

## Contradictions / Notes

- Papers differ on whether the orbit of n = 27 is typical. It has unusually large stopping time and peak relative to its magnitude — often cited as evidence of difficulty.
- The set-theoretic proof by Nishad that A_m ∩ A_n ≠ ∅ is not independently verified; the argument may be circular.

## Related

- [[collatz_map]] — the function defining each step
- [[stopping_time]] — length of the sequence to 1
- [[peak_values]] — maximum value in the sequence
- [[collatz_tree]] — all sequences simultaneously as an inverse tree
- [[collatz_conjecture]] — the claim all sequences reach 1
