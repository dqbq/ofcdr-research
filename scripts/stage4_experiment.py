#!/usr/bin/env python3
"""OFCDR Stage 4 measurable-advantage experiment (v0.8 protocol).

Synthetic ground truth, factor-2 decimation, Gaussian blur family.
Methods M0 zero detail, M1 TV-TV-style post-processing (approximate,
gradient iterations), M2 OFCDR certificate projection (scaling form),
M3 Q1 least-visible detail with oracle band energy (ablation).
Mismatch: true blur s_true != assumed s0. Rejection criteria from v0.8.
Approximate solvers: results are evidence about the rules as implemented,
labelled as such; no exactness claimed.
"""
import math
import numpy as np

rng = np.random.default_rng(20270101)
N = 64
fy = 2 * math.pi * np.fft.fftfreq(N)
FX, FY = np.meshgrid(fy, fy)
R2 = FX**2 + FY**2
S0, S_TRUE = 0.8, 1.2
FAMILY_S = np.linspace(0.5, 1.5, 11)


def blur(x, s):
    return np.fft.ifft2(np.exp(-0.5 * s * s * R2) * np.fft.fft2(x)).real


def degrade(x, s):
    return blur(x, s)[::2, ::2]


def adjoint(y, s):
    up = np.zeros((N, N))
    up[::2, ::2] = y
    return blur(up, s)  # blur self-adjoint; decimation adjoint = zero-insert


def baseline(y, s=S0):
    """Min-norm consistent reconstruction R0 y via CG on A A^T."""
    # Solve (A A^T) w = y, x = A^T w. A A^T applied via degrade/adjoint.
    w = np.zeros_like(y)
    r = y - degrade(adjoint(w, s), s)
    p = r.copy()
    rs = float((r * r).sum())
    for _ in range(300):
        Ap = degrade(adjoint(p, s), s)
        alpha = rs / max(float((p * Ap).sum()), 1e-30)
        w = w + alpha * p
        r = r - alpha * Ap
        rs_new = float((r * r).sum())
        if rs_new < 1e-18:
            break
        p = r + (rs_new / rs) * p
        rs = rs_new
    return adjoint(w, s)


def family_response(z):
    return max(float(np.linalg.norm(degrade(z, s))) for s in FAMILY_S)


def tv_grad(x):
    gx = np.roll(x, -1, 1) - x
    gy = np.roll(x, -1, 0) - x
    eps = 1e-3
    wx = gx / np.sqrt(gx**2 + gy**2 + eps)
    wy = gy / np.sqrt(gx**2 + gy**2 + eps)
    return (np.roll(wx, 1, 1) - wx + np.roll(wy, 1, 0) - wy)  # -div(p) = TV gradient


def m1_tvtv(x0, y, iters=500, beta=0.5, step=0.001, lam=2.0):
    x = x0.copy()
    for _ in range(iters):
        g = tv_grad(x) + beta * tv_grad(x - x0)
        g = g + lam * adjoint(degrade(x, S0) - y, S0)
        x = x - step * g
    return x


def make_truth(kind):
    if kind == "natural":
        spec = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
        spec *= 1.0 / (1.0 + R2) ** 0.9
        x = np.fft.ifft2(spec).real
    else:  # line-art-like: sparse strokes
        x = np.zeros((N, N))
        for _ in range(14):
            r, c = rng.integers(0, N, 2)
            length, horiz = rng.integers(8, 30), rng.random() < 0.5
            for t in range(length):
                x[(r + (0 if horiz else t)) % N, (c + (t if horiz else 0)) % N] = 1.0
        x = blur(x, 0.7)
    return x / max(np.std(x), 1e-9)


def least_visible_detail(x0, x_true, energy):
    """M3 oracle-energy ablation: null-space direction minimising mean
    family visibility (eigenvector of family Gram restricted to ker A0,
    approximated by projected power iteration on the complement)."""
    z = rng.normal(size=(N, N))
    z = z - baseline(degrade(z, S0), S0)  # project to ker A0 (approx)
    for _ in range(60):
        # gradient of sum_s ||A_s z||^2, projected to ker A0; descend
        g = sum(adjoint(degrade(z, s), s) for s in FAMILY_S) / len(FAMILY_S)
        g = g - baseline(degrade(g, S0), S0)
        z = z - 0.3 * g / max(np.linalg.norm(g), 1e-12) * np.linalg.norm(z)
        z = z - baseline(degrade(z, S0), S0)
        n = np.linalg.norm(z)
        if n < 1e-12:
            break
        z = z / n
    # oracle sign + energy (ablation: separates rule from energy estimation)
    if float((z * (x_true - x0)).sum()) < 0:
        z = -z
    return energy * z


def family_agreement_detail(x0, x_true, corr_init, energy):
    """M4 candidate 3 (oracle response pattern ablation): match family
    response pattern of true detail, direction initialised from M1
    correction (no oracle sign), norm fixed to oracle energy."""
    rhat = [float(np.linalg.norm(degrade(x_true - x0, s))) for s in FAMILY_S]
    z = corr_init - baseline(degrade(corr_init, S0), S0)
    n = np.linalg.norm(z)
    z = z / max(n, 1e-12) * energy
    for _ in range(120):
        g = np.zeros_like(z)
        for s, rh in zip(FAMILY_S, rhat):
            az = degrade(z, s)
            r = float(np.linalg.norm(az))
            if r > 1e-12:
                g += 2.0 * (r - rh) / r * adjoint(az, s)
        g = g - baseline(degrade(g, S0), S0)
        z = z - 0.02 * g
        z = z - baseline(degrade(z, S0), S0)
        z = z / max(np.linalg.norm(z), 1e-12) * energy
    return z


