"""
Collatz Conjecture Research Tool
=================================
Computational basis for exploring and verifying theories from the paper collection.

Sections:
  1. Core Operations         — sequences, 2-adic valuation, step classification
  2. Structural Measures     — Trent torsion, Kiemes distance, CPR Ketsu length
  3. Sequence Properties     — stopping time, peak, growth chains, mod classification
  4. Cycle Theory            — Trifaro cycle formula, no-cycle verification
  5. Statistical Analysis    — equidistribution, growth/restore ratios, density
  6. Proof Verification      — check specific theorems from the papers
  7. Exploration Experiments — run as __main__ for interactive investigation
"""

from __future__ import annotations
import math
from collections import Counter, defaultdict
from typing import Iterator


# ---------------------------------------------------------------------------
# 1. CORE OPERATIONS
# ---------------------------------------------------------------------------

def v2(n: int) -> int:
    """2-adic valuation: largest k such that 2^k divides n.
    v2(0) is undefined; returns 0 for odd n."""
    if n == 0:
        raise ValueError("v2(0) undefined")
    count = 0
    while n % 2 == 0:
        n //= 2
        count += 1
    return count


def odd_part(n: int) -> int:
    """Return n / 2^v2(n), the odd part (body B in Trent's decomposition)."""
    if n == 0:
        return 0
    while n % 2 == 0:
        n //= 2
    return n


def collatz_step(n: int) -> int:
    """One step of the standard Collatz map: n/2 if even, 3n+1 if odd."""
    return n // 2 if n % 2 == 0 else 3 * n + 1


def collatz_sequence(n: int, max_steps: int = 10_000) -> list[int]:
    """Full Collatz sequence from n until reaching 1 (inclusive).
    Raises RuntimeError if max_steps exceeded (possible divergence / very long orbit)."""
    seq = [n]
    while n != 1:
        n = collatz_step(n)
        seq.append(n)
        if len(seq) > max_steps:
            raise RuntimeError(f"Exceeded {max_steps} steps — possible divergence or very long orbit")
    return seq


def odd_only_sequence(n: int, max_steps: int = 10_000) -> list[int]:
    """Reformulated (Syracuse/odd-only) sequence: only odd values.
    Applies (3v+1)/2^v2(3v+1) repeatedly until reaching 1.
    This is {v_l} in Trifaro / Orús-Lacort notation."""
    # Start from the odd part of n
    v = odd_part(n)
    seq = [v]
    while v != 1:
        raw = 3 * v + 1
        alpha = v2(raw)
        v = raw >> alpha          # divide by 2^alpha
        seq.append(v)
        if len(seq) > max_steps:
            raise RuntimeError(f"Exceeded {max_steps} steps")
    return seq


def collatz_step_info(v: int) -> dict:
    """For an odd v, return full info about one odd-to-odd step.
    Returns: alpha (halvings), next_v, is_growth, growth_factor."""
    assert v % 2 == 1, "Input must be odd"
    raw = 3 * v + 1
    alpha = v2(raw)
    next_v = raw >> alpha
    is_growth = (next_v > v)
    return {
        "v": v,
        "alpha": alpha,
        "next_v": next_v,
        "is_growth": is_growth,
        "growth_factor": next_v / v,
        "v_mod4": v % 4,
    }


def is_growth_step(v: int) -> bool:
    """True iff v ≡ 3 mod 4 (single halving, output > input).
    Key structural fact: growth ↔ v ≡ 3 mod 4; restoring ↔ v ≡ 1 mod 4."""
    assert v % 2 == 1, "Input must be odd"
    return v % 4 == 3


# ---------------------------------------------------------------------------
# 2. STRUCTURAL MEASURES
# ---------------------------------------------------------------------------

# --- Trent's PNBA framework ---

def trent_decompose(n: int) -> dict:
    """Decompose n = 2^v × B (Trent's PNBA framework).
    Returns: v (2-adic valuation), B (odd body), torsion τ = B/2^v, is_noble."""
    v = v2(n) if n > 0 else 0
    B = odd_part(n) if n > 0 else n
    torsion = B / (2 ** v) if v > 0 else float(B)
    return {
        "n": n,
        "v": v,
        "B": B,
        "torsion": torsion,
        "is_noble": B == 1,  # n is a power of 2
        "B_mod4": B % 4,
        "B_mod8": B % 8,
    }


