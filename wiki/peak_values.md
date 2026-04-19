# Peak Values

## Summary

The peak value (also: maximum trajectory value, expansion factor) of a starting integer n is the maximum element attained during its [[hailstone_sequence]] before reaching 1.

## Properties

**Divisibility (Schwob, Shiue, Venkat 2021)**: The most precise structural results from this collection come from Theorems 4–10:
- Every peak value p satisfies **p ≡ 0 (mod 4)** (i.e., 4 divides every peak).
- The odd number u immediately preceding the peak satisfies **u ≡ 1 (mod 4)**.
- These hold because the peak is always reached right after a 3n+1 step from a number u ≡ 1 mod 4, so peak = 3u+1 ≡ 3(1)+1 = 4 ≡ 0 mod 4.

**Expansion factor**: Jackson defines expansion factor as max_{j>0} C^j(k) / k. Graphs (Jackson Figs. 7–9) suggest an exponentially decreasing pattern as k increases but this becomes less pronounced at larger scales.

**Outlier peaks**: Most n reach similar maximum values (Jackson Figs. 4–6) but a small fraction reach dramatically higher maxima. The fraction with outlier peaks increases as n grows.

**n = 27**: Reaches peak 9232. The stopping time (111 steps) and peak (9232) are considered surprisingly large for such a small starting value, illustrating the unpredictability of Collatz dynamics.

## Contradiction / Note

- Schwob et al.'s Theorem 4–10 results are presented as supporting theorems, not a proof of convergence. Knowing peak ≡ 0 mod 4 constrains structure but does not bound the peak's magnitude.

## Related

- [[hailstone_sequence]] — full trajectory
- [[stopping_time]] — length of trajectory
- [[collatz_map]] — the step function
- [[modular_classification]] — mod 4, mod 8 structure
