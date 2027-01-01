#!/usr/bin/env python3
"""Small numerical checks for OFCDR v0.4 Q2 results.

Requires: Python 3 and NumPy.
This script checks (does not prove) the 8-sample aliasing construction and
its Lipschitz-grid supremum enclosure for periodic Gaussian blur + decimation.
"""

from __future__ import annotations

import math
import sys

import numpy as np


N = 8
N_IDX = np.arange(N)
EVEN = np.array([0, 2, 4, 6], dtype=int)
FREQS = 2.0 * math.pi * np.fft.fftfreq(N)  # signed frequencies, radians/sample
C1 = np.cos(math.pi * N_IDX / 4.0)
C2 = np.cos(3.0 * math.pi * N_IDX / 4.0)
Q = C1[EVEN]


def gaussian_blur(x: np.ndarray, s: float) -> np.ndarray:
    """Periodic Gaussian blur with Fourier multiplier exp(-s^2*w^2/2)."""
    multiplier = np.exp(-0.5 * (s * FREQS) ** 2)
    return np.fft.ifft(multiplier * np.fft.fft(x)).real


def response(x: np.ndarray, s: float) -> float:
    return float(np.linalg.norm(gaussian_blur(x, s)[EVEN]))


def build_detail(s0: float) -> np.ndarray:
    a = math.pi**2 / 32.0
    b = 9.0 * a
    return math.exp(-b * s0**2) * C1 - math.exp(-a * s0**2) * C2


def exact_response(s: float, s0: float) -> float:
    a = math.pi**2 / 32.0
    b = 9.0 * a
    amp = math.exp(-a * s**2 - b * s0**2) - math.exp(-b * s**2 - a * s0**2)
    return float(np.linalg.norm(Q) * abs(amp))


def exact_peak(s0: float) -> float:
    return math.sqrt(s0**2 + 4.0 * math.log(9.0) / math.pi**2)


def gaussian_derivative_bound(s_min: float, s_max: float) -> float:
    """L_I for D = even-index selection (||D||_2 = 1)."""
    bound = 0.0
    for w in np.abs(FREQS):
        if w == 0.0:
            continue
        s_star = min(max(1.0 / w, s_min), s_max)
        value = s_star * w**2 * math.exp(-0.5 * (s_star * w) ** 2)
        bound = max(bound, value)
    return bound


def check_aliasing_construction() -> list[tuple[float, float, float, float]]:
    results = []
    for s0 in (0.0, 0.2, 0.75):
        d = build_detail(s0)
        s_star = exact_peak(s0)
        s_right = s_star + 0.6
        grid = np.linspace(s0, s_right, 100_001)
        vals = np.array([response(d, float(s)) for s in grid])
        idx = int(np.argmax(vals))
        s_numeric = float(grid[idx])
        r_numeric = float(vals[idx])
        r_exact = exact_response(s_star, s0)
        null_error = response(d, s0)
        assert null_error < 2e-12, (s0, null_error)
        assert abs(s_numeric - s_star) < 2e-5, (s0, s_numeric, s_star)
        assert abs(r_numeric - r_exact) < 2e-8, (s0, r_numeric, r_exact)
        results.append((s0, s_star, null_error, abs(s_numeric - s_star)))
    return results


def check_lipschitz_grid_certificate() -> dict[str, float]:
    rng = np.random.default_rng(20270101)
    s_min, s_max = 0.1, 1.6
    coarse_intervals = 60
    coarse = np.linspace(s_min, s_max, coarse_intervals + 1)
    h = float(coarse[1] - coarse[0])
    dense = np.linspace(s_min, s_max, coarse_intervals * 1000 + 1)
    L = gaussian_derivative_bound(s_min, s_max)
    worst_slack = math.inf
    worst_gap = 0.0

    for _ in range(25):
        d = rng.normal(size=N)
        coarse_max = max(response(d, float(s)) for s in coarse)
        dense_values = np.array([response(d, float(s)) for s in dense])
        dense_max = float(dense_values.max())
        upper = coarse_max + 0.5 * L * float(np.linalg.norm(d)) * h
        assert coarse_max <= dense_max + 2e-11
        assert dense_max <= upper + 2e-10, (dense_max, upper)
        worst_slack = min(worst_slack, upper - dense_max)
        worst_gap = max(worst_gap, dense_max - coarse_max)

    return {
        "interval_min": s_min,
        "interval_max": s_max,
        "grid_intervals": float(coarse_intervals),
        "grid_spacing_h": h,
        "L_I": L,
        "random_vectors_checked": 25.0,
        "max_dense_minus_coarse": worst_gap,
        "min_upper_minus_dense": worst_slack,
    }


def main() -> int:
    if len(EVEN) != 4 or not np.allclose(C1[EVEN], C2[EVEN], atol=1e-14):
        raise RuntimeError("Aliased-mode setup failed")

    print("ALIASING CONSTRUCTION")
    print("s0 | closed-form s* | null residual | |s_grid_max - s*|")
    for row in check_aliasing_construction():
        print(f"{row[0]:.2f} | {row[1]:.10f} | {row[2]:.3e} | {row[3]:.3e}")

    print("\nLIPSCHITZ GRID CERTIFICATE")
    for key, value in check_lipschitz_grid_certificate().items():
        print(f"{key}: {value}")

    print("\nPASS: all numerical checks passed (these checks do not replace proofs).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
