#!/usr/bin/env python3
"""Vectorized numerical checks for OFCDR v0.4 Q2 results.

Requires Python 3 and NumPy.
This script checks (but does not prove) the 8-sample aliasing construction
and the analytic Lipschitz-grid enclosure for periodic Gaussian blur plus
factor-2 even-index decimation.
"""
from __future__ import annotations

import math
import sys

import numpy as np

N = 8
INDEX = np.arange(N)
FREQS = 2.0 * math.pi * np.fft.fftfreq(N)  # signed radians/sample
EVEN = np.array([0, 2, 4, 6], dtype=int)
C1 = np.cos(math.pi * INDEX / 4.0)
C2 = np.cos(3.0 * math.pi * INDEX / 4.0)
Q = C1[EVEN]
A_RATE = math.pi**2 / 32.0
B_RATE = 9.0 * A_RATE


def response_batch(x: np.ndarray, widths: np.ndarray) -> np.ndarray:
    """Return ||D H_s x|| for each s in widths, using batched FFTs."""
    x = np.asarray(x, dtype=np.float64)
    widths = np.asarray(widths, dtype=np.float64)
    if x.shape != (N,):
        raise ValueError(f"x must have shape ({N},), got {x.shape}")
    if widths.ndim != 1 or np.any(widths < 0):
        raise ValueError("widths must be a 1-D array of nonnegative values")
    multipliers = np.exp(-0.5 * (widths[:, None] * FREQS[None, :]) ** 2)
    spectrum = np.fft.fft(x)
    blurred = np.fft.ifft(multipliers * spectrum[None, :], axis=1).real
    return np.linalg.norm(blurred[:, EVEN], axis=1)


def build_detail(s0: float) -> np.ndarray:
    return math.exp(-B_RATE * s0**2) * C1 - math.exp(-A_RATE * s0**2) * C2


def exact_response(s: float, s0: float) -> float:
    amplitude = (
        math.exp(-A_RATE * s**2 - B_RATE * s0**2)
        - math.exp(-B_RATE * s**2 - A_RATE * s0**2)
    )
    return float(np.linalg.norm(Q) * abs(amplitude))


def exact_peak(s0: float) -> float:
    return math.sqrt(s0**2 + math.log(B_RATE / A_RATE) / (B_RATE - A_RATE))


def gaussian_derivative_bound(s_min: float, s_max: float) -> float:
    """Compute L_I for D = even-index selection, whose spectral norm is 1."""
    if not (0 <= s_min <= s_max):
        raise ValueError("require 0 <= s_min <= s_max")
    bound = 0.0
    for w in np.abs(FREQS):
        if w == 0.0:
            continue
        s_at_max = min(max(1.0 / w, s_min), s_max)
        candidate = s_at_max * w**2 * math.exp(-0.5 * (s_at_max * w) ** 2)
        bound = max(bound, candidate)
    return bound


def check_aliasing_construction() -> list[tuple[float, float, float, float, float]]:
    rows = []
    for s0 in (0.0, 0.2, 0.75):
        detail = build_detail(s0)
        s_star = exact_peak(s0)
        s_right = s_star + 0.6
        grid = np.linspace(s0, s_right, 100_001)
        values = response_batch(detail, grid)
        idx = int(np.argmax(values))
        s_numeric = float(grid[idx])
        r_numeric = float(values[idx])
        r_exact = exact_response(s_star, s0)
        null_error = float(response_batch(detail, np.array([s0]))[0])
        peak_error = abs(s_numeric - s_star)
        value_error = abs(r_numeric - r_exact)
        assert null_error < 2e-12, (s0, null_error)
        assert peak_error < 2e-5, (s0, peak_error)
        assert value_error < 2e-8, (s0, value_error)
        rows.append((s0, s_star, null_error, peak_error, value_error))
    return rows


def check_lipschitz_grid_certificate() -> dict[str, float]:
    rng = np.random.default_rng(20270101)
    s_min, s_max = 0.1, 1.6
    intervals = 60
    coarse_grid = np.linspace(s_min, s_max, intervals + 1)
    h = float(coarse_grid[1] - coarse_grid[0])
    dense_grid = np.linspace(s_min, s_max, intervals * 1000 + 1)
    lipschitz = gaussian_derivative_bound(s_min, s_max)
    min_slack = math.inf
    max_gap = 0.0

    for _ in range(25):
        detail = rng.normal(size=N)
        coarse_max = float(response_batch(detail, coarse_grid).max())
        dense_max = float(response_batch(detail, dense_grid).max())
        upper = coarse_max + 0.5 * lipschitz * float(np.linalg.norm(detail)) * h
        assert coarse_max <= dense_max + 2e-11
        assert dense_max <= upper + 2e-10, (dense_max, upper)
        min_slack = min(min_slack, upper - dense_max)
        max_gap = max(max_gap, dense_max - coarse_max)

    return {
        "interval_min": s_min,
        "interval_max": s_max,
        "grid_intervals": float(intervals),
        "grid_spacing_h": h,
        "L_I": lipschitz,
        "random_vectors_checked": 25.0,
        "max_dense_minus_coarse": max_gap,
        "min_upper_minus_dense": min_slack,
    }


def main() -> int:
    if not np.allclose(C1[EVEN], C2[EVEN], atol=1e-14):
        raise RuntimeError("Aliased-mode setup failed")

    print("ALIASING CONSTRUCTION")
    print("s0 | closed-form s* | null residual | peak-location error | peak-value error")
    for row in check_aliasing_construction():
        print(
            f"{row[0]:.2f} | {row[1]:.10f} | {row[2]:.3e} "
            f"| {row[3]:.3e} | {row[4]:.3e}"
        )

    print("\nLIPSCHITZ GRID CERTIFICATE (dense grid is a numerical comparator only)")
    for key, value in check_lipschitz_grid_certificate().items():
        print(f"{key}: {value}")
    print("\nPASS: numerical checks passed; analytic proofs remain the source of guarantees.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