def predicted_pattern_energy(y):
    """Spectral continuation from y only: fit radial power law on observed
    band, extrapolate detail energy + family response pattern."""
    Y = np.fft.fft2(y)
    fy2 = 2 * math.pi * np.fft.fftfreq(N // 2)
    FX2, FY2 = np.meshgrid(fy2, fy2)
    r = np.sqrt(FX2**2 + FY2**2) / 2.0  # HR angular freq of observed modes
    power = (np.abs(Y) ** 2) / (N // 2) ** 2
    mask = (r > 0.2) & (r < 1.4)
    # undo assumed blur gain on observed band
    gain = np.exp(-S0**2 * r**2)
    pcorr = power / np.maximum(gain, 1e-6)
    A = np.vstack([np.ones(mask.sum()), -np.log(r[mask])]).T
    coef, *_ = np.linalg.lstsq(A, np.log(np.maximum(pcorr[mask], 1e-12)), rcond=None)
    logc, alpha = coef
    alpha = float(np.clip(alpha, 0.0, 6.0))
    # HR spectrum model S(w)=exp(logc)*|w|^-alpha ; detail = null-space part
    # approx: total HR energy minus observed-band energy, per Parseval scaling
    R = np.sqrt(R2)
    S = np.exp(logc) * np.maximum(R, 0.05) ** (-alpha)
    S[0, 0] = 0.0
    total = float(S.sum()) / N**2 * N**2 / N**2  # sum of per-mode power / N^2 * N^2
    # per-mode power p(w)=S(w); image energy = sum p / N^2 * N^2? use ratio method:
    obs = (np.abs(Y) ** 2).sum() / (N // 2) ** 2
    # model observed energy (aliased, approx by low band) for scale calibration
    low = S.copy(); low[R > math.pi / 2] = 0.0
    scale = obs / max(float(low.sum()) / N**2 * 4, 1e-12)
    S *= scale
    detail_energy = math.sqrt(max(float(S[R > math.pi / 2].sum()) / N**2 * 4, 0.0))
    rhat = []
    for s in FAMILY_S:
        resp2 = float((S * np.exp(-s**2 * R2) * (R > math.pi / 2)).sum()) / N**2
        rhat.append(math.sqrt(max(resp2, 0.0)))
    return rhat, detail_energy


def family_agreement_predicted(x0, y, corr_init):
    rhat, energy = predicted_pattern_energy(y)
    z = corr_init - baseline(degrade(corr_init, S0), S0)
    z = z / max(np.linalg.norm(z), 1e-12) * max(energy, 1e-9)
    for _ in range(120):
        g = np.zeros_like(z)
        for s, rh in zip(FAMILY_S, rhat):
            az = degrade(z, s)
            r = float(np.linalg.norm(az))
            if r > 1e-12:
                g += 2.0 * (r - rh) / r * adjoint(az, s)
        g = g - baseline(degrade(g, S0), S0)
        z = z - 0.02 * g
        z = z - baseline(degrade(z, S0), S0)
        z = z / max(np.linalg.norm(z), 1e-12) * max(energy, 1e-9)
    return z, energy


def run(kind):
    x = make_truth(kind)
    y = degrade(x, S_TRUE) + 0.001 * rng.normal(size=(N // 2, N // 2))
    x0 = baseline(y)
    tau = 0.05 * float(np.linalg.norm(y))
    results = {}
    results["M0"] = x0
    x1 = m1_tvtv(x0, y)
    results["M1"] = x1
    corr = x1 - x0
    rho = family_response(corr)
    results["M2"] = x0 + corr * min(1.0, tau / max(rho, 1e-12))
    energy = float(np.linalg.norm(x - x0))
    z3 = least_visible_detail(x0, x, energy)
    rho3 = family_response(z3)
    results["M3"] = x0 + z3 * min(1.0, tau / max(rho3, 1e-12))
    print(f"== {kind} (s0={S0}, s_true={S_TRUE}, tau={tau:.4f}) ==")
    for name, xh in results.items():
        err = float(np.linalg.norm(xh - x))
        rho_h = family_response(xh - x0)
        print(f"{name}: ground-truth error {err:.4f} | family response {rho_h:.4f}")
    e = {k: float(np.linalg.norm(v - x)) for k, v in results.items()}
    print(f"M2 beats M1 under mismatch: {e['M2'] < e['M1']}")
    z4 = family_agreement_detail(x0, x, corr, energy)
    rho4 = family_response(z4)
    results["M4"] = x0 + z4 * min(1.0, tau / max(rho4, 1e-12))
    e["M4"] = float(np.linalg.norm(results["M4"] - x))
    print(f"M4: ground-truth error {e['M4']:.4f} | family response {family_response(results['M4'] - x0):.4f}")
    print(f"M4 beats M0 under mismatch: {e['M4'] < e['M0']}")
    z5, e_pred = family_agreement_predicted(x0, y, corr)
    rho5 = family_response(z5)
    results["M5"] = x0 + z5 * min(1.0, tau / max(rho5, 1e-12))
    e["M5"] = float(np.linalg.norm(results["M5"] - x))
    print(f"M5 predicted (no oracle, E_pred={e_pred:.2f} E_true={energy:.2f}): error {e['M5']:.4f}")
    print(f"M5 beats M0 under mismatch: {e['M5'] < e['M0']}")
    print(f"M3 beats M0 and M1 under mismatch: {e['M3'] < e['M0'] and e['M3'] < e['M1']}")
    return e


if __name__ == "__main__":
    for kind in ("natural", "lineart"):
        run(kind)
    print("Stage 4 experiment complete (approximate solvers; verdicts per v0.8 criteria).")
