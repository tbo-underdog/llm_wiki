# Stopping Time

## Summary

The stopping time (also: total stopping time, iteration count) of a positive integer n is the number of steps required for the [[hailstone_sequence]] starting at n to first reach 1. Equivalently it is the smallest k such that C^k(n) = 1.

## Properties

**Erratic distribution**: As seen in Jackson (2015) Figures 1–3, stopping times appear erratic and non-monotone with no obvious pattern up to n = 10,000.

**Two bands**: The stopping time scatter plots (Jackson Figs. 1–3) show two distinct clusters of trajectories that merge into a large periodic-looking distribution, though this does not constitute a proof.

**Known results**:
- Terras showed almost all values of n eventually iterate to a value less than n.
- Krasikov and Lagarias showed for large x, at least x^0.84 initial values between 1 and x reach 1.
- Tao (2020, not in this collection) showed almost all orbits attain almost bounded values.

**Mersenne prime connection (Jackson)**: Ohira and Watanabe showed a strong correlation between the stopping time of the i-th Mersenne prime M_i and its index i.

## Reformulated Stopping Time

In the Syracuse/odd-only formulation ([[reformulated_sequence]]), stopping time counts only odd-to-odd steps. In Trifaro's notation, the sequence {v_l} becomes stationary (v_l = 1) from some rank l onward.

In Orús-Lacort & Jouis, stopping time corresponds to the total number of r₁ + r₂ + … + r_k halvings in the general formula for x_n.

## Related

- [[collatz_map]] — defines each step
- [[hailstone_sequence]] — the full trajectory
- [[peak_values]] — maximum value during trajectory
- [[probabilistic_argument]] — average behavior of stopping times
- [[collatz_conjecture]] — claim that stopping time is always finite