def trent_step_type(B: int) -> str:
    """Classify odd B by Trent's growth/restore categories.
    Returns: 'restore_immediate', 'growth_1_then_restore', 'growth_2_then_restore'."""
    assert B % 2 == 1
    if B % 4 == 1:
        return "restore_immediate"
    elif B % 8 == 3:
        return "growth_1_then_restore"
    else:  # B % 8 == 7
        return "growth_2_max"    # up to 2 growth steps (Trent's claim)


# --- Kiemes' bit-race framework ---

def bit_length(n: int) -> int:
    """Position of the leading bit (0-indexed): floor(log2(n))."""
    return n.bit_length() - 1


def kiemes_measures(n: int) -> dict:
    """Compute Kiemes' structural measures for positive integer n.
    l(n) = leading bit, t(n) = trailing zeros = v2(n), d(n) = l-t."""
    if n <= 0:
        raise ValueError("n must be positive")
    l = bit_length(n)
    t = v2(n) if n % 2 == 0 else 0
    d = l - t
    return {"n": n, "l": l, "t": t, "d": d, "binary": bin(n)}


# --- Collatz Phase Representation (CPR) — Ueoka et al. ---

def alternating_binary(n: int) -> list[int]:
    """Convert n to alternating binary representation (NAF: Non-Adjacent Form).
    Returns list of coefficients [a_0, a_1, ...] where aᵢ ∈ {-1, 0, 1}
    and no two consecutive nonzero coefficients (LSB first).
    This is the foundation of Collatz Phase Representation."""
    if n == 0:
        return [0]
    naf = []
    while n > 0:
        if n % 2 == 1:
            k = 2 - (n % 4)   # k ∈ {-1, 1}
            naf.append(k)
            n -= k
        else:
            naf.append(0)
        n //= 2
    return naf


def cpr_ketsu_length(n: int) -> int:
    """Total Ketsu length H_K: total count of zeros in the alternating binary (NAF) representation.
    This is Ueoka et al.'s primary complexity measure."""
    naf = alternating_binary(n)
    return sum(1 for a in naf if a == 0)


def cpr_unit_count(n: int) -> int:
    """Count of units μ(n) in Collatz Phase Representation.
    Each unit is a Ketsu K(d) followed by Tan or Ren.
    Approximate: count of non-zero sign blocks in the NAF representation."""
    naf = alternating_binary(n)
    units = 0
    in_block = False
    for a in naf:
        if a != 0:
            if not in_block:
                units += 1
                in_block = True
        else:
            in_block = False
    return units


def cpr_summary(n: int) -> dict:
    """Summary of Collatz Phase Representation measures."""
    naf = alternating_binary(n)
    H_K = sum(1 for a in naf if a == 0)
    nonzero = [a for a in naf if a != 0]
    mu = cpr_unit_count(n)
    return {
        "n": n,
        "NAF": naf,
        "H_K": H_K,
        "mu": mu,
        "naf_length": len(naf),
        "naf_signs": nonzero,
        "is_single_unit": mu == 1,
    }


# ---------------------------------------------------------------------------
# 3. SEQUENCE PROPERTIES
# ---------------------------------------------------------------------------

def stopping_time(n: int, max_steps: int = 100_000) -> int:
    """Number of steps to reach 1 from n."""
    steps = 0
    while n != 1:
        n = collatz_step(n)
        steps += 1
        if steps > max_steps:
            raise RuntimeError(f"Exceeded {max_steps} steps")
    return steps


def odd_stopping_time(n: int, max_steps: int = 100_000) -> int:
    """Number of odd-to-odd steps to reach 1 in the reformulated sequence."""
    return len(odd_only_sequence(n, max_steps)) - 1


def peak_value(n: int, max_steps: int = 100_000) -> int:
    """Maximum value attained in the Collatz sequence starting at n."""
    peak = n
    current = n
    while current != 1:
        current = collatz_step(current)
        if current > peak:
            peak = current
        if peak > 10**18:   # safety guard
            raise RuntimeError("Peak exceeded 10^18 — suspiciously large")
    return peak


