#!/usr/bin/env python3
"""Multi-seed mismatch sweep for M0 vs M5 (no oracle)."""
import numpy as np
import stage4_experiment as ex


def one(kind, seed, s_true):
    ex.rng = np.random.default_rng(seed)
    ex.S_TRUE = s_true
    x = ex.make_truth(kind)
    y = ex.degrade(x, s_true) + 0.001 * ex.rng.normal(size=(ex.N // 2, ex.N // 2))
    x0 = ex.baseline(y)
    tau = 0.05 * float(np.linalg.norm(y))
    x1 = ex.m1_tvtv(x0, y)
    corr = x1 - x0
    z5, e_pred = ex.family_agreement_predicted(x0, y, corr)
    rho5 = ex.family_response(z5)
    x5 = x0 + z5 * min(1.0, tau / max(rho5, 1e-12))
    e0 = float(np.linalg.norm(x0 - x))
    e5 = float(np.linalg.norm(x5 - x))
    print(f"{kind} seed={seed} s_true={s_true}: M0 {e0:.3f} M5 {e5:.3f} win={e5 < e0}")
    return e0, e5


if __name__ == "__main__":
    wins = total = 0
    for kind in ("natural", "lineart"):
        for s_true in (0.6, 1.0, 1.2, 1.4):
            for seed in (1, 2, 3):
                e0, e5 = one(kind, seed, s_true)
                wins += e5 < e0
                total += 1
    print(f"SWEEP RESULT: M5 beats M0 in {wins}/{total} cases")
