#!/usr/bin/env python3
"""Multi-seed mismatch sweep: M0 vs M5 vs M6 Wiener vs M6c vs M7.

M6  Wiener/Tikhonov deconvolution (strong classical baseline).
M6c M6 correction certificate-capped to tau (isolates certificate effect
    on a strong direction).
M7  Family-agreement predicted detail (as M5, no oracle) but seeded from
    the Wiener correction direction instead of the TV correction, then
    certificate-capped. Tests whether direction source, not the
    family-agreement rule, is the limiting factor vs Wiener.
M8o Oracle-alpha diagnostic (NOT a method): closed-form best scalar
    alpha* = <x-x0, z>/||z||^2 for z = Wiener correction and z = M7
    detail, vs the cap scale actually applied. Separates wrong-scale
    (cap) loss from wrong-direction loss, per case (Report 5).
M9  Joint (s, alpha) family-consistency estimator on z7, no oracle,
    no cap (Report 6 pre-registered spec): grid s, closed-form
    alpha(s) clipped to [0, 20], pick s minimising ||A_s(x0+alpha z7)-y||.
"""
import numpy as np
import stage4_experiment as ex


def wiener(y):
    Y = np.fft.fft2(y)
    fy2 = 2 * ex.math.pi * np.fft.fftfreq(ex.N // 2)
    FX2, FY2 = np.meshgrid(fy2, fy2)
    r2 = (FX2**2 + FY2**2) / 4.0
    gain = np.exp(-0.5 * ex.S0**2 * r2)
    W = gain / (gain**2 + 0.01)
    up = np.zeros((ex.N, ex.N), dtype=complex)
    h = ex.N // 4
    up[:h, :h] = Y[:h, :h] * W[:h, :h]
    up[:h, -h:] = Y[:h, -h:] * W[:h, -h:]
    up[-h:, :h] = Y[-h:, :h] * W[-h:, :h]
    up[-h:, -h:] = Y[-h:, -h:] * W[-h:, -h:]
    return np.fft.ifft2(up * 4).real


def capped(x0, z, tau):
    rho = ex.family_response(z)
    return x0 + z * min(1.0, tau / max(rho, 1e-12))


def cap_scale(z, tau):
    return min(1.0, tau / max(ex.family_response(z), 1e-12))


def oracle_alpha(x0, x, z):
    """Best scalar multiple of z approximating x-x0 (diagnostic only)."""
    zz = float((z * z).sum())
    if zz < 1e-30:
        return 0.0, float(np.linalg.norm(x - x0))
    a = float(((x - x0) * z).sum()) / zz
    return a, float(np.linalg.norm(x0 + a * z - x))


def m9_joint(x0, y, z):
    """Report 6 spec: joint (s, alpha) by family consistency, no oracle."""
    best = None
    for s in np.arange(0.40, 1.601, 0.05):
        az = ex.degrade(z, float(s))
        r = y - ex.degrade(x0, float(s))
        denom = float((az * az).sum())
        alpha = float((r * az).sum()) / denom if denom > 1e-30 else 0.0
        alpha = min(20.0, max(0.0, alpha))
        resid = float(np.linalg.norm(r - alpha * az))
        if best is None or resid < best[0]:
            best = (resid, float(s), alpha)
    _, s_hat, alpha_hat = best
    return x0 + alpha_hat * z, s_hat, alpha_hat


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
    x5 = capped(x0, z5, tau)
    x6 = wiener(y)
    x6c = capped(x0, x6 - x0, tau)
    z7, _ = ex.family_agreement_predicted(x0, y, x6 - x0)
    x7 = capped(x0, z7, tau)
    e = {k: float(np.linalg.norm(v - x))
         for k, v in (("M0", x0), ("M5", x5), ("M6", x6),
                      ("M6c", x6c), ("M7", x7))}
    a6, e6o = oracle_alpha(x0, x, x6 - x0)
    a7, e7o = oracle_alpha(x0, x, z7)
    e["M8o6"], e["M8o7"] = e6o, e7o
    x9, s_hat, alpha_hat = m9_joint(x0, y, z7)
    e["M9"] = float(np.linalg.norm(x9 - x))
    print(f"{kind} seed={seed} s_true={s_true}: "
          + " ".join(f"{k} {v:.3f}" for k, v in e.items())
          + f" | M5<M0={e['M5'] < e['M0']} M5<M6={e['M5'] < e['M6']}"
          + f" M7<M6={e['M7'] < e['M6']} M7<M5={e['M7'] < e['M5']}"
          + f" M6c<M6={e['M6c'] < e['M6']}")
    print(f"  M8o {kind} seed={seed} s_true={s_true}: "
          f"alpha*_wiener={a6:.3f} cap_wiener={cap_scale(x6 - x0, tau):.3f} "
          f"err_oracle_wiener={e6o:.3f} | alpha*_M7={a7:.3f} "
          f"cap_M7={cap_scale(z7, tau):.3f} err_oracle_M7={e7o:.3f}")
    print(f"  M9 {kind} seed={seed} s_true={s_true}: s_hat={s_hat:.2f} "
          f"alpha_hat={alpha_hat:.3f} alpha*_M7={a7:.3f} err_M9={e['M9']:.3f} "
          f"M9<M6={e['M9'] < e['M6']} M9<M7={e['M9'] < e['M7']}")
    return e


if __name__ == "__main__":
    keys = ("M5<M0", "M5<M6", "M7<M6", "M7<M5", "M6c<M6", "M7<M0",
            "M8o6<M6", "M8o7<M6", "M8o7<M8o6", "M9<M6", "M9<M7", "M9<M0")
    wins = dict.fromkeys(keys, 0)
    total = 0
    for kind in ("natural", "lineart"):
        for s_true in (0.6, 1.0, 1.2, 1.4):
            for seed in (1, 2, 3):
                e = one(kind, seed, s_true)
                wins["M5<M0"] += e["M5"] < e["M0"]
                wins["M5<M6"] += e["M5"] < e["M6"]
                wins["M7<M6"] += e["M7"] < e["M6"]
                wins["M7<M5"] += e["M7"] < e["M5"]
                wins["M6c<M6"] += e["M6c"] < e["M6"]
                wins["M7<M0"] += e["M7"] < e["M0"]
                wins["M8o6<M6"] += e["M8o6"] < e["M6"]
                wins["M8o7<M6"] += e["M8o7"] < e["M6"]
                wins["M8o7<M8o6"] += e["M8o7"] < e["M8o6"]
                wins["M9<M6"] += e["M9"] < e["M6"]
                wins["M9<M7"] += e["M9"] < e["M7"]
                wins["M9<M0"] += e["M9"] < e["M0"]
                total += 1
    for k in keys:
        print(f"SWEEP RESULT: {k} in {wins[k]}/{total} cases")