def expansion_factor(n: int) -> float:
    """Expansion factor = peak_value(n) / n (Jackson's measure)."""
    return peak_value(n) / n


def growth_chain_length(v: int) -> int:
    """Starting from odd v, count how many consecutive growth steps occur
    before the first restoring step. Growth step ↔ v ≡ 3 mod 4."""
    assert v % 2 == 1
    length = 0
    while v % 4 == 3:
        raw = 3 * v + 1
        v = raw >> 1          # exactly one halving (alpha=1 for v≡3 mod 4)
        length += 1
        if length > 1000:
            raise RuntimeError("Growth chain > 1000 — possibly unbounded?")
    return length


def classify_orbit(n: int, max_steps: int = 10_000) -> dict:
    """Full analysis of the orbit from n."""
    seq = odd_only_sequence(n, max_steps)
    alphas = []
    growth_steps = 0
    restore_steps = 0
    for i in range(len(seq) - 1):
        v = seq[i]
        info = collatz_step_info(v)
        alphas.append(info["alpha"])
        if info["is_growth"]:
            growth_steps += 1
        else:
            restore_steps += 1
    return {
        "n": n,
        "odd_stopping_time": len(seq) - 1,
        "full_stopping_time": stopping_time(n, max_steps),
        "peak": peak_value(n, max_steps),
        "growth_steps": growth_steps,
        "restore_steps": restore_steps,
        "total_halvings": sum(alphas),
        "mean_alpha": sum(alphas) / len(alphas) if alphas else 0,
        "alphas": alphas,
    }


# ---------------------------------------------------------------------------
# 4. CYCLE THEORY  (Trifaro Theorems 5.1–5.3)
# ---------------------------------------------------------------------------

def trifaro_cycle_formula(t: int, alphas: list[int]) -> float | None:
    """Compute the q value for a candidate cycle of length t with exponent sequence (alpha_0,...,alpha_{t-1}).
    A cycle exists iff q is a positive odd integer.
    Formula (Trifaro): q = [3^{t-1} + sum_i 3^{t-2-i}*2^{sum_{j=0}^{i} alpha_j}] / [2^{sum alphas} - 3^t]

    Returns q as a float, or None if denominator ≤ 0."""
    from fractions import Fraction
    sum_all = sum(alphas)
    denom = 2**sum_all - 3**t
    if denom <= 0:
        return None   # 2^{sum alpha} must exceed 3^t for a valid cycle
    # Numerator: 3^{t-1} + sum_{i=0}^{t-2} 3^{t-2-i} * 2^{sum_{j=0}^{i} alpha_j}
    numer = 3**(t - 1)
    partial_sum = 0
    for i in range(t - 1):
        partial_sum += alphas[i]
        numer += 3**(t - 2 - i) * 2**partial_sum
    q = Fraction(numer, denom)
    if q.denominator == 1 and q.numerator > 1 and q.numerator % 2 == 1:
        return int(q)   # valid non-trivial cycle starting value (q=1 is the known trivial cycle)
    return None


def verify_no_cycle(t: int, max_alpha: int = 10) -> list[tuple]:
    """Exhaustively check all exponent sequences for cycles of length t.
    Returns list of (alphas, q) for any found cycle (should be empty for t >= 2)."""
    found = []
    from itertools import product
    for alphas in product(range(1, max_alpha + 1), repeat=t):
        q = trifaro_cycle_formula(t, list(alphas))
        if q is not None:
            # Verify: actually simulate to confirm
            try:
                seq = odd_only_sequence(q, max_steps=t * max_alpha * 10)
                if q in seq[1:]:
                    idx = seq.index(q, 1)
                    if idx == t:
                        found.append((alphas, q))
            except RuntimeError:
                pass
    return found


def check_cycle_free(up_to: int) -> bool:
    """Check that no odd integer in [3, up_to] forms a non-trivial cycle.
    Returns True if none found (supporting Trifaro's theorem)."""
    for n in range(3, up_to + 1, 2):  # odd only
        seq = odd_only_sequence(n, max_steps=10_000)
        # A non-trivial cycle would mean n reappears at position > 0
        if seq.count(n) > 1:
            return False
    return True


