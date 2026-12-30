"""Exact-Fraction audit of the 3D Action RoPE abstract (arXiv:2612.45950).

Abstract-only: no world-action model is run here. We check what the three
printed success rates imply, what "up to" and the qualitative collapse /
preserve claims leave unnumbered, and demonstrate with a toy rotary
encoding why a shared basis gives relative-position equivariance while
heterogeneous frequencies break it.
"""
import math
from fractions import Fraction as F

# Printed success rates (percent, one decimal), "up to" over variants.
LIBERO = F(990, 10)        # 99.0
LIBERO_PLUS = F(706, 10)   # 70.6
ROBOTWIN = F(923, 10)      # 92.3
RATES = {"LIBERO": LIBERO, "LIBERO-Plus": LIBERO_PLUS, "RoboTwin 2.0": ROBOTWIN}

PARADIGMS = 3              # action-only, Joint, IDM
FUTURE_AWARE = 2           # Joint + IDM ("both Joint and IDM")


def failure_census():
    """Failure rates and headroom left above each printed success rate."""
    return {name: {"success": r, "failure": 100 - r, "odds": r / (100 - r)}
            for name, r in RATES.items()}


def pairwise_gaps():
    """Point gaps vs failure-rate ratios: near the ceiling they diverge."""
    pairs = [("LIBERO", "LIBERO-Plus"), ("LIBERO", "RoboTwin 2.0"),
             ("RoboTwin 2.0", "LIBERO-Plus")]
    out = {}
    for a, b in pairs:
        out[f"{a} vs {b}"] = {
            "point_gap": RATES[a] - RATES[b],
            "failure_ratio": (100 - RATES[b]) / (100 - RATES[a]),
            "success_retained": RATES[b] / RATES[a],
        }
    return out


def summary_stats():
    vals = sorted(RATES.values())
    return {"mean": sum(vals) / 3, "median": vals[1],
            "range_points": vals[-1] - vals[0]}


def rounding_interval(rate):
    """True rate (percent) compatible with printing `rate` to 1 decimal."""
    return (rate - F(1, 20), rate + F(1, 20))  # [lo, hi)


def min_denominator(rate, limit=100000):
    """Smallest episode count n for which some k/n prints as `rate`%.

    The abstract prints no episode counts; this bounds how small the
    evaluation could have been while still printing these numbers.
    """
    lo, hi = rounding_interval(rate)
    for n in range(1, limit + 1):
        k = math.ceil(lo * n / 100)
        if k <= n and F(k, n) * 100 < hi:
            return n, k
    raise ValueError(rate)


def se_toy(rate_percent, n):
    """Binomial standard error in points, toy only (n not printed)."""
    p = float(rate_percent) / 100
    return 100 * math.sqrt(p * (1 - p) / n)


def visibility_factorial():
    """Future-token access x direct-observation access = 4 cells.

    Abstract numbers none of them: future blocked/noised -> "collapse",
    observation removed -> "largely preserves". Only the full-access
    cell can carry the printed success rates, and even that is "up to".
    """
    return {"cells": 2 * 2, "cells_numbered_in_abstract": 0,
            "paradigms": PARADIGMS, "future_aware_paradigms": FUTURE_AWARE}


def rope_dot(theta_q, theta_k, freq_q=1.0, freq_k=1.0):
    """Toy 2D rotary attention logit for unit q=k=(1,0).

    q rotated by freq_q*theta_q, k by freq_k*theta_k; dot depends only
    on the relative offset iff freq_q == freq_k (shared rotary basis).
    """
    return math.cos(freq_q * theta_q - freq_k * theta_k)


def equivariance_error(freq_q, freq_k, offsets=(0.3, 1.1, 2.7)):
    """Max change in the logit when both positions shift by +1 (toy)."""
    return max(abs(rope_dot(t + 1, 1, freq_q, freq_k)
                   - rope_dot(t, 0, freq_q, freq_k)) for t in offsets)


def gain_bounds():
    """What 'outperforms 1D RoPE in both Joint and IDM' can mean.

    No 1D rate is printed, so the gain is anywhere in (0, rate] points
    per benchmark; on LIBERO the remaining headroom above 99.0 is 1.0
    point, so any future gain there is capped regardless of method.
    """
    return {name: {"gain_points_in": (F(0), r), "headroom_above": 100 - r}
            for name, r in RATES.items()}