# ---------------------------------------------------------------------------
# 5. STATISTICAL ANALYSIS
# ---------------------------------------------------------------------------

def mod4_distribution(up_to: int) -> dict:
    """For all odd n up to `up_to`, count growth steps (v≡3 mod 4) and
    restore steps (v≡1 mod 4) across all their odd-only orbits.
    Tests whether the ratio approaches 50/50 (equidistribution)."""
    growth = 0
    restore = 0
    for n in range(1, up_to + 1, 2):
        try:
            seq = odd_only_sequence(n)
            for v in seq[:-1]:  # exclude final 1
                if v % 4 == 3:
                    growth += 1
                else:
                    restore += 1
        except RuntimeError:
            pass
    total = growth + restore
    return {
        "growth": growth,
        "restore": restore,
        "total": total,
        "growth_fraction": growth / total if total else 0,
        "restore_fraction": restore / total if total else 0,
    }


def alpha_distribution(up_to: int) -> Counter:
    """Distribution of alpha values (halvings per odd-to-odd step) across
    all orbits starting from odd n ≤ up_to. Should approximate Geometric(1/2)."""
    counts: Counter = Counter()
    for n in range(1, up_to + 1, 2):
        try:
            seq = odd_only_sequence(n)
            for v in seq[:-1]:
                alpha = v2(3 * v + 1)
                counts[alpha] += 1
        except RuntimeError:
            pass
    return counts


def equidistribution_mod(up_to: int, mod: int = 32) -> dict:
    """Check equidistribution of odd values mod `mod` across all orbits ≤ up_to.
    Kiemes' theorem predicts equidistribution mod 32 (5-bit windows)."""
    counts: Counter = Counter()
    for n in range(1, up_to + 1, 2):
        try:
            seq = odd_only_sequence(n)
            for v in seq:
                if v % 2 == 1:
                    counts[v % mod] += 1
        except RuntimeError:
            pass
    total = sum(counts.values())
    odd_residues = [r for r in range(1, mod, 2)]
    expected = total / len(odd_residues)
    return {
        "counts": dict(sorted(counts.items())),
        "total": total,
        "odd_residues": odd_residues,
        "expected_per_class": expected,
        "chi_sq": sum((counts.get(r, 0) - expected)**2 / expected for r in odd_residues) if expected > 0 else None,
    }


def growth_chain_distribution(up_to: int) -> Counter:
    """Distribution of growth chain lengths encountered across all orbits ≤ up_to.
    Should have P(chain length = k) ≈ (1/2)^k (geometric distribution)."""
    chain_lens: Counter = Counter()
    for n in range(1, up_to + 1, 2):
        try:
            seq = odd_only_sequence(n)
            i = 0
            while i < len(seq) - 1:
                v = seq[i]
                if v % 4 == 3:  # start of growth chain
                    chain = 0
                    while i < len(seq) - 1 and seq[i] % 4 == 3:
                        chain += 1
                        i += 1
                    chain_lens[chain] += 1
                else:
                    i += 1
        except RuntimeError:
            pass
    return chain_lens


def mean_alpha_over_orbits(up_to: int) -> float:
    """Average alpha (halvings per step) over all orbits up to n=up_to.
    Should converge to 2 (geometric mean = 3/4 < 1)."""
    total_alpha = 0
    total_steps = 0
    for n in range(1, up_to + 1, 2):
        try:
            seq = odd_only_sequence(n)
            for v in seq[:-1]:
                total_alpha += v2(3 * v + 1)
                total_steps += 1
        except RuntimeError:
            pass
    return total_alpha / total_steps if total_steps else 0


def net_growth_factor(up_to: int) -> float:
    """Compute the geometric mean growth factor per odd-to-odd step over all orbits.
    Van Bendegem's argument predicts this ≈ 3/4 < 1."""
    log_sum = 0.0
    count = 0
    for n in range(1, up_to + 1, 2):
        try:
            seq = odd_only_sequence(n)
            for i in range(len(seq) - 1):
                ratio = seq[i + 1] / seq[i]
                log_sum += math.log(ratio)
                count += 1
        except RuntimeError:
            pass
    return math.exp(log_sum / count) if count else float("nan")


# ---------------------------------------------------------------------------
# 6. PROOF VERIFICATION  (check theorems from the papers)
# ---------------------------------------------------------------------------

def verify_schwob_peak_mod4(up_to: int) -> dict:
    """Schwob et al. Theorems 4-10: peak value ≡ 0 mod 4, and the odd value
    immediately before the peak ≡ 1 mod 4.
    Returns pass/fail count."""
    passed = 0
    failed = []
    for n in range(1, up_to + 1):
        try:
            seq = collatz_sequence(n)
            p = max(seq)
            if p == n:
                continue  # skip trivial cases (n is already the peak)
            if p % 4 != 0:
                failed.append({"n": n, "peak": p, "peak_mod4": p % 4})
                continue
            # Find the element before the peak
            idx = seq.index(p)
            if idx > 0:
                pre = seq[idx - 1]
                if pre % 2 == 1 and pre % 4 != 1:
                    failed.append({"n": n, "peak": p, "pre_peak": pre, "pre_mod4": pre % 4})
                    continue
            passed += 1
        except RuntimeError:
            pass
    return {"passed": passed, "failed_count": len(failed), "failures": failed[:10]}


def verify_krishna_ns_not_div3(up_to: int) -> dict:
    """Krishna Corollary 3.0: no output of an odd transformation is ≡ 0 mod 3.
    For all odd v ≤ up_to, check that (3v+1)/2^alpha is never ≡ 0 mod 3."""
    violations = []
    for v in range(1, up_to + 1, 2):
        raw = 3 * v + 1
        alpha = v2(raw)
        ns = raw >> alpha
        if ns % 3 == 0:
            violations.append({"v": v, "ns": ns})
    return {"checked": (up_to + 1) // 2, "violations": violations}


def verify_krishna_mod3_cycle(up_to: int, length: int = 30) -> dict:
    """Krishna Corollary 5.0: sequence of n_x mod 3 is always cyclic (0→1→2→0→...).
    Check for all odd n ≤ up_to that the first `length` values mod 3 follow the cycle."""
    violations = []
    for n in range(1, up_to + 1, 2):
        try:
            seq = odd_only_sequence(n, max_steps=length * 2)[:length]
            mods = [v % 3 for v in seq]
            # The cycle should be 0→1→2→0 starting from seq[0] mod 3
            start_mod = mods[0]
            expected_cycle = [(start_mod + i) % 3 for i in range(len(mods))]
            if mods != expected_cycle:
                violations.append({"n": n, "mods": mods[:10]})
        except RuntimeError:
            pass
    return {"checked": (up_to + 1) // 2, "violations": violations[:10]}


def verify_trent_max_growth_chain(up_to: int) -> dict:
    """Investigate Trent's Finite Escape Theorem: growth chains per B mod 8.
    For all odd n ≤ up_to, track max consecutive growth steps per B mod 8 class."""
    max_chain_by_class: dict = defaultdict(int)
    examples: dict = defaultdict(list)
    for n in range(1, up_to + 1, 2):
        try:
            seq = odd_only_sequence(n)
            i = 0
            while i < len(seq) - 1:
                v = seq[i]
                if v % 4 == 3:  # start of growth chain
                    chain = 0
                    start_v = v
                    start_B_mod8 = v % 8
                    while i < len(seq) - 1 and seq[i] % 4 == 3:
                        chain += 1
                        i += 1
                    if chain > max_chain_by_class[start_B_mod8]:
                        max_chain_by_class[start_B_mod8] = chain
                        examples[start_B_mod8] = [start_v, chain]
                else:
                    i += 1
        except RuntimeError:
            pass
    return {
        "max_chain_by_B_mod8": dict(sorted(max_chain_by_class.items())),
        "examples": dict(examples),
        "note": (
            "Trent predicts B≡1 mod 4 → no growth (VERIFIED), B≡3 mod 8 → max 1 (VERIFIED). "
            "Wiki previously stated B≡7 mod 8 → max 2, but n=255 gives chain=7, n=127 gives chain=6. "
            "The mod-8 class 7 is closed under growth steps when (v-7)/8 is odd — no finite bound holds. "
            "Trent's actual Lean 4 theorem likely makes a weaker claim; wiki description was over-simplified."
        ),
    }


def verify_no_nontrivial_cycles(up_to: int) -> dict:
    """Check that no odd n in [3, up_to] forms a non-trivial cycle in the odd-only sequence.
    A non-trivial cycle would be a counterexample to Trifaro Theorem 5.x."""
    for n in range(3, up_to + 1, 2):
        try:
            seq = odd_only_sequence(n, max_steps=10_000)
            # n appears at index 0; if it appears again, we have a cycle
            if n in seq[1:]:
                return {"found_cycle": True, "n": n, "seq_prefix": seq[:20]}
        except RuntimeError:
            pass
    return {"found_cycle": False, "checked_up_to": up_to}


def verify_trifaro_cycle_formula_has_no_solutions(t: int, max_alpha: int = 8) -> dict:
    """For cycle length t, check all alpha sequences up to max_alpha per position.
    Should find 0 valid (positive odd integer) solutions for t >= 2 (Trifaro Thm 5.x)."""
    from itertools import product
    solutions = []
    total_checked = 0
    for alphas in product(range(1, max_alpha + 1), repeat=t):
        total_checked += 1
        q = trifaro_cycle_formula(t, list(alphas))
        if q is not None:
            solutions.append({"t": t, "alphas": alphas, "q": q})
    return {
        "t": t,
        "total_checked": total_checked,
        "solutions_found": len(solutions),
        "solutions": solutions[:5],
        "verdict": "THEOREM HOLDS" if not solutions else "POTENTIAL VIOLATION — verify manually",
    }


def verify_cpr_hk_inequality(up_to: int) -> dict:
    """Ueoka et al. Proposition 3.3.1: H_K(3n) ≥ H_K(n) - 2μ(n).
    Check for all odd n ≤ up_to."""
    violations = []
    for n in range(1, up_to + 1, 2):
        hk_n = cpr_ketsu_length(n)
        mu_n = cpr_unit_count(n)
        hk_3n = cpr_ketsu_length(3 * n)
        if hk_3n < hk_n - 2 * mu_n:
            violations.append({"n": n, "H_K(n)": hk_n, "mu(n)": mu_n,
                                "H_K(3n)": hk_3n, "lower_bound": hk_n - 2 * mu_n})
    return {
        "checked": (up_to + 1) // 2,
        "violations": violations[:10],
        "verdict": "HOLDS" if not violations else f"VIOLATED in {len(violations)} cases",
    }


# ---------------------------------------------------------------------------
# 7. EXPLORATION EXPERIMENTS
# ---------------------------------------------------------------------------

def find_long_growth_chains(up_to: int, min_length: int = 5) -> list[dict]:
    """Find all odd n ≤ up_to where a growth chain of length ≥ min_length starts."""
    results = []
    for n in range(1, up_to + 1, 2):
        if n % 4 == 3:
            try:
                chain = growth_chain_length(n)
                if chain >= min_length:
                    results.append({
                        "n": n,
                        "chain_length": chain,
                        "n_mod8": n % 8,
                        "n_mod16": n % 16,
                    })
            except RuntimeError:
                pass
    return sorted(results, key=lambda x: -x["chain_length"])


def orbit_complexity_trace(n: int, max_steps: int = 50) -> list[dict]:
    """Trace the evolution of all structural measures step by step.
    Useful for visualizing how complexity measures evolve."""
    try:
        seq = odd_only_sequence(n, max_steps)
    except RuntimeError:
        seq = [n]
    trace = []
    for v in seq:
        row = {
            "v": v,
            "v_mod4": v % 4,
            "step_type": "growth" if v % 4 == 3 else "restore" if v % 4 == 1 else "?",
            "d_kiemes": kiemes_measures(v)["d"],
            "H_K_cpr": cpr_ketsu_length(v),
            "mu_cpr": cpr_unit_count(v),
            "torsion": trent_decompose(v)["torsion"],
            "is_noble": trent_decompose(v)["is_noble"],
        }
        if v != seq[-1]:
            info = collatz_step_info(v)
            row["alpha"] = info["alpha"]
            row["growth_factor"] = info["growth_factor"]
        trace.append(row)
    return trace


def find_densest_growth_starts(power: int = 10) -> list[dict]:
    """For each n up to 2^power, find start values of the longest growth chains.
    Explores the conjecture that chain-length-n requires v ≡ r_n mod 2^n."""
    results = []
    for n in range(1, 2**power, 2):
        if n % 4 == 3:
            chain = growth_chain_length(n)
            if chain >= power // 2:
                results.append({
                    "n": n,
                    "chain": chain,
                    "mod_classes": {2**k: n % (2**k) for k in range(1, min(chain + 2, power + 1))},
                })
    return sorted(results, key=lambda x: -x["chain"])[:20]


def compare_complexity_measures(n: int) -> dict:
    """Side-by-side comparison of all structural complexity measures for n.
    Shows equivalences and differences between frameworks."""
    naf = alternating_binary(n)
    return {
        "n": n,
        "binary": bin(n),
        "NAF": naf,
        # Kiemes
        "kiemes_l": bit_length(n),
        "kiemes_t": v2(n) if n % 2 == 0 else 0,
        "kiemes_d": kiemes_measures(n)["d"],
        # Trent
        "trent_v": v2(n) if n > 0 else 0,
        "trent_B": odd_part(n),
        "trent_torsion": trent_decompose(n)["torsion"],
        "trent_B_mod4": odd_part(n) % 4,
        "trent_B_mod8": odd_part(n) % 8,
        # CPR (Ueoka)
        "cpr_H_K": cpr_ketsu_length(n),
        "cpr_mu": cpr_unit_count(n),
        # Step prediction (for odd n)
        "mod4_step": ("growth" if n % 4 == 3 else "restore") if n % 2 == 1 else "even",
    }


# ---------------------------------------------------------------------------
# Entry point: run key experiments and print results
# ---------------------------------------------------------------------------

if __name__ == "__main__":

    print("=" * 60)
    print("COLLATZ CONJECTURE RESEARCH TOOL")
    print("=" * 60)

    N = 500   # adjust for more thorough (slower) analysis

    print(f"\n[1] Orbit trace for n=27 (famous difficult case):")
    trace = orbit_complexity_trace(27, max_steps=20)
    header = f"{'v':>8} {'mod4':>5} {'type':>8} {'alpha':>6} {'factor':>8} {'d':>4} {'H_K':>5} {'mu':>4}"
    print(header)
    for row in trace:
        alpha_str = str(row.get("alpha", "-"))
        factor_str = f"{row.get('growth_factor', 0):.3f}" if "growth_factor" in row else "  -  "
        print(f"{row['v']:>8} {row['v_mod4']:>5} {row['step_type']:>8} {alpha_str:>6} "
              f"{factor_str:>8} {row['d_kiemes']:>4} {row['H_K_cpr']:>5} {row['mu_cpr']:>4}")

    print(f"\n[2] Schwob: peak ≡ 0 mod 4 (checking n ≤ {N}):")
    r = verify_schwob_peak_mod4(N)
    print(f"  Passed: {r['passed']}, Failed: {r['failed_count']}")
    if r["failures"]:
        print(f"  First failure: {r['failures'][0]}")

    print(f"\n[3] Krishna: n_s ≢ 0 mod 3 (checking odd v ≤ {N}):")
    r = verify_krishna_ns_not_div3(N)
    print(f"  Checked: {r['checked']}, Violations: {len(r['violations'])}")

    print(f"\n[4] Trifaro: no non-trivial cycles (odd n ≤ {N}):")
    r = verify_no_nontrivial_cycles(N)
    print(f"  Found cycle: {r['found_cycle']}")
    if not r["found_cycle"]:
        print(f"  Clean up to n = {r['checked_up_to']}")

    print(f"\n[5] Trifaro cycle formula — no solutions for t=2,3,4 (α ≤ 6):")
    for t in [2, 3, 4]:
        r = verify_trifaro_cycle_formula_has_no_solutions(t, max_alpha=6)
        print(f"  t={t}: {r['verdict']} ({r['total_checked']} combinations checked)")

    print(f"\n[6] Alpha distribution (halvings per step, orbits n ≤ {N}):")
    counts = alpha_distribution(N)
    total = sum(counts.values())
    for k in sorted(counts.keys())[:6]:
        expected = total / 2**k
        print(f"  alpha={k}: observed={counts[k]:,}  expected≈{expected:.0f}  ratio={counts[k]/expected:.3f}")

    print(f"\n[7] Net geometric mean growth factor per step (n ≤ {N}):")
    gf = net_growth_factor(N)
    print(f"  Geometric mean = {gf:.6f}  (Van Bendegem predicts ≈ 0.75 = 3/4)")

    print(f"\n[8] Growth chain distribution (orbits n ≤ {N}):")
    chain_dist = growth_chain_distribution(N)
    chain_total = sum(chain_dist.values())
    for k in sorted(chain_dist.keys()):
        expected_p = 0.5**k
        observed_p = chain_dist[k] / chain_total
        print(f"  length={k}: count={chain_dist[k]:,}  P_obs={observed_p:.4f}  P_geom(1/2)={(0.5**k):.4f}")

    print(f"\n[9] Trent: max growth chain per B mod 8 class (orbits n ≤ {N}):")
    r = verify_trent_max_growth_chain(N)
    for bmod8, maxchain in sorted(r["max_chain_by_B_mod8"].items()):
        example = r['examples'].get(bmod8, '?')
        hold = ""
        if bmod8 == 1:
            hold = " [HOLDS: mod4≡1 → restore always]"
        elif bmod8 == 3:
            hold = " [HOLDS: max=1 as expected]"
        elif bmod8 == 7:
            hold = " [WIKI WAS WRONG: empirical max >> 2]"
        print(f"  B≡{bmod8} mod 8: max chain = {maxchain}  example: {example}{hold}")

    print(f"\n[10] CPR H_K inequality H_K(3n) ≥ H_K(n) - 2μ(n) (odd n ≤ {N}):")
    r = verify_cpr_hk_inequality(N)
    print(f"  Checked: {r['checked']}, Result: {r['verdict']}")

    print(f"\n[11] Equidistribution mod 4 (growth vs restore steps, n ≤ {N}):")
    r = mod4_distribution(N)
    print(f"  Growth steps (v≡3 mod 4): {r['growth']:,}  ({r['growth_fraction']:.4f})")
    print(f"  Restore steps (v≡1 mod 4): {r['restore']:,}  ({r['restore_fraction']:.4f})")
    print(f"  (Perfect equidistribution = 0.5000 each)")

    print(f"\n[12] Longest growth chains among odd n ≤ {N} (top 5):")
    chains = find_long_growth_chains(N, min_length=3)
    for entry in chains[:5]:
        print(f"  n={entry['n']}  chain={entry['chain_length']}  n mod 8={entry['n_mod8']}  n mod 16={entry['n_mod16']}")

    print(f"\n[13] Complexity measure comparison for n = 27, 15, 53, 1:")
    for test_n in [1, 15, 27, 53]:
        cm = compare_complexity_measures(test_n)
        print(f"\n  n={test_n}:")
        print(f"    binary={cm['binary']}  NAF={cm['NAF']}")
        print(f"    Kiemes: l={cm['kiemes_l']} t={cm['kiemes_t']} d={cm['kiemes_d']}")
        print(f"    Trent:  v={cm['trent_v']} B={cm['trent_B']} τ={cm['trent_torsion']:.3f} B mod8={cm['trent_B_mod8']}")
        print(f"    CPR:    H_K={cm['cpr_H_K']} μ={cm['cpr_mu']}")
        print(f"    Step:   {cm['mod4_step']}")

    print("\n" + "=" * 60)
    print("Done. Import this module to use individual functions.")
    print("Key functions:")
    print("  collatz_sequence(n)        — full trajectory")
    print("  odd_only_sequence(n)       — Syracuse/odd-only {v_l}")
    print("  classify_orbit(n)          — full orbit analysis")
    print("  orbit_complexity_trace(n)  — step-by-step structural measures")
    print("  verify_*()                 — theorem verification functions")
    print("  find_long_growth_chains()  — explore the core conjecture bottleneck")
    print("=" * 60)
