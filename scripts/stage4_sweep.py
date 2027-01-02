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
    REJECTED in Report 7 (7/24 vs M6; s_hat=s0 in 24/24).
M10 Spectral s_hat diagnostic (Report 7 pre-registered spec): radial
    power spectrum of y, log P(r) = a - 2 beta log r - s^2 r^2 fit
    per grid s over r in [0.3, 2.5]; no reconstruction, no oracle.
    REJECTED in Report 8 (6/24 within 0.2; wrong frequency scale,
    alias terms ignored).
M10b Alias-aware spectral s_hat (Report 8 pre-registered spec): same
    bins, forward model log P_y(rho) = a + logsumexp over the 4 HR
    alias modes of (-2 beta log|w_k| - s^2 |w_k|^2); grid s, beta.
    REJECTED in Report 9 (9/24 within 0.2; biased high, s_eff confound).
M11 Whittle/Matérn scale (Report 9 pre-registered spec): exact alias
    variance model E|Y|^2 = C sum_k exp(-s^2|w_k|^2)(1+|w_k|^2)^-gamma
    + noise floor, Whittle NLL over all LR bins (DC excluded), C
    profiled; predicted detail energy over HR modes |w|>pi/2 sets
    alpha_hat = E_pred/||z7||, output x0 + alpha_hat z7, no cap.
    REJECTED in Report 10 (3/24 vs M6; alpha_hat > alpha* in 24/24).
M12 Exact alias-aware GP/Wiener posterior mean (Report 10 spec) with
    M11-fitted (s, gamma, C): per-mode shrinkage instead of energy
    matching along z7. Classical empirical Bayes, not a novelty claim.
    Result (Report 11): 13/24 vs M6, 15/24 vs M7; natural 12/12,
    lineart 1/12 with gamma_hat<=0.8 in 9/12 (flat-prior gain
    explosion). Neither rejection nor continuation bar met.
M13 M12 with gamma floor (Report 11 pre-registered spec): Whittle
    refit constrained to gamma in [1.0, 3.0] (1/f^2 image-spectrum
    regularity prior), then the same exact posterior mean. Tests
    whether the lineart catastrophe is the unconstrained flat
    spectrum, without touching the natural-class fit (gamma_hat
    was 1.4-2.6 there, above the floor).
    Result (Report 12): 13/24 vs M6, 15/24 vs M7; natural 12/12
    unchanged, lineart mean 49.46 vs M6 30.18 (1.64x) — fails the
    no-catastrophe guard, fitted-spectrum route closed.
M14 z7 direction-quality audit (Report 12 pre-registered spec):
    diagnostic only, ground truth used solely to measure
    rho7 = cos angle(x-x0, z7) and rhoW = cos angle(x-x0, x6-x0)
    per case, aggregated by class. Decides whether scale
    estimation or direction construction is the binding problem.
    Result (Report 13): mean rho7 natural 0.320, lineart 0.359,
    both far below the pre-registered 0.7 bar; direction, not
    scale alone, is binding. rho7 > rhoW in 20/24 but only by
    +0.019/+0.021 mean — the family-agreement iteration barely
    improves on its Wiener seed direction.
M15 direction-candidate audit (Report 13 pre-registered spec):
    diagnostic only. Per case, rho = cos angle(x-x0, d) for
    d in {z7, Wiener corr, ker-A0-projected Wiener corr (z7's
    seed before iteration), TV corr, projected TV corr, z5,
    M13 posterior direction, fixed-prior GP direction
    (s=s0, gamma=2, no fitting), oracle-GP direction
    (s=s_true, gamma=1.8; ceiling reference, natural class
    only meaningful)}. Isolates whether the iteration, the
    projection, or the seed source limits direction quality,
    and how far any direction sits from the GP ceiling.
    Result (Report 14): projected Wiener seed within 0.003/0.005 of
    rho7 (iteration adds nothing); oracle-GP ceiling 0.558 natural
    (< 0.7 bar, retired); fixed GP == z7 as direction.
M16 s-ensemble GP (Report 14 pre-registered spec): posterior mean
    averaged uniformly over s in {0.5,...,1.5}, gamma=2, C=c13;
    no s fitting, no cap. Tests whether hedging over s recovers
    direction quality without an s estimator (classical model
    averaging, not a novelty claim).
    Result (Report 15): direction bar passed both classes
    (rho16 0.379/0.439 vs rho7 0.320/0.359), guard failed
    (lineart mean err 33.815 > 1.10x M6; natural wins 6/12);
    catastrophe localised at s_true=0.6 (overshoot members).
M17 evidence-weighted s-ensemble GP (Report 15 pre-registered
    spec): same 11 members as M16, weights w_s ~ exp(-NLL_s) from
    the Whittle marginal likelihood of y under each member's alias
    variance model (gamma=2, C=c13). Proper Bayesian model
    averaging; reports max weight + weighted mean s to detect
    collapse to s-MAP selection.
    Result (Report 16): direction bar + guard passed both classes
    (rho17 0.554/0.511, natural err 30.775 vs M6 36.649, 12/12;
    lineart err 29.832, 5/12), but max weight >0.9 in 24/24 —
    declared s-MAP selection in disguise, ensemble language
    dropped. s_hat bias -0.04 natural, +0.20 lineart.
M17c certificate-capped M17 (Report 16 spec, Report 15 gate):
    x17c = capped(x0, x17-x0, tau) exactly as M6c capped M6.
    Diagnostic against a strong base; adopted only if mean err
    improves on both classes on the M18 fresh cases.
M18 fresh-case validation (Report 16 pre-registered spec):
    identical pipeline, 24 fresh cases (seeds 4-6, off-grid
    s_true in {0.7,0.9,1.1,1.3}, both classes) never used in any
    design decision. Tests whether natural 12/12 was grid/seed
    overfit; sizes lineart s_hat bias off-grid.
    Result (Report 17): natural adoption bar PASSED (12/12 vs M6,
    err 31.381 vs M6 35.082, rho17 0.468, s bias -0.033) — s-MAP
    GP adopted as natural-class base. Lineart guard FAILED fresh
    (err 31.140 > 1.10x M6, 2/12 wins, s bias +0.242). M17c cap
    class-conditional: natural 0/24 wins, lineart 16/24; universal
    cap DISPROVEN at tau=0.05||y||.
M19 misfit-gated variants (Report 17 pre-registered spec): gate
    G = [gamma13 <= 1.0] (Whittle floor hit, from y alone; fresh
    lineart 9/12 vs natural 2/12). M19a = M17c if G else M17;
    M19b = GP member at max(0.5, s_hat-0.2) if G else M17.
    Adoption judged only on 24 new untouched cases (seeds 7-9,
    s_true in {0.75,0.95,1.15,1.35}); existing 48 sanity only.
    Result (Report 18, CI 53190121186): BOTH variants passed both
    classes on fresh2; M19b lower lineart mean (26.511 vs M19a
    28.753, M17 31.498, M6 29.377; natural 31.830 = M17, gate
    0/12, 12/12 vs M6) - M19b adopted as Stage 4 base, both
    classes. Gate hits lineart 9/12, natural 0/12 on fresh2.
M20 noise robustness (Report 18 pre-registered spec): identical
    M19b pipeline, sigma_true = sigma_assumed = 0.01 (10x the
    sigma=0.001 every prior case used; algorithm told true sigma,
    so this tests noise level, not sigma mis-estimation). 24 new
    cases seeds 10-12, s_true in {0.8,1.0,1.2,1.4}, both classes.
    Pass = lineart M19b mean <= 1.10x M6 and < M17 mean, natural
    M19b mean <= 1.02x M17 and wins vs M6 >= 9/12.
    Result (Report 19, CI 53191187760): PASSED both classes.
    Lineart M19b 23.533 vs M17 26.312, M6 25.636, gate 6/12;
    natural M19b 32.111 = M17, gate 0/12, 12/12 vs M6.
M21 sigma mis-estimation (Report 19 pre-registered spec):
    sigma_true = 0.01, sigma_assumed = 0.001 (10x underestimate;
    evidence, gate fit and posterior all told the wrong sigma).
    24 new cases seeds 13-15, s_true in {0.85,1.05,1.25,1.45},
    both classes. Same pass clauses as M20. M6 regulariser is
    fixed and does not consume sigma.
    Result (Report 20, CI 53192235644): PASSED both classes.
    Lineart M19b 25.779 vs M17 28.875, M6 28.097, gate 5/12,
    11/12 vs M6; natural M19b 31.340 = M17, gate 0/12,
    12/12 vs M6.
M22 sigma overestimate (Report 20 pre-registered spec):
    sigma_true = 0.001, sigma_assumed = 0.01 (10x overestimate;
    over-damping direction). 24 new cases seeds 16-18,
    s_true in {0.65,0.95,1.20,1.45}, both classes. Same pass
    clauses as M20/M21.
    Result (Report 21, CI 53193474476): PASSED both classes.
    Lineart M19b 21.904 vs M17 26.405, M6 28.142, gate 9/12,
    12/12 vs M6; natural M19b 31.562 = M17, gate 0/12,
    12/12 vs M6.
M23 high-noise sigma underestimate (Report 21 pre-registered
    spec): sigma_true = 0.05 (50x original, 5x M20/M21),
    sigma_assumed = 0.005 (10x underestimate at high noise -
    tests Report 20 conjecture that robustness was a low-noise
    artefact). 24 new cases seeds 19-21,
    s_true in {0.7,1.0,1.3,1.5}, both classes. Same pass
    clauses as M20-M22.
    Result (Report 22, CI 53194947116): PASSED both classes.
    Lineart M19b 28.424 vs M17 29.887, M6 30.542, gate 3/12,
    8/12 vs M6; natural M19b 34.104 = M17, gate 0/12,
    12/12 vs M6. Low-noise-artefact conjecture DISPROVEN in
    strong form; lineart margin narrowed.
M24 high-noise sigma overestimate (Report 22 pre-registered
    spec): sigma_true = 0.05, sigma_assumed = 0.5 (10x
    overestimate at high noise - last corner of the sigma 2x2,
    strongest absolute over-damping). 24 new cases seeds 22-24,
    s_true in {0.75,1.05,1.25,1.45}, both classes. Same pass
    clauses as M20-M23.
    Result (Report 23, CI 53196093299): FAILED both classes.
    Lineart M19b 33.258 > 1.10x M6 (31.951), 0/12 vs M6;
    natural M19b 45.462 <= 1.02x M17 but 0/12 vs M6 (< 9/12).
    Over-damping at high noise is the sigma failure mode;
    s bias +0.358/+0.310, gate 1/12 and 3/12.
M25 joint-Whittle sigma estimation (Report 23 pre-registered
    spec): sigma_hat from y alone by minimising the Whittle
    NLL jointly over sigma in 10^(-3+0.25k), k=0..12,
    s in 0.4..1.6 step 0.1, gamma in 1.0..3.0 step 0.2, C
    profiled; sigma_hat replaces the claimed sigma_assumed
    everywhere in the M19b pipeline. 24 new cases seeds 25-27,
    s_true in {0.7,0.95,1.2,1.4}, sigma_true=0.05, claimed
    sigma 0.5 (the M24 failure regime, fresh cases). Pass =
    same clauses as M20-M24 AND sigma_hat within factor 2 of
    sigma_true in >= 18/24.
    Result (Report 24, CI 53197727562): PASSED all clauses.
    Lineart M19b 24.397 vs M17 25.870, M6 28.090, gate 3/12,
    11/12 vs M6; natural M19b 34.003 = M17, gate 0/12,
    12/12 vs M6; sigma_hat within 2x exactly 18/24 (five
    hats at the 0.001 grid floor). Estimation repairs the
    M24 over-damping failure.
M26 do-no-harm sigma estimation (Report 24 pre-registered
    spec): identical estimator/pipeline to M25 but claimed
    sigma is correct (sigma_true = sigma_claimed = 0.05) and
    sigma_hat still replaces it everywhere. 24 new cases
    seeds 28-30, s_true in {0.8,1.0,1.3,1.5}, both classes.
    Pass = same clauses as M20-M25 AND sigma_hat within
    factor 2 of sigma_true in >= 18/24.
    Result (Report 25, CI 53198857727): FAILED natural
    clause marginally. Lineart M19b 26.941 vs M17 27.278,
    M6 29.444 (pass); natural M19b 34.190 vs 1.02x M17
    = 34.165 (fail by 0.025), 11/12 vs M6; sigma_hat
    within 2x 19/24. Always-estimate is not do-no-harm.
M27 gated sigma estimation (Report 25 pre-registered spec):
    sigma_hat overrides claimed sigma only on >=4x
    disagreement (hat < claimed/4 or hat > 4x claimed),
    else claimed is kept. Two fresh blocks, sigma_true
    = 0.05: M27a claimed correct 0.05, seeds 31-33,
    s_true in {0.75,0.95,1.25,1.45}; M27b claimed wrong
    0.5, seeds 34-36, s_true in {0.85,1.05,1.35,1.5}.
    Pass = same clauses as M20-M26 in BOTH blocks AND
    sigma_hat within factor 2 in >= 18/24 per block.
    Result (Report 26, CI 53201182810): FAILED as
    pre-registered. Error clauses: M27a lineart M19b 26.110
    vs M17 27.853, M6 29.581 (pass), natural 33.580 = M17,
    12/12 vs M6 (pass); M27b natural 34.091 = M17, 12/12
    vs M6 (pass), lineart 26.671 = M17 exactly, not below
    (fail by equality; M19 gate 0/12 so M19b is M17 by
    construction). Sigma clause FAILED both blocks:
    within-2x 15/24 (M27a) and 14/24 (M27b) vs >= 18/24.
    Gate itself worked: opened 6/24 in M27a (floor hats
    only), 24/24 in M27b; do-no-harm restored (natural
    exactly M17 vs M26 +2.07%) and repair preserved.
    Diagnosis: Whittle sigma_hat is biased low, worse at
    low s_true (sharper truth: signal tail absorbs the
    noise floor; hats 0.001-0.018 at s_true <= 0.95,
    ~0.056 at s_true >= 1.25) - (s, gamma, C) confound.
M28 MAD-Laplacian gated sigma estimation (Report 26
    pre-registered spec): identical 4x disagreement gate
    and pipeline, but the hat is the classical
    Immerkaer/MAD-Laplacian estimate median|L*y|/(0.6745*6)
    from y alone (no spectral model, no confound); the
    Whittle hat is still computed and logged for bias
    comparison but never used. Two fresh blocks,
    sigma_true = 0.05: M28a claimed correct 0.05, seeds
    37-39, s_true in {0.7,0.9,1.2,1.4}; M28b claimed wrong
    0.5, seeds 40-42, s_true in {0.8,1.0,1.3,1.5}. Pass =
    in BOTH blocks: lineart M19b <= 1.10x M6 AND <= M17
    (declared spec correction: strict < is unachievable
    when the M19 gate never fires, M19b == M17 by
    construction, M27b); natural M19b <= 1.02x M17 AND
    wins vs M6 >= 9/12; MAD hat within factor 2 of
    sigma_true in >= 18/24 per block. No estimator or
    gate retuning on these cases either way.
    Result (Report 27, CI 53202906543): FAILED both
    blocks. Lineart passed (M28a M19b 24.093 vs M17
    26.660, M6 26.816; M28b 23.742 vs M17 24.816, M6
    28.317, 12/12). Natural failed the wins clause
    (M28a 34.973 vs 1.02x M17 = 35.261 mean pass but
    8/12 vs M6; M28b 39.385 vs M6 37.639, 6/12) and
    the accuracy clause (MAD hat within-2x 15/24 in
    BOTH blocks vs >= 18/24). Diagnosis: MAD hat is
    biased HIGH on natural at low s_true (0.216-0.336
    at s_true <= 0.9; signal Laplacian response is not
    sparse there), accurate on lineart (0.048-0.074).
    Mirror image of the Whittle hat (biased low).
    Neither classical point estimator identifies sigma
    in this regime - DISPROVEN for both as specified.
M29 sigma identifiability diagnostic (Report 27
    pre-registered spec): NO reconstruction, NO new
    point estimator. For 24 fresh cases (seeds 43-45,
    s_true in {0.8,1.0,1.3,1.5}, both classes,
    sigma_true = 0.05) compute the Whittle profile
    NLL(sigma) = min over (s, gamma, C) on the exact
    M25 grids, and the likelihood-ratio set
    {sigma : NLL(sigma) - NLL_min <= 1.92} (95% for
    1 dof if NLL = -log L + const). Report per case:
    MLE, CI [lo, hi] on the grid, width factor hi/lo,
    coverage of 0.05, exclusion of 0.5 (ci_hi < 0.5)
    and of 0.005 (ci_lo > 0.005), MAD hat, and whether
    the [min, max] bracket of the two biased hats
    covers 0.05. Decision fixed in advance: coverage
    >= 20/24 AND median width factor <= 4 AND 0.5
    excluded in >= 18/24 => sigma IS identifiable from
    y under this model class and the next step is a
    gated profile-CI policy (override claimed only
    when it lies outside the CI). Otherwise sigma is
    NOT point-identifiable here and the policy must be
    robust/minimax over a sigma interval, not another
    estimator. Bracket coverage is reported as a
    secondary diagnostic only; it adopts nothing.
    Result (Report 28): coverage 6/24 (natural 6/12,
    lineart 0/12), median width 1.00x, 0.5 excluded
    24/24 - coverage clause FAILED, so sigma is NOT
    point-identifiable under this model class as
    pre-registered; estimator-swap line closed.
M30 robust sigma-interval ensemble (Report 28
    pre-registered spec): no sigma estimation at all.
    Output = uniform average of the M19b reconstruction
    over the log-spaced sigma interval grid
    {0.005, 0.05, 0.5} (endpoints = the two wrong-claim
    regimes tested in M23/M24, centre = true regime).
    24 fresh cases (seeds 46-48, s_true in
    {0.75,0.95,1.25,1.45}, both classes,
    sigma_true = 0.05). Same seed re-run per grid point
    reproduces identical truth and noise. Clauses fixed
    in advance, per class: (1) mean err30 <= 1.05x mean
    err of M19b at oracle sigma 0.05 (robustness cost
    small); (2) mean err30 < mean err of M19b at
    claimed-wrong sigma 0.5 (repair); (3) lineart
    err30 < err_M6 in >= 9/12 and natural mean err30
    <= 1.02x mean err_M17 at oracle sigma (do-no-harm).
    Result (Report 29): lineart PASSED all clauses
    (err30 26.040, ratio_oracle 1.014, 12/12 vs M6);
    natural FAILED clause (1) ratio 1.062 > 1.05 and
    clause (3) 35.457 > 1.02x33.383. Uniform average
    is too blunt: the wrong 0.5 member pulls natural
    reconstructions. Interval idea survives only in
    lineart; not adopted as the sigma policy.
M31 minimax-regret sigma-interval weights (Report 29
    pre-registered spec, the Report 28 fail-fork):
    still no sigma estimation. Candidates x_a = M19b
    at assumed sigma_a in {0.005, 0.05, 0.5}. Choose
    simplex weights w minimising worst-case regret
    max_b ||sum_a w_a x_a - x_b||^2 over scenarios b
    (grid step 0.05 over the simplex, deterministic;
    x_b is the scenario-b reconstruction, so the term
    is the excess squared error vs that scenario's own
    output). Uniform w = M30 is in the feasible set,
    so M31 worst-case regret <= M30's by construction
    (PROVEN, finite grid). 24 fresh cases (seeds
    49-51, s_true in {0.7,0.9,1.2,1.4}, both classes,
    sigma_true = 0.05). Same clauses as M30, per
    class: (1) mean err31 <= 1.05x oracle; (2) mean
    err31 < wrong-0.5 mean; (3) lineart err31 < M6
    in >= 9/12, natural mean err31 <= 1.02x M17
    oracle. Pass both classes => adopt as sigma
    policy, move to formula-level prior-art audit.
    Fail => interval-robust sigma policy closed;
    next is the prior-art audit on what stands.
M32 sigma-asymmetry crossover test (Report 30
    pre-registered spec, Theorem 10): fixed GP member
    at s=s_true, gamma=2, C=c13 from oracle-sigma run;
    only assumed sigma varies {0.005, 0.05, 0.5} with
    sigma_true=0.05 (variance factor r=100 both ways).
    Predictor: Theorem 10 excess difference summed
    over alias groups, weights ||Pa||^2/(d(t+1)),
    t=q/d, q=C*sum_k exp(-s^2 w2)(1+w2)^-2,
    ||Pa||^2=sum_k (4C g_k (1+w2)^-2)^2, d=32^2*0.05^2.
    24 fresh cases seeds 52-54, s_true in
    {0.75,0.95,1.25,1.45}, both classes. Pass: per-class
    mean err_over^2-err_under^2 sign = predicted sign
    in both classes AND per-case sign agreement >=15/24.
M33 mode-wise sigma hedge (Report 31 pre-registered
    spec, Theorem 10 consequence): same fixed GP member
    frame as M32, sigma_true=0.05, nominal 0.05. Per
    alias group, assumed noise variance d_hat = d/100
    if t=q/d>1 (underestimate: cheaper error direction
    on signal-dominated modes) else d_hat=100*d, with
    q=C*sum_k exp(-s^2 w2)(1+w2)^-2, d=32^2*0.05^2.
    Competitors: global under (0.005), global over
    (0.5), oracle (0.05). 24 fresh cases seeds 55-57,
    s_true in {0.8,1.0,1.3,1.5}, both classes. Pass
    per class: (1) mean err33 < mean err_under AND
    mean err33 < mean err_over; (2) err33 < best
    global extreme in >=9/12; (3) mean err33 <=
    1.05x mean err_oracle. Fail any class => mode-wise
    hedge DISPROVEN as specified, no threshold retune.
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


def m10_spectral_s(y):
    """Report 7 spec: estimate s_true from y spectrum alone."""
    n = y.shape[0]
    fy = 2 * ex.math.pi * np.fft.fftfreq(n)
    FX, FY = np.meshgrid(fy, fy)
    r = np.sqrt(FX**2 + FY**2).ravel()
    power = (np.abs(np.fft.fft2(y))**2).ravel()
    keep = (r >= 0.3) & (r <= 2.5) & (power > 0)
    r, logp = r[keep], np.log(power[keep])
    best = None
    for s in np.arange(0.40, 1.601, 0.05):
        # logp + s^2 r^2 = a - 2 beta log r  (linear in a, beta)
        A = np.column_stack([np.ones_like(r), -2.0 * np.log(r)])
        coef, *_ = np.linalg.lstsq(A, logp + s * s * r * r, rcond=None)
        sse = float(((A @ coef - (logp + s * s * r * r))**2).sum())
        if best is None or sse < best[0]:
            best = (sse, float(s), float(coef[1]))
    _, s_hat, beta_hat = best
    return s_hat, beta_hat


def m10b_alias_s(y):
    """Report 8 spec: alias-aware spectral s estimate from y alone."""
    n = y.shape[0]  # LR size; HR is 2n
    fy = 2 * ex.math.pi * np.fft.fftfreq(n)
    FX, FY = np.meshgrid(fy, fy)
    rho = np.sqrt(FX**2 + FY**2).ravel()
    power = (np.abs(np.fft.fft2(y))**2).ravel()
    keep = (rho >= 0.3) & (rho <= 2.5) & (power > 0)
    # HR alias modes per LR bin: per axis w in {rho_axis/2, rho_axis/2 +- pi}
    def axis_alias(v):
        a = v / 2.0
        b = a + ex.math.pi
        b = np.where(b > ex.math.pi, b - 2 * ex.math.pi, b)
        return a, b
    ax0, ax1 = axis_alias(FX.ravel()[keep])
    ay0, ay1 = axis_alias(FY.ravel()[keep])
    w2 = np.column_stack([ax0**2 + ay0**2, ax0**2 + ay1**2,
                          ax1**2 + ay0**2, ax1**2 + ay1**2])
    logw2 = np.log(np.maximum(w2, 1e-12))
    logp = np.log(power[keep])
    best = None
    for s in np.arange(0.40, 1.601, 0.05):
        base = -s * s * w2
        for beta in np.arange(0.0, 2.001, 0.05):
            terms = base - beta * logw2  # -2 beta log|w| = -beta log w2
            m = terms.max(axis=1)
            model = m + np.log(np.exp(terms - m[:, None]).sum(axis=1))
            resid = logp - model
            resid = resid - resid.mean()  # fit intercept a
            sse = float((resid**2).sum())
            if best is None or sse < best[0]:
                best = (sse, float(s), float(beta))
    _, s_hat, beta_hat = best
    return s_hat, beta_hat


def m11_whittle_scale(y, z, gamma_min=0.0, sigma=0.001):
    """Report 9 spec: Whittle/Matérn fit on y, detail-energy scale."""
    n = y.shape[0]  # LR size; HR is 2n
    fy = 2 * ex.math.pi * np.fft.fftfreq(n)
    FX, FY = np.meshgrid(fy, fy)

    def axis_alias(v):
        a = v / 2.0
        b = a + ex.math.pi
        b = np.where(b > ex.math.pi, b - 2 * ex.math.pi, b)
        return a, b

    ax0, ax1 = axis_alias(FX.ravel())
    ay0, ay1 = axis_alias(FY.ravel())
    w2 = np.column_stack([ax0**2 + ay0**2, ax0**2 + ay1**2,
                          ax1**2 + ay0**2, ax1**2 + ay1**2])
    power = (np.abs(np.fft.fft2(y))**2).ravel()
    keep = power >= 0
    keep[0] = False  # DC bin
    w2, power = w2[keep], power[keep]
    noise = float(n * n) * sigma**2  # E|FFT(noise)|^2

    def profile_nll(v):
        # minimise sum log(C v + d) + P/(C v + d) over log C (golden section)
        lo, hi = -20.0, 20.0
        gr = (ex.math.sqrt(5.0) - 1.0) / 2.0
        c1, c2 = hi - gr * (hi - lo), lo + gr * (hi - lo)

        def nll(log_c):
            var = ex.math.exp(log_c) * v + noise
            return float((np.log(var) + power / var).sum())

        f1, f2 = nll(c1), nll(c2)
        for _ in range(60):
            if f1 < f2:
                hi, c2, f2 = c2, c1, f1
                c1 = hi - gr * (hi - lo)
                f1 = nll(c1)
            else:
                lo, c1, f1 = c1, c2, f2
                c2 = lo + gr * (hi - lo)
                f2 = nll(c2)
        log_c = 0.5 * (lo + hi)
        return nll(log_c), ex.math.exp(log_c)

    best = None
    for s in np.arange(0.40, 1.601, 0.05):
        gauss = np.exp(-s * s * w2)
        for gamma in np.arange(gamma_min, 3.001, 0.1):
            v = (gauss * (1.0 + w2) ** (-gamma)).sum(axis=1)
            nll, c_hat = profile_nll(v)
            if best is None or nll < best[0]:
                best = (nll, float(s), float(gamma), c_hat)
    _, s_hat, gamma_hat, c_hat = best
    # Detail energy: HR modes |w| > pi/2, C_HR = 16 C (decimation FFT),
    # spatial norm^2 = sum |X_k|^2 / N^2 with N = 2n.
    spec = 16.0 * c_hat * (1.0 + ex.R2) ** (-gamma_hat)
    detail2 = float(spec[np.sqrt(ex.R2) > ex.math.pi / 2].sum()) / (2 * n) ** 2
    e_pred = ex.math.sqrt(max(detail2, 0.0))
    alpha_hat = e_pred / max(float(np.linalg.norm(z)), 1e-12)
    return s_hat, gamma_hat, alpha_hat, e_pred, c_hat


def m12_posterior(y, s_hat, gamma_hat, c_hat, sigma=0.001):
    """Report 10 spec: exact alias-aware GP/Wiener posterior mean with
    the M11-fitted (s, gamma, C). HR alias indices for LR bin i are
    {i, i+32} per axis; Y = (1/4) sum_k g_k X_k + noise, prior
    E|X_k|^2 = 16 C (1+|w_k|^2)^-gamma, g_k = exp(-s^2 |w_k|^2 / 2).
    X_hat_k = P_k (g_k/4) Y / ((1/16) sum_j g_j^2 P_j + d)."""
    n = y.shape[0]
    noise = float(n * n) * sigma**2
    Y = np.fft.fft2(y)
    idx = [np.arange(n), np.arange(n) + n]  # alias HR indices per axis
    X = np.zeros((ex.N, ex.N), dtype=complex)
    # w2/g/P per alias combination, shape (2, 2, n, n)
    w2 = np.stack([np.stack([ex.R2[np.ix_(idx[a], idx[b])]
                              for b in range(2)]) for a in range(2)])
    g = np.exp(-0.5 * s_hat * s_hat * w2)
    P = 16.0 * c_hat * (1.0 + w2) ** (-gamma_hat)
    denom = (g * g * P).sum(axis=(0, 1)) / 16.0 + noise
    for a in range(2):
        for b in range(2):
            X[np.ix_(idx[a], idx[b])] = P[a, b] * (0.25 * g[a, b]) / denom * Y
    return np.fft.ifft2(X).real


def m25_sigma_hat(y):
    """Report 23 spec: joint Whittle sigma estimate from y alone.

    Minimises sum log(var) + P/var over sigma on a generic
    quarter-decade grid 10^(-3+0.25k), k=0..12, s step 0.1,
    gamma step 0.2 with gamma >= 1.0 floor, C profiled by
    golden section per (sigma, s, gamma) exactly as M11.
    Classical empirical-Bayes noise estimation; the question is
    identifiability against the signal spectrum, not novelty.
    """
    n = y.shape[0]
    fy = 2 * ex.math.pi * np.fft.fftfreq(n)
    FX, FY = np.meshgrid(fy, fy)

    def axis_alias(v):
        a = v / 2.0
        b = a + ex.math.pi
        b = np.where(b > ex.math.pi, b - 2 * ex.math.pi, b)
        return a, b

    ax0, ax1 = axis_alias(FX.ravel())
    ay0, ay1 = axis_alias(FY.ravel())
    w2 = np.column_stack([ax0**2 + ay0**2, ax0**2 + ay1**2,
                          ax1**2 + ay0**2, ax1**2 + ay1**2])
    power = (np.abs(np.fft.fft2(y))**2).ravel()
    keep = np.ones_like(power, dtype=bool)
    keep[0] = False  # DC bin
    w2, power = w2[keep], power[keep]

    def profile_nll(v, noise):
        lo, hi = -20.0, 20.0
        gr = (ex.math.sqrt(5.0) - 1.0) / 2.0
        c1, c2 = hi - gr * (hi - lo), lo + gr * (hi - lo)

        def nll(log_c):
            var = ex.math.exp(log_c) * v + noise
            return float((np.log(var) + power / var).sum())

        f1, f2 = nll(c1), nll(c2)
        for _ in range(40):
            if f1 < f2:
                hi, c2, f2 = c2, c1, f1
                c1 = hi - gr * (hi - lo)
                f1 = nll(c1)
            else:
                lo, c1, f1 = c1, c2, f2
                c2 = lo + gr * (hi - lo)
                f2 = nll(c2)
        return nll(0.5 * (lo + hi))

    best = None
    for k in range(13):
        sigma_cand = 10.0 ** (-3.0 + 0.25 * k)
        noise = float(n * n) * sigma_cand**2
        for s in np.arange(0.40, 1.601, 0.1):
            gauss = np.exp(-s * s * w2)
            for gamma in np.arange(1.0, 3.001, 0.2):
                v = (gauss * (1.0 + w2) ** (-gamma)).sum(axis=1)
                nll = profile_nll(v, noise)
                if best is None or nll < best[0]:
                    best = (nll, float(sigma_cand), float(s),
                            float(gamma))
    _, sigma_hat, s_hat, gamma_hat = best
    return sigma_hat, s_hat, gamma_hat


def m28_mad_sigma_hat(y):
    """Report 26 spec: MAD-Laplacian sigma estimate from y alone.

    Classical Immerkaer-style estimator: for white noise of std
    sigma, the Laplacian response L*y with
    L = [[1,-2,1],[-2,4,-2],[1,-2,1]] has std sigma*||L||_F
    = 6*sigma, so median|L*y| / (0.6745*6) estimates sigma
    robustly where signal Laplacian response is sparse (edges)
    or blurred away. No spectral model, hence no (s, gamma, C)
    confound of the M25 Whittle estimator. Classical; the
    question is bias in this degradation regime, not novelty.
    """
    lap = (y[:-2, :-2] - 2.0 * y[:-2, 1:-1] + y[:-2, 2:]
           - 2.0 * y[1:-1, :-2] + 4.0 * y[1:-1, 1:-1]
           - 2.0 * y[1:-1, 2:]
           + y[2:, :-2] - 2.0 * y[2:, 1:-1] + y[2:, 2:])
    return float(np.median(np.abs(lap)) / (0.6745 * 6.0))


def m29_sigma_profile(y):
    """Report 27 spec: Whittle profile NLL over sigma.

    Identical grids and C-profiling to m25_sigma_hat, but
    returns the full profile [(sigma, min NLL)] instead of
    only the argmin, so the likelihood-ratio set measures
    whether sigma is identifiable at all once (s, gamma, C)
    are free nuisance parameters. Diagnostic only.
    """
    n = y.shape[0]
    fy = 2 * ex.math.pi * np.fft.fftfreq(n)
    FX, FY = np.meshgrid(fy, fy)

    def axis_alias(v):
        a = v / 2.0
        b = a + ex.math.pi
        b = np.where(b > ex.math.pi, b - 2 * ex.math.pi, b)
        return a, b

    ax0, ax1 = axis_alias(FX.ravel())
    ay0, ay1 = axis_alias(FY.ravel())
    w2 = np.column_stack([ax0**2 + ay0**2, ax0**2 + ay1**2,
                          ax1**2 + ay0**2, ax1**2 + ay1**2])
    power = (np.abs(np.fft.fft2(y))**2).ravel()
    keep = np.ones_like(power, dtype=bool)
    keep[0] = False  # DC bin
    w2, power = w2[keep], power[keep]

    def profile_nll(v, noise):
        lo, hi = -20.0, 20.0
        gr = (ex.math.sqrt(5.0) - 1.0) / 2.0
        c1, c2 = hi - gr * (hi - lo), lo + gr * (hi - lo)

        def nll(log_c):
            var = ex.math.exp(log_c) * v + noise
            return float((np.log(var) + power / var).sum())

        f1, f2 = nll(c1), nll(c2)
        for _ in range(40):
            if f1 < f2:
                hi, c2, f2 = c2, c1, f1
                c1 = hi - gr * (hi - lo)
                f1 = nll(c1)
            else:
                lo, c1, f1 = c1, c2, f2
                c2 = lo + gr * (hi - lo)
                f2 = nll(c2)
        return nll(0.5 * (lo + hi))

    profile = []
    for k in range(13):
        sigma_cand = 10.0 ** (-3.0 + 0.25 * k)
        noise = float(n * n) * sigma_cand**2
        best = None
        for s in np.arange(0.40, 1.601, 0.1):
            gauss = np.exp(-s * s * w2)
            for gamma in np.arange(1.0, 3.001, 0.2):
                v = (gauss * (1.0 + w2) ** (-gamma)).sum(axis=1)
                val = profile_nll(v, noise)
                if best is None or val < best:
                    best = val
        profile.append((float(sigma_cand), float(best)))
    return profile


def one(kind, seed, s_true, sigma=0.001, sigma_assumed=None,
        estimate_sigma=False):
    if sigma_assumed is None:
        sigma_assumed = sigma
    ex.rng = np.random.default_rng(seed)
    ex.S_TRUE = s_true
    x = ex.make_truth(kind)
    y = ex.degrade(x, s_true) + sigma * ex.rng.normal(size=(ex.N // 2, ex.N // 2))
    sigma_hat = None
    if estimate_sigma:
        sigma_hat, s25, gamma25 = m25_sigma_hat(y)
        print(f"  M25 {kind} seed={seed} s_true={s_true}: "
              f"sigma_claimed={sigma_assumed} "
              f"sigma_hat={sigma_hat:.5f} s25={s25:.2f} "
              f"gamma25={gamma25:.2f}")
        if estimate_sigma == "gated4mad":
            # M28 (Report 26): gate on the MAD-Laplacian hat;
            # Whittle hat above is logged only, for bias
            # comparison on the same fresh cases.
            mad_hat = m28_mad_sigma_hat(y)
            print(f"  M28 {kind} seed={seed} s_true={s_true}: "
                  f"sigma_claimed={sigma_assumed} "
                  f"mad_hat={mad_hat:.5f} "
                  f"whittle_hat={sigma_hat:.5f}")
            sigma_hat = mad_hat
            if sigma_hat < sigma_assumed / 4.0 or \
                    sigma_hat > 4.0 * sigma_assumed:
                print(f"  M28 gate OPEN {kind} seed={seed}: "
                      f"using mad_hat={sigma_hat:.5f}")
                sigma_assumed = sigma_hat
            else:
                print(f"  M28 gate closed {kind} seed={seed}: "
                      f"keeping claimed {sigma_assumed}")
        elif estimate_sigma == "gated4":
            # M27 (Report 25): override claimed sigma only on
            # >=4x disagreement; else keep the claimed value.
            if sigma_hat < sigma_assumed / 4.0 or \
                    sigma_hat > 4.0 * sigma_assumed:
                print(f"  M27 gate OPEN {kind} seed={seed}: "
                      f"using sigma_hat={sigma_hat:.5f}")
                sigma_assumed = sigma_hat
            else:
                print(f"  M27 gate closed {kind} seed={seed}: "
                      f"keeping claimed {sigma_assumed}")
        else:
            sigma_assumed = sigma_hat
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
    e["sigma_hat"] = sigma_hat if sigma_hat is not None else -1.0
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
    s10, beta10 = m10_spectral_s(y)
    e["M10_s_hat"] = s10
    print(f"  M10 {kind} seed={seed} s_true={s_true}: s_hat={s10:.2f} "
          f"beta_hat={beta10:.3f} abs_err={abs(s10 - s_true):.2f} "
          f"within0.2={abs(s10 - s_true) <= 0.2}")
    s10b, beta10b = m10b_alias_s(y)
    e["M10b_s_hat"] = s10b
    print(f"  M10b {kind} seed={seed} s_true={s_true}: s_hat={s10b:.2f} "
          f"beta_hat={beta10b:.3f} abs_err={abs(s10b - s_true):.2f} "
          f"within0.2={abs(s10b - s_true) <= 0.2}")
    s11, gamma11, alpha11, e11, c11 = m11_whittle_scale(y, z7, sigma=sigma_assumed)
    e["M11"] = float(np.linalg.norm(x0 + alpha11 * z7 - x))
    print(f"  M11 {kind} seed={seed} s_true={s_true}: s_hat={s11:.2f} "
          f"gamma_hat={gamma11:.2f} alpha_hat={alpha11:.3f} "
          f"alpha*_M7={a7:.3f} E_pred={e11:.3f} err_M11={e['M11']:.3f} "
          f"M11<M6={e['M11'] < e['M6']} M11<M7={e['M11'] < e['M7']}")
    x12 = m12_posterior(y, s11, gamma11, c11, sigma=sigma_assumed)
    e["M12"] = float(np.linalg.norm(x12 - x))
    print(f"  M12 {kind} seed={seed} s_true={s_true}: err_M12={e['M12']:.3f} "
          f"err_M6={e['M6']:.3f} err_M7={e['M7']:.3f} "
          f"M12<M6={e['M12'] < e['M6']} M12<M7={e['M12'] < e['M7']}")
    s13, gamma13, _a13, _e13, c13 = m11_whittle_scale(y, z7, gamma_min=1.0, sigma=sigma_assumed)
    x13 = m12_posterior(y, s13, gamma13, c13, sigma=sigma_assumed)
    e["M13"] = float(np.linalg.norm(x13 - x))
    print(f"  M13 {kind} seed={seed} s_true={s_true}: s_hat={s13:.2f} "
          f"gamma_hat={gamma13:.2f} err_M13={e['M13']:.3f} "
          f"err_M6={e['M6']:.3f} err_M7={e['M7']:.3f} "
          f"M13<M6={e['M13'] < e['M6']} M13<M7={e['M13'] < e['M7']}")
    resid = x - x0
    rho7 = float((resid * z7).sum()) / max(
        float(np.linalg.norm(resid) * np.linalg.norm(z7)), 1e-12)
    rho_w = float((resid * (x6 - x0)).sum()) / max(
        float(np.linalg.norm(resid) * np.linalg.norm(x6 - x0)), 1e-12)
    e["rho7"], e["rhoW"] = rho7, rho_w
    e["gamma13"] = gamma13
    print(f"  M14 {kind} seed={seed} s_true={s_true}: rho7={rho7:.3f} "
          f"rhoW={rho_w:.3f} norm_resid={float(np.linalg.norm(resid)):.3f} "
          f"alpha*_M7={a7:.3f} cap_M7={cap_scale(z7, tau):.3f} "
          f"gamma13={gamma13:.2f} floor_hit={gamma13 <= 1.0}")
    # M15: direction-candidate audit (diagnostic only, Report 13 spec)
    def rho_of(d):
        return float((resid * d).sum()) / max(
            float(np.linalg.norm(resid) * np.linalg.norm(d)), 1e-12)

    def proj(d):
        return d - ex.baseline(ex.degrade(d, ex.S0), ex.S0)

    dirs = {
        "z7": z7,
        "wiener": x6 - x0,
        "wiener_proj": proj(x6 - x0),
        "tv": corr,
        "tv_proj": proj(corr),
        "z5": z5,
        "m13": x13 - x0,
        "fixed_gp": m12_posterior(y, ex.S0, 2.0, c13, sigma=sigma_assumed) - x0,
        "oracle_gp": m12_posterior(y, s_true, 1.8, c13, sigma=sigma_assumed) - x0,
    }
    rhos = {k: rho_of(d) for k, d in dirs.items()}
    e["rhos15"] = rhos
    print(f"  M15 {kind} seed={seed} s_true={s_true}: "
          + " ".join(f"{k}={v:.3f}" for k, v in rhos.items()))
    # M16: s-ensemble GP (Report 14 spec)
    x_fixed = m12_posterior(y, ex.S0, 2.0, c13, sigma=sigma_assumed)
    x16 = np.mean([m12_posterior(y, float(s), 2.0, c13, sigma=sigma_assumed)
                   for s in np.arange(0.5, 1.51, 0.1)], axis=0)
    e["M16"] = float(np.linalg.norm(x16 - x))
    e["Mfixed"] = float(np.linalg.norm(x_fixed - x))
    e["rho16"] = rho_of(x16 - x0)
    print(f"  M16 {kind} seed={seed} s_true={s_true}: "
          f"err_M16={e['M16']:.3f} err_fixed={e['Mfixed']:.3f} "
          f"err_M6={e['M6']:.3f} err_M7={e['M7']:.3f} "
          f"rho16={e['rho16']:.3f} rho7={rho7:.3f} "
          f"M16<M6={e['M16'] < e['M6']} M16<fixed={e['M16'] < e['Mfixed']}")
    # M17: evidence-weighted s-ensemble GP (Report 15 spec)
    members = [m12_posterior(y, float(s), 2.0, c13, sigma=sigma_assumed)
               for s in np.arange(0.5, 1.51, 0.1)]
    s_grid = np.arange(0.5, 1.51, 0.1)
    n = y.shape[0]
    noise = float(n * n) * sigma_assumed**2
    idx = [np.arange(n), np.arange(n) + n]
    w2 = np.stack([np.stack([ex.R2[np.ix_(idx[a], idx[b])]
                              for b in range(2)]) for a in range(2)])
    power = (np.abs(np.fft.fft2(y))**2)
    keep = np.ones_like(power, dtype=bool)
    keep[0, 0] = False  # DC bin
    nlls = []
    for s in s_grid:
        var = c13 * (np.exp(-float(s)**2 * w2)
                     * (1.0 + w2) ** (-2.0)).sum(axis=(0, 1)) + noise
        nlls.append(float((np.log(var[keep])
                           + power[keep] / var[keep]).sum()))
    nlls = np.array(nlls)
    wts = np.exp(-(nlls - nlls.min()))
    wts = wts / wts.sum()
    x17 = np.tensordot(wts, np.array(members), axes=1)
    e["M17"] = float(np.linalg.norm(x17 - x))
    e["rho17"] = rho_of(x17 - x0)
    e["w17_max"] = float(wts.max())
    e["s17_mean"] = float((wts * s_grid).sum())
    print(f"  M17 {kind} seed={seed} s_true={s_true}: "
          f"err_M17={e['M17']:.3f} err_M16={e['M16']:.3f} "
          f"err_fixed={e['Mfixed']:.3f} err_M6={e['M6']:.3f} "
          f"rho17={e['rho17']:.3f} rho16={e['rho16']:.3f} "
          f"max_w={e['w17_max']:.3f} s_mean={e['s17_mean']:.3f} "
          f"M17<M6={e['M17'] < e['M6']} M17<fixed={e['M17'] < e['Mfixed']}")
    # M17c: certificate-capped M17 (Report 16 spec)
    x17c = capped(x0, x17 - x0, tau)
    e["M17c"] = float(np.linalg.norm(x17c - x))
    e["cap17"] = cap_scale(x17 - x0, tau)
    print(f"  M17c {kind} seed={seed} s_true={s_true}: "
          f"err_M17c={e['M17c']:.3f} err_M17={e['M17']:.3f} "
          f"cap_scale={e['cap17']:.3f} "
          f"M17c<M17={e['M17c'] < e['M17']}")
    # M19: misfit-gated variants (Report 17 spec). Gate from y
    # alone: gamma13 floor hit. s_hat = MAP grid point (weights
    # collapse, Report 16); shrink member is two grid steps down.
    gate = gamma13 <= 1.0
    e["gate19"] = gate
    e["s_true"] = s_true
    x19a = x17c if gate else x17
    idx_map = int(np.argmin(nlls))
    x19b = members[max(0, idx_map - 2)] if gate else x17
    e["M19a"] = float(np.linalg.norm(x19a - x))
    e["M19b"] = float(np.linalg.norm(x19b - x))
    e["_x19b"] = x19b
    e["_x_true"] = x
    e["_y"] = y
    e["_c13"] = c13
    print(f"  M19 {kind} seed={seed} s_true={s_true}: gate={gate} "
          f"gamma13={gamma13:.2f} s_map={float(s_grid[idx_map]):.2f} "
          f"err_M19a={e['M19a']:.3f} err_M19b={e['M19b']:.3f} "
          f"err_M17={e['M17']:.3f} err_M6={e['M6']:.3f} "
          f"M19a<M6={e['M19a'] < e['M6']} M19b<M6={e['M19b'] < e['M6']}")
    return e


if __name__ == "__main__":
    keys = ("M5<M0", "M5<M6", "M7<M6", "M7<M5", "M6c<M6", "M7<M0",
            "M8o6<M6", "M8o7<M6", "M8o7<M8o6", "M9<M6", "M9<M7", "M9<M0",
            "M11<M6", "M11<M7", "M11<M0",
            "M12<M6", "M12<M7", "M12<M0",
            "M13<M6", "M13<M7", "M13<M0")
    wins = dict.fromkeys(keys, 0)
    total = 0
    m10_within = 0
    m10_by_strue = {}
    m10b_within = 0
    m10b_by_strue = {}
    rho_by_kind = {}
    rhos15_by_kind = {}
    m16_by_kind = {}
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
                wins["M11<M6"] += e["M11"] < e["M6"]
                wins["M11<M7"] += e["M11"] < e["M7"]
                wins["M11<M0"] += e["M11"] < e["M0"]
                wins["M12<M6"] += e["M12"] < e["M6"]
                wins["M12<M7"] += e["M12"] < e["M7"]
                wins["M12<M0"] += e["M12"] < e["M0"]
                wins["M13<M6"] += e["M13"] < e["M6"]
                wins["M13<M7"] += e["M13"] < e["M7"]
                wins["M13<M0"] += e["M13"] < e["M0"]
                m10_within += abs(e["M10_s_hat"] - s_true) <= 0.2
                m10_by_strue.setdefault(s_true, []).append(e["M10_s_hat"])
                m10b_within += abs(e["M10b_s_hat"] - s_true) <= 0.2
                m10b_by_strue.setdefault(s_true, []).append(e["M10b_s_hat"])
                rho_by_kind.setdefault(kind, []).append(
                    (e["rho7"], e["rhoW"], e["gamma13"] <= 1.0))
                rhos15_by_kind.setdefault(kind, []).append(e["rhos15"])
                m16_by_kind.setdefault(kind, []).append(e)
                total += 1
    for k in keys:
        print(f"SWEEP RESULT: {k} in {wins[k]}/{total} cases")
    print(f"SWEEP RESULT: M10 |s_hat-s_true|<=0.2 in {m10_within}/{total} cases")
    for s_true in sorted(m10_by_strue):
        vals = m10_by_strue[s_true]
        print(f"SWEEP RESULT: M10 mean s_hat at s_true={s_true}: "
              f"{sum(vals) / len(vals):.3f} (n={len(vals)})")
    print(f"SWEEP RESULT: M10b |s_hat-s_true|<=0.2 in {m10b_within}/{total} cases")
    for s_true in sorted(m10b_by_strue):
        vals = m10b_by_strue[s_true]
        print(f"SWEEP RESULT: M10b mean s_hat at s_true={s_true}: "
              f"{sum(vals) / len(vals):.3f} (n={len(vals)})")
    for kind in sorted(rho_by_kind):
        vals = rho_by_kind[kind]
        print(f"SWEEP RESULT: M14 {kind} mean rho7="
              f"{sum(v[0] for v in vals) / len(vals):.3f} "
              f"min rho7={min(v[0] for v in vals):.3f} "
              f"mean rhoW={sum(v[1] for v in vals) / len(vals):.3f} "
              f"gamma floor-hit {sum(v[2] for v in vals)}/{len(vals)}")
    for kind in sorted(rhos15_by_kind):
        vals = rhos15_by_kind[kind]
        for name in vals[0]:
            mean_rho = sum(v[name] for v in vals) / len(vals)
            wins7 = sum(v[name] > v["z7"] for v in vals)
            print(f"SWEEP RESULT: M15 {kind} {name} mean rho="
                  f"{mean_rho:.3f} rho>rho7 in {wins7}/{len(vals)}")
    for kind in sorted(m16_by_kind):
        vals = m16_by_kind[kind]
        n = len(vals)
        print(f"SWEEP RESULT: M16 {kind} mean err="
              f"{sum(v['M16'] for v in vals) / n:.3f} "
              f"mean err_fixed={sum(v['Mfixed'] for v in vals) / n:.3f} "
              f"mean err_M6={sum(v['M6'] for v in vals) / n:.3f} "
              f"mean err_M7={sum(v['M7'] for v in vals) / n:.3f} "
              f"mean rho16={sum(v['rho16'] for v in vals) / n:.3f} "
              f"M16<M6 in {sum(v['M16'] < v['M6'] for v in vals)}/{n} "
              f"M16<fixed in {sum(v['M16'] < v['Mfixed'] for v in vals)}/{n}")
        print(f"SWEEP RESULT: M17 {kind} mean err="
              f"{sum(v['M17'] for v in vals) / n:.3f} "
              f"mean err_M16={sum(v['M16'] for v in vals) / n:.3f} "
              f"mean err_fixed={sum(v['Mfixed'] for v in vals) / n:.3f} "
              f"mean err_M6={sum(v['M6'] for v in vals) / n:.3f} "
              f"mean rho17={sum(v['rho17'] for v in vals) / n:.3f} "
              f"M17<M6 in {sum(v['M17'] < v['M6'] for v in vals)}/{n} "
              f"M17<fixed in {sum(v['M17'] < v['Mfixed'] for v in vals)}/{n} "
              f"max_w>0.9 in {sum(v['w17_max'] > 0.9 for v in vals)}/{n}")
        print(f"SWEEP RESULT: M17c {kind} mean err="
              f"{sum(v['M17c'] for v in vals) / n:.3f} "
              f"mean err_M17={sum(v['M17'] for v in vals) / n:.3f} "
              f"mean cap_scale={sum(v['cap17'] for v in vals) / n:.3f} "
              f"M17c<M17 in {sum(v['M17c'] < v['M17'] for v in vals)}/{n}")
    # M18: fresh-case validation (Report 16 spec) — seeds 4-6,
    # off-grid s_true, identical pipeline via one().
    fresh_by_kind = {}
    for kind in ("natural", "lineart"):
        for s_true in (0.7, 0.9, 1.1, 1.3):
            for seed in (4, 5, 6):
                e = one(kind, seed, s_true)
                e["s_true"] = s_true
                fresh_by_kind.setdefault(kind, []).append(e)
    for kind in sorted(fresh_by_kind):
        vals = fresh_by_kind[kind]
        n = len(vals)
        print(f"SWEEP RESULT: M18-fresh M17 {kind} mean err="
              f"{sum(v['M17'] for v in vals) / n:.3f} "
              f"mean err_M6={sum(v['M6'] for v in vals) / n:.3f} "
              f"mean err_fixed={sum(v['Mfixed'] for v in vals) / n:.3f} "
              f"mean rho17={sum(v['rho17'] for v in vals) / n:.3f} "
              f"M17<M6 in {sum(v['M17'] < v['M6'] for v in vals)}/{n} "
              f"M17<fixed in {sum(v['M17'] < v['Mfixed'] for v in vals)}/{n} "
              f"max_w>0.9 in {sum(v['w17_max'] > 0.9 for v in vals)}/{n} "
              f"mean s_bias="
              f"{sum(v['s17_mean'] - v['s_true'] for v in vals) / n:+.3f}")
        print(f"SWEEP RESULT: M18-fresh M17c {kind} mean err="
              f"{sum(v['M17c'] for v in vals) / n:.3f} "
              f"mean err_M17={sum(v['M17'] for v in vals) / n:.3f} "
              f"mean cap_scale={sum(v['cap17'] for v in vals) / n:.3f} "
              f"M17c<M17 in {sum(v['M17c'] < v['M17'] for v in vals)}/{n}")

    def m19_summary(label, by_kind):
        for kind in sorted(by_kind):
            vals = by_kind[kind]
            n = len(vals)
            for name in ("M19a", "M19b"):
                print(f"SWEEP RESULT: {label} {name} {kind} "
                      f"gate_hits={sum(v['gate19'] for v in vals)}/{n} "
                      f"mean err={sum(v[name] for v in vals) / n:.3f} "
                      f"mean err_M17={sum(v['M17'] for v in vals) / n:.3f} "
                      f"mean err_M6={sum(v['M6'] for v in vals) / n:.3f} "
                      f"mean err_fixed="
                      f"{sum(v['Mfixed'] for v in vals) / n:.3f} "
                      f"{name}<M6 in "
                      f"{sum(v[name] < v['M6'] for v in vals)}/{n} "
                      f"{name}<M17 in "
                      f"{sum(v[name] < v['M17'] for v in vals)}/{n} "
                      f"mean s_bias="
                      f"{sum(v['s17_mean'] - v['s_true'] for v in vals) / n:+.3f}")

    # M19 sanity on existing cases (adoption NOT judged here).
    m19_summary("M19-design", m16_by_kind)
    m19_summary("M19-fresh18", fresh_by_kind)
    # M19 validation: 24 new untouched cases (Report 17 spec).
    fresh2_by_kind = {}
    for kind in ("natural", "lineart"):
        for s_true in (0.75, 0.95, 1.15, 1.35):
            for seed in (7, 8, 9):
                e = one(kind, seed, s_true)
                fresh2_by_kind.setdefault(kind, []).append(e)
    m19_summary("M19-fresh2", fresh2_by_kind)
    for kind in sorted(fresh2_by_kind):
        vals = fresh2_by_kind[kind]
        n = len(vals)
        print(f"SWEEP RESULT: M19-fresh2 M17 {kind} mean err="
              f"{sum(v['M17'] for v in vals) / n:.3f} "
              f"mean err_M6={sum(v['M6'] for v in vals) / n:.3f} "
              f"mean err_fixed={sum(v['Mfixed'] for v in vals) / n:.3f} "
              f"mean rho17={sum(v['rho17'] for v in vals) / n:.3f} "
              f"M17<M6 in {sum(v['M17'] < v['M6'] for v in vals)}/{n} "
              f"max_w>0.9 in {sum(v['w17_max'] > 0.9 for v in vals)}/{n} "
              f"mean s_bias="
              f"{sum(v['s17_mean'] - v['s_true'] for v in vals) / n:+.3f}")

    # M20: noise robustness, sigma=0.01 (Report 18 spec).
    m20_by_kind = {}
    for kind in ("natural", "lineart"):
        for s_true in (0.8, 1.0, 1.2, 1.4):
            for seed in (10, 11, 12):
                e = one(kind, seed, s_true, sigma=0.01)
                m20_by_kind.setdefault(kind, []).append(e)
    m19_summary("M20-sigma0.01", m20_by_kind)

    # M21: sigma mis-estimation, true 0.01 assumed 0.001
    # (Report 19 spec).
    m21_by_kind = {}
    for kind in ("natural", "lineart"):
        for s_true in (0.85, 1.05, 1.25, 1.45):
            for seed in (13, 14, 15):
                e = one(kind, seed, s_true, sigma=0.01,
                        sigma_assumed=0.001)
                m21_by_kind.setdefault(kind, []).append(e)
    m19_summary("M21-sigma-under10x", m21_by_kind)

    # M22: sigma overestimate, true 0.001 assumed 0.01
    # (Report 20 spec).
    m22_by_kind = {}
    for kind in ("natural", "lineart"):
        for s_true in (0.65, 0.95, 1.20, 1.45):
            for seed in (16, 17, 18):
                e = one(kind, seed, s_true, sigma=0.001,
                        sigma_assumed=0.01)
                m22_by_kind.setdefault(kind, []).append(e)
    m19_summary("M22-sigma-over10x", m22_by_kind)

    # M23: high-noise sigma underestimate, true 0.05 assumed
    # 0.005 (Report 21 spec).
    m23_by_kind = {}
    for kind in ("natural", "lineart"):
        for s_true in (0.7, 1.0, 1.3, 1.5):
            for seed in (19, 20, 21):
                e = one(kind, seed, s_true, sigma=0.05,
                        sigma_assumed=0.005)
                m23_by_kind.setdefault(kind, []).append(e)
    m19_summary("M23-sigma005-under10x", m23_by_kind)

    # M24: high-noise sigma overestimate, true 0.05 assumed
    # 0.5 (Report 22 spec).
    m24_by_kind = {}
    for kind in ("natural", "lineart"):
        for s_true in (0.75, 1.05, 1.25, 1.45):
            for seed in (22, 23, 24):
                e = one(kind, seed, s_true, sigma=0.05,
                        sigma_assumed=0.5)
                m24_by_kind.setdefault(kind, []).append(e)
    m19_summary("M24-sigma005-over10x", m24_by_kind)

    # M25: joint-Whittle sigma estimation replacing claimed
    # sigma=0.5 at sigma_true=0.05 (Report 23 spec).
    m25_by_kind = {}
    for kind in ("natural", "lineart"):
        for s_true in (0.7, 0.95, 1.2, 1.4):
            for seed in (25, 26, 27):
                e = one(kind, seed, s_true, sigma=0.05,
                        sigma_assumed=0.5, estimate_sigma=True)
                m25_by_kind.setdefault(kind, []).append(e)
    m19_summary("M25-sigma-est", m25_by_kind)
    all25 = [v for vals in m25_by_kind.values() for v in vals]
    within2 = sum(0.025 <= v["sigma_hat"] <= 0.10 for v in all25)
    print(f"SWEEP RESULT: M25-sigma-est sigma_hat within2x "
          f"{within2}/{len(all25)} "
          f"hats={sorted(round(v['sigma_hat'], 5) for v in all25)}")

    # M26: do-no-harm sigma estimation, claimed sigma correct
    # at 0.05, sigma_hat still replaces it (Report 24 spec).
    m26_by_kind = {}
    for kind in ("natural", "lineart"):
        for s_true in (0.8, 1.0, 1.3, 1.5):
            for seed in (28, 29, 30):
                e = one(kind, seed, s_true, sigma=0.05,
                        sigma_assumed=0.05, estimate_sigma=True)
                m26_by_kind.setdefault(kind, []).append(e)
    m19_summary("M26-sigma-est-donoharm", m26_by_kind)
    all26 = [v for vals in m26_by_kind.values() for v in vals]
    within2_26 = sum(0.025 <= v["sigma_hat"] <= 0.10 for v in all26)
    print(f"SWEEP RESULT: M26-sigma-est-donoharm sigma_hat within2x "
          f"{within2_26}/{len(all26)} "
          f"hats={sorted(round(v['sigma_hat'], 5) for v in all26)}")

    # M27a: gated sigma estimation, claimed correct 0.05
    # (Report 25 spec). Gate factor 4.
    m27a_by_kind = {}
    for kind in ("natural", "lineart"):
        for s_true in (0.75, 0.95, 1.25, 1.45):
            for seed in (31, 32, 33):
                e = one(kind, seed, s_true, sigma=0.05,
                        sigma_assumed=0.05,
                        estimate_sigma="gated4")
                m27a_by_kind.setdefault(kind, []).append(e)
    m19_summary("M27a-gated-claimed-correct", m27a_by_kind)
    all27a = [v for vals in m27a_by_kind.values() for v in vals]
    within2_27a = sum(0.025 <= v["sigma_hat"] <= 0.10
                      for v in all27a)
    print(f"SWEEP RESULT: M27a-gated-claimed-correct sigma_hat "
          f"within2x {within2_27a}/{len(all27a)} "
          f"hats={sorted(round(v['sigma_hat'], 5) for v in all27a)}")

    # M27b: gated sigma estimation, claimed wrong 0.5
    # (Report 25 spec). Gate factor 4.
    m27b_by_kind = {}
    for kind in ("natural", "lineart"):
        for s_true in (0.85, 1.05, 1.35, 1.5):
            for seed in (34, 35, 36):
                e = one(kind, seed, s_true, sigma=0.05,
                        sigma_assumed=0.5,
                        estimate_sigma="gated4")
                m27b_by_kind.setdefault(kind, []).append(e)
    m19_summary("M27b-gated-claimed-wrong", m27b_by_kind)
    all27b = [v for vals in m27b_by_kind.values() for v in vals]
    within2_27b = sum(0.025 <= v["sigma_hat"] <= 0.10
                      for v in all27b)
    print(f"SWEEP RESULT: M27b-gated-claimed-wrong sigma_hat "
          f"within2x {within2_27b}/{len(all27b)} "
          f"hats={sorted(round(v['sigma_hat'], 5) for v in all27b)}")

    # M28a: MAD-Laplacian gated sigma estimation, claimed
    # correct 0.05 (Report 26 spec). Gate factor 4.
    m28a_by_kind = {}
    for kind in ("natural", "lineart"):
        for s_true in (0.7, 0.9, 1.2, 1.4):
            for seed in (37, 38, 39):
                e = one(kind, seed, s_true, sigma=0.05,
                        sigma_assumed=0.05,
                        estimate_sigma="gated4mad")
                m28a_by_kind.setdefault(kind, []).append(e)
    m19_summary("M28a-mad-gated-claimed-correct", m28a_by_kind)
    all28a = [v for vals in m28a_by_kind.values() for v in vals]
    within2_28a = sum(0.025 <= v["sigma_hat"] <= 0.10
                      for v in all28a)
    print(f"SWEEP RESULT: M28a-mad-gated-claimed-correct "
          f"mad_hat within2x {within2_28a}/{len(all28a)} "
          f"hats={sorted(round(v['sigma_hat'], 5) for v in all28a)}")

    # M28b: MAD-Laplacian gated sigma estimation, claimed
    # wrong 0.5 (Report 26 spec). Gate factor 4.
    m28b_by_kind = {}
    for kind in ("natural", "lineart"):
        for s_true in (0.8, 1.0, 1.3, 1.5):
            for seed in (40, 41, 42):
                e = one(kind, seed, s_true, sigma=0.05,
                        sigma_assumed=0.5,
                        estimate_sigma="gated4mad")
                m28b_by_kind.setdefault(kind, []).append(e)
    m19_summary("M28b-mad-gated-claimed-wrong", m28b_by_kind)
    all28b = [v for vals in m28b_by_kind.values() for v in vals]
    within2_28b = sum(0.025 <= v["sigma_hat"] <= 0.10
                      for v in all28b)
    print(f"SWEEP RESULT: M28b-mad-gated-claimed-wrong "
          f"mad_hat within2x {within2_28b}/{len(all28b)} "
          f"hats={sorted(round(v['sigma_hat'], 5) for v in all28b)}")

    # M29: sigma identifiability diagnostic (Report 27
    # spec). No reconstruction; profile likelihood only.
    m29_rows = []
    for kind in ("natural", "lineart"):
        for s_true in (0.8, 1.0, 1.3, 1.5):
            for seed in (43, 44, 45):
                ex.rng = np.random.default_rng(seed)
                ex.S_TRUE = s_true
                x29 = ex.make_truth(kind)
                y29 = ex.degrade(x29, s_true) + 0.05 * \
                    ex.rng.normal(size=(ex.N // 2, ex.N // 2))
                prof = m29_sigma_profile(y29)
                nll_min = min(v for _, v in prof)
                mle = min(prof, key=lambda t: t[1])[0]
                ci = [sg for sg, v in prof
                      if v - nll_min <= 1.92]
                lo29, hi29 = min(ci), max(ci)
                mad29 = m28_mad_sigma_hat(y29)
                row = {
                    "kind": kind, "s_true": s_true,
                    "seed": seed, "mle": mle,
                    "lo": lo29, "hi": hi29,
                    "width": hi29 / lo29,
                    "covers": lo29 <= 0.05 <= hi29,
                    "excl_hi": hi29 < 0.5,
                    "excl_lo": lo29 > 0.005,
                    "mad": mad29,
                    "bracket": min(mle, mad29) <= 0.05
                    <= max(mle, mad29),
                }
                m29_rows.append(row)
                print(f"  M29 {kind} seed={seed} "
                      f"s_true={s_true}: mle={mle:.5f} "
                      f"ci=[{lo29:.5f},{hi29:.5f}] "
                      f"width={row['width']:.2f}x "
                      f"covers={row['covers']} "
                      f"excl0.5={row['excl_hi']} "
                      f"excl0.005={row['excl_lo']} "
                      f"mad={mad29:.5f} "
                      f"bracket={row['bracket']}")
    widths29 = sorted(r["width"] for r in m29_rows)
    med29 = 0.5 * (widths29[11] + widths29[12])
    print(f"SWEEP RESULT: M29-identifiability "
          f"covers {sum(r['covers'] for r in m29_rows)}/24 "
          f"median_width {med29:.2f}x "
          f"max_width {widths29[-1]:.2f}x "
          f"excl0.5 {sum(r['excl_hi'] for r in m29_rows)}/24 "
          f"excl0.005 {sum(r['excl_lo'] for r in m29_rows)}/24 "
          f"bracket_covers "
          f"{sum(r['bracket'] for r in m29_rows)}/24")
    for kind in ("natural", "lineart"):
        rows_k = [r for r in m29_rows if r["kind"] == kind]
        w_k = sorted(r["width"] for r in rows_k)
        print(f"SWEEP RESULT: M29-identifiability {kind} "
              f"covers {sum(r['covers'] for r in rows_k)}/12 "
              f"median_width {0.5 * (w_k[5] + w_k[6]):.2f}x "
              f"excl0.5 {sum(r['excl_hi'] for r in rows_k)}/12 "
              f"bracket_covers "
              f"{sum(r['bracket'] for r in rows_k)}/12")

    # M30: robust sigma-interval ensemble (Report 28
    # spec). Average M19b over sigma in {0.005,0.05,0.5};
    # no sigma estimation. Same seed per grid point
    # reproduces identical truth/noise in one().
    m30_rows = []
    for kind in ("natural", "lineart"):
        for s_true in (0.75, 0.95, 1.25, 1.45):
            for seed in (46, 47, 48):
                members30 = {}
                for sg in (0.005, 0.05, 0.5):
                    members30[sg] = one(
                        kind, seed, s_true, sigma=0.05,
                        sigma_assumed=sg)
                x30 = np.mean(
                    [members30[sg]["_x19b"]
                     for sg in (0.005, 0.05, 0.5)], axis=0)
                x_true30 = members30[0.05]["_x_true"]
                row30 = {
                    "kind": kind,
                    "err30": float(np.linalg.norm(
                        x30 - x_true30)),
                    "err_oracle": members30[0.05]["M19b"],
                    "err_wrong": members30[0.5]["M19b"],
                    "err_low": members30[0.005]["M19b"],
                    "err_m6": members30[0.05]["M6"],
                    "err_m17_oracle":
                        members30[0.05]["M17"],
                }
                m30_rows.append(row30)
                print(f"  M30 {kind} seed={seed} "
                      f"s_true={s_true}: "
                      f"err30={row30['err30']:.3f} "
                      f"oracle={row30['err_oracle']:.3f} "
                      f"wrong0.5={row30['err_wrong']:.3f} "
                      f"low0.005={row30['err_low']:.3f} "
                      f"M6={row30['err_m6']:.3f} "
                      f"M17oracle="
                      f"{row30['err_m17_oracle']:.3f}")
    for kind in ("natural", "lineart"):
        rows30 = [r for r in m30_rows if r["kind"] == kind]
        n30 = len(rows30)
        mean30 = {k: sum(r[k] for r in rows30) / n30
                  for k in ("err30", "err_oracle",
                            "err_wrong", "err_low",
                            "err_m6", "err_m17_oracle")}
        print(f"SWEEP RESULT: M30-interval {kind} "
              f"mean err30={mean30['err30']:.3f} "
              f"oracle={mean30['err_oracle']:.3f} "
              f"ratio_oracle="
              f"{mean30['err30'] / mean30['err_oracle']:.3f} "
              f"wrong0.5={mean30['err_wrong']:.3f} "
              f"low0.005={mean30['err_low']:.3f} "
              f"M6={mean30['err_m6']:.3f} "
              f"M17oracle={mean30['err_m17_oracle']:.3f} "
              f"err30<M6 in "
              f"{sum(r['err30'] < r['err_m6'] for r in rows30)}"
              f"/{n30} err30<wrong in "
              f"{sum(r['err30'] < r['err_wrong'] for r in rows30)}"
              f"/{n30}")

    # M31: minimax-regret sigma-interval weights
    # (Report 29 spec). No sigma estimation; weights
    # chosen from member geometry alone, no truth.
    m31_rows = []
    for kind in ("natural", "lineart"):
        for s_true in (0.7, 0.9, 1.2, 1.4):
            for seed in (49, 50, 51):
                members31 = {}
                for sg in (0.005, 0.05, 0.5):
                    members31[sg] = one(
                        kind, seed, s_true, sigma=0.05,
                        sigma_assumed=sg)
                xs31 = [members31[sg]["_x19b"]
                        for sg in (0.005, 0.05, 0.5)]
                # Gram matrix of members; regret of w vs
                # scenario b is ||Xw - x_b||^2 via Gram.
                gram = np.array(
                    [[float((a * b).sum()) for b in xs31]
                     for a in xs31])
                best_w, best_regret = None, None
                steps = 20
                for i in range(steps + 1):
                    for j in range(steps + 1 - i):
                        k = steps - i - j
                        w = np.array([i, j, k]) / steps
                        regrets = [
                            float(w @ gram @ w
                                  - 2.0 * (gram @ w)[b]
                                  + gram[b, b])
                            for b in range(3)]
                        worst = max(regrets)
                        if best_regret is None or \
                                worst < best_regret:
                            best_regret = worst
                            best_w = w
                x31 = sum(float(best_w[a]) * xs31[a]
                          for a in range(3))
                x_true31 = members31[0.05]["_x_true"]
                row31 = {
                    "kind": kind,
                    "err31": float(np.linalg.norm(
                        x31 - x_true31)),
                    "err_oracle": members31[0.05]["M19b"],
                    "err_wrong": members31[0.5]["M19b"],
                    "err_low": members31[0.005]["M19b"],
                    "err_m6": members31[0.05]["M6"],
                    "err_m17_oracle":
                        members31[0.05]["M17"],
                    "w": best_w,
                }
                m31_rows.append(row31)
                print(f"  M31 {kind} seed={seed} "
                      f"s_true={s_true}: "
                      f"err31={row31['err31']:.3f} "
                      f"oracle={row31['err_oracle']:.3f} "
                      f"wrong0.5={row31['err_wrong']:.3f} "
                      f"low0.005={row31['err_low']:.3f} "
                      f"M6={row31['err_m6']:.3f} "
                      f"M17oracle="
                      f"{row31['err_m17_oracle']:.3f} "
                      f"w=({best_w[0]:.2f},"
                      f"{best_w[1]:.2f},{best_w[2]:.2f})")
    for kind in ("natural", "lineart"):
        rows31 = [r for r in m31_rows if r["kind"] == kind]
        n31 = len(rows31)
        mean31 = {k: sum(r[k] for r in rows31) / n31
                  for k in ("err31", "err_oracle",
                            "err_wrong", "err_low",
                            "err_m6", "err_m17_oracle")}
        wmean = sum(r["w"] for r in rows31) / n31
        print(f"SWEEP RESULT: M31-minimax {kind} "
              f"mean err31={mean31['err31']:.3f} "
              f"oracle={mean31['err_oracle']:.3f} "
              f"ratio_oracle="
              f"{mean31['err31'] / mean31['err_oracle']:.3f} "
              f"wrong0.5={mean31['err_wrong']:.3f} "
              f"low0.005={mean31['err_low']:.3f} "
              f"M6={mean31['err_m6']:.3f} "
              f"M17oracle={mean31['err_m17_oracle']:.3f} "
              f"err31<M6 in "
              f"{sum(r['err31'] < r['err_m6'] for r in rows31)}"
              f"/{n31} err31<wrong in "
              f"{sum(r['err31'] < r['err_wrong'] for r in rows31)}"
              f"/{n31} mean_w=({wmean[0]:.3f},"
              f"{wmean[1]:.3f},{wmean[2]:.3f})")

    # M32: Theorem 10 crossover prediction (Report 30
    # spec). Fixed GP member, only assumed sigma varies.
    m32_rows = []
    for kind in ("natural", "lineart"):
        for s_true in (0.75, 0.95, 1.25, 1.45):
            for seed in (52, 53, 54):
                base32 = one(kind, seed, s_true, sigma=0.05,
                             sigma_assumed=0.05)
                y32, c32 = base32["_y"], base32["_c13"]
                x_true32 = base32["_x_true"]
                errs32 = {}
                for sg in (0.005, 0.05, 0.5):
                    x32 = m12_posterior(y32, s_true, 2.0, c32,
                                        sigma=sg)
                    errs32[sg] = float(np.linalg.norm(
                        x32 - x_true32))
                n32 = y32.shape[0]
                idx32 = [np.arange(n32), np.arange(n32) + n32]
                w2_32 = np.stack([np.stack(
                    [ex.R2[np.ix_(idx32[a], idx32[b])]
                     for b in range(2)]) for a in range(2)])
                g32 = np.exp(-0.5 * s_true * s_true * w2_32)
                q32 = c32 * (g32 * g32
                             * (1.0 + w2_32) ** (-2.0)).sum(
                                 axis=(0, 1))
                pa32 = (4.0 * c32 * g32
                        * (1.0 + w2_32) ** (-2.0))
                pa2_32 = (pa32 * pa32).sum(axis=(0, 1))
                d32 = float(n32 * n32) * 0.05 ** 2
                t32 = q32 / d32
                r32 = 100.0
                wgt32 = pa2_32 / (d32 * (t32 + 1.0))
                pred32 = float((wgt32 * (
                    1.0 / (t32 + r32) ** 2
                    - 1.0 / (r32 * t32 + 1.0) ** 2)).sum())
                realised32 = errs32[0.5] ** 2 - errs32[0.005] ** 2
                row32 = {"kind": kind, "pred": pred32,
                         "realised": realised32,
                         "err_over": errs32[0.5],
                         "err_under": errs32[0.005],
                         "err_oracle": errs32[0.05],
                         "agree": (pred32 > 0) == (realised32 > 0)}
                m32_rows.append(row32)
                print(f"  M32 {kind} seed={seed} "
                      f"s_true={s_true}: "
                      f"err_over={errs32[0.5]:.3f} "
                      f"err_under={errs32[0.005]:.3f} "
                      f"err_oracle={errs32[0.05]:.3f} "
                      f"pred_sign={'+' if pred32 > 0 else '-'} "
                      f"realised={realised32:.2f} "
                      f"agree={row32['agree']}")
    agree32 = sum(r["agree"] for r in m32_rows)
    for kind in ("natural", "lineart"):
        rows32 = [r for r in m32_rows if r["kind"] == kind]
        n32c = len(rows32)
        mean32 = {k: sum(r[k] for r in rows32) / n32c
                  for k in ("err_over", "err_under",
                            "err_oracle", "realised")}
        pred_mean32 = sum(r["pred"] for r in rows32) / n32c
        print(f"SWEEP RESULT: M32-crossover {kind} "
              f"mean err_over={mean32['err_over']:.3f} "
              f"err_under={mean32['err_under']:.3f} "
              f"err_oracle={mean32['err_oracle']:.3f} "
              f"mean_realised_diff={mean32['realised']:.2f} "
              f"pred_sign={'+' if pred_mean32 > 0 else '-'} "
              f"class_sign_match="
              f"{(pred_mean32 > 0) == (mean32['realised'] > 0)} "
              f"agree={sum(r['agree'] for r in rows32)}/{n32c}")
    print(f"SWEEP RESULT: M32-crossover overall "
          f"sign_agreement={agree32}/{len(m32_rows)}")

    # M33: mode-wise sigma hedge (Report 31 spec).
    # Per alias group d_hat = d/100 if t>1 else 100*d.
    m33_rows = []
    for kind in ("natural", "lineart"):
        for s_true in (0.8, 1.0, 1.3, 1.5):
            for seed in (55, 56, 57):
                base33 = one(kind, seed, s_true, sigma=0.05,
                             sigma_assumed=0.05)
                y33, c33 = base33["_y"], base33["_c13"]
                x_true33 = base33["_x_true"]
                n33 = y33.shape[0]
                idx33 = [np.arange(n33), np.arange(n33) + n33]
                w2_33 = np.stack([np.stack(
                    [ex.R2[np.ix_(idx33[a], idx33[b])]
                     for b in range(2)]) for a in range(2)])
                g33 = np.exp(-0.5 * s_true * s_true * w2_33)
                P33 = 16.0 * c33 * (1.0 + w2_33) ** (-2.0)
                q33 = c33 * (g33 * g33
                             * (1.0 + w2_33) ** (-2.0)).sum(
                                 axis=(0, 1))
                d33 = float(n33 * n33) * 0.05 ** 2
                t33 = q33 / d33
                d_hat33 = np.where(t33 > 1.0, d33 / 100.0,
                                   100.0 * d33)
                Y33 = np.fft.fft2(y33)
                denom33 = (g33 * g33 * P33).sum(
                    axis=(0, 1)) / 16.0 + d_hat33
                X33 = np.zeros((ex.N, ex.N), dtype=complex)
                for a in range(2):
                    for b in range(2):
                        X33[np.ix_(idx33[a], idx33[b])] = (
                            P33[a, b] * (0.25 * g33[a, b])
                            / denom33 * Y33)
                x33 = np.fft.ifft2(X33).real
                err33 = float(np.linalg.norm(x33 - x_true33))
                errs33 = {}
                for sg in (0.005, 0.05, 0.5):
                    xg33 = m12_posterior(y33, s_true, 2.0, c33,
                                         sigma=sg)
                    errs33[sg] = float(np.linalg.norm(
                        xg33 - x_true33))
                frac_hi33 = float((t33 > 1.0).mean())
                row33 = {"kind": kind, "err33": err33,
                         "err_under": errs33[0.005],
                         "err_oracle": errs33[0.05],
                         "err_over": errs33[0.5]}
                m33_rows.append(row33)
                print(f"  M33 {kind} seed={seed} "
                      f"s_true={s_true}: err33={err33:.3f} "
                      f"err_under={errs33[0.005]:.3f} "
                      f"err_over={errs33[0.5]:.3f} "
                      f"err_oracle={errs33[0.05]:.3f} "
                      f"frac_t_gt_1={frac_hi33:.3f}")
    for kind in ("natural", "lineart"):
        rows33 = [r for r in m33_rows if r["kind"] == kind]
        n33c = len(rows33)
        mean33 = {k: sum(r[k] for r in rows33) / n33c
                  for k in ("err33", "err_under",
                            "err_oracle", "err_over")}
        wins33 = sum(r["err33"] < min(r["err_under"],
                                      r["err_over"])
                     for r in rows33)
        print(f"SWEEP RESULT: M33-modewise {kind} "
              f"mean err33={mean33['err33']:.3f} "
              f"err_under={mean33['err_under']:.3f} "
              f"err_over={mean33['err_over']:.3f} "
              f"err_oracle={mean33['err_oracle']:.3f} "
              f"ratio_oracle="
              f"{mean33['err33'] / mean33['err_oracle']:.3f} "
              f"wins_vs_best_global={wins33}/{n33c}")

    # M34: hedge dose + centre misspecification (Report 32
    # spec). Arms: (a) r=4, centre sigma0=0.05 (true);
    # (b) r=100, centre 0.005 (10x under); (c) r=100,
    # centre 0.5 (10x over). t computed with nominal d0,
    # as a practitioner would. d_hat = d0/r if t>1 else
    # r*d0. Fresh seeds 58-60.
    m34_rows = []
    for kind in ("natural", "lineart"):
        for s_true in (0.8, 1.0, 1.3, 1.5):
            for seed in (58, 59, 60):
                base34 = one(kind, seed, s_true, sigma=0.05,
                             sigma_assumed=0.05)
                y34, c34 = base34["_y"], base34["_c13"]
                x_true34 = base34["_x_true"]
                n34 = y34.shape[0]
                idx34 = [np.arange(n34), np.arange(n34) + n34]
                w2_34 = np.stack([np.stack(
                    [ex.R2[np.ix_(idx34[a], idx34[b])]
                     for b in range(2)]) for a in range(2)])
                g34 = np.exp(-0.5 * s_true * s_true * w2_34)
                P34 = 16.0 * c34 * (1.0 + w2_34) ** (-2.0)
                q34 = c34 * (g34 * g34
                             * (1.0 + w2_34) ** (-2.0)).sum(
                                 axis=(0, 1))
                Y34 = np.fft.fft2(y34)
                sig34 = (g34 * g34 * P34).sum(axis=(0, 1)) / 16.0

                def hedge34(sigma0, r):
                    d0 = float(n34 * n34) * sigma0 ** 2
                    t = q34 / d0
                    d_hat = np.where(t > 1.0, d0 / r, r * d0)
                    denom = sig34 + d_hat
                    X = np.zeros((ex.N, ex.N), dtype=complex)
                    for a in range(2):
                        for b in range(2):
                            X[np.ix_(idx34[a], idx34[b])] = (
                                P34[a, b] * (0.25 * g34[a, b])
                                / denom * Y34)
                    x = np.fft.ifft2(X).real
                    return float(np.linalg.norm(x - x_true34))

                errs34 = {}
                for sg in (0.005, 0.05, 0.5):
                    xg34 = m12_posterior(y34, s_true, 2.0, c34,
                                         sigma=sg)
                    errs34[sg] = float(np.linalg.norm(
                        xg34 - x_true34))
                row34 = {"kind": kind,
                         "err_a": hedge34(0.05, 4.0),
                         "err_b": hedge34(0.005, 100.0),
                         "err_c": hedge34(0.5, 100.0),
                         "err_under": errs34[0.005],
                         "err_oracle": errs34[0.05],
                         "err_over": errs34[0.5]}
                m34_rows.append(row34)
                print(f"  M34 {kind} seed={seed} "
                      f"s_true={s_true}: "
                      f"err_a_r4={row34['err_a']:.3f} "
                      f"err_b_centreUnder={row34['err_b']:.3f} "
                      f"err_c_centreOver={row34['err_c']:.3f} "
                      f"err_under={errs34[0.005]:.3f} "
                      f"err_over={errs34[0.5]:.3f} "
                      f"err_oracle={errs34[0.05]:.3f}")
    for kind in ("natural", "lineart"):
        rows34 = [r for r in m34_rows if r["kind"] == kind]
        n34c = len(rows34)
        for arm in ("err_a", "err_b", "err_c"):
            mean34 = {k: sum(r[k] for r in rows34) / n34c
                      for k in (arm, "err_under",
                                "err_oracle", "err_over")}
            wt34 = sum(r[arm] <= min(r["err_under"],
                                     r["err_over"]) + 1e-9
                       for r in rows34)
            print(f"SWEEP RESULT: M34-hedge {kind} {arm} "
                  f"mean {arm}={mean34[arm]:.3f} "
                  f"err_under={mean34['err_under']:.3f} "
                  f"err_over={mean34['err_over']:.3f} "
                  f"err_oracle={mean34['err_oracle']:.3f} "
                  f"ratio_oracle="
                  f"{mean34[arm] / mean34['err_oracle']:.3f} "
                  f"wins_or_ties_vs_best_global={wt34}/{n34c}")

    # M35: centre-free hedge (Report 33 spec). Centre
    # d_c estimated from y alone: mean(|Y|^2 - q) over
    # lowest-decile (arm a) / lowest-quartile (arm b) q
    # modes; no nominal sigma0 anywhere. Hedge r=4
    # (M34a dose): d_hat = d_c/4 if q > d_c else 4*d_c.
    # Fresh seeds 61-63.
    m35_rows = []
    for kind in ("natural", "lineart"):
        for s_true in (0.8, 1.0, 1.3, 1.5):
            for seed in (61, 62, 63):
                base35 = one(kind, seed, s_true, sigma=0.05,
                             sigma_assumed=0.05)
                y35, c35 = base35["_y"], base35["_c13"]
                x_true35 = base35["_x_true"]
                n35 = y35.shape[0]
                idx35 = [np.arange(n35), np.arange(n35) + n35]
                w2_35 = np.stack([np.stack(
                    [ex.R2[np.ix_(idx35[a], idx35[b])]
                     for b in range(2)]) for a in range(2)])
                g35 = np.exp(-0.5 * s_true * s_true * w2_35)
                P35 = 16.0 * c35 * (1.0 + w2_35) ** (-2.0)
                q35 = c35 * (g35 * g35
                             * (1.0 + w2_35) ** (-2.0)).sum(
                                 axis=(0, 1))
                Y35 = np.fft.fft2(y35)
                sig35 = (g35 * g35 * P35).sum(axis=(0, 1)) / 16.0
                d_true35 = float(n35 * n35) * 0.05 ** 2
                resid35 = (np.abs(Y35) ** 2 - q35).ravel()
                order35 = np.argsort(q35.ravel())

                def hedge35(frac):
                    k = max(1, int(round(frac * resid35.size)))
                    d_c = float(resid35[order35[:k]].mean())
                    d_c = max(d_c, 1e-12)
                    d_hat = np.where(q35 > d_c, d_c / 4.0,
                                     4.0 * d_c)
                    denom = sig35 + d_hat
                    X = np.zeros((ex.N, ex.N), dtype=complex)
                    for a in range(2):
                        for b in range(2):
                            X[np.ix_(idx35[a], idx35[b])] = (
                                P35[a, b] * (0.25 * g35[a, b])
                                / denom * Y35)
                    x = np.fft.ifft2(X).real
                    return (float(np.linalg.norm(x - x_true35)),
                            d_c / d_true35)

                err_a35, ratio_a35 = hedge35(0.10)
                err_b35, ratio_b35 = hedge35(0.25)
                errs35 = {}
                for sg in (0.005, 0.05, 0.5):
                    xg35 = m12_posterior(y35, s_true, 2.0, c35,
                                         sigma=sg)
                    errs35[sg] = float(np.linalg.norm(
                        xg35 - x_true35))
                row35 = {"kind": kind,
                         "err_a": err_a35,
                         "err_b": err_b35,
                         "ratio_a": ratio_a35,
                         "ratio_b": ratio_b35,
                         "err_under": errs35[0.005],
                         "err_oracle": errs35[0.05],
                         "err_over": errs35[0.5]}
                m35_rows.append(row35)
                print(f"  M35 {kind} seed={seed} "
                      f"s_true={s_true}: "
                      f"err_a_decile={err_a35:.3f} "
                      f"centre_ratio_a={ratio_a35:.3f} "
                      f"err_b_quartile={err_b35:.3f} "
                      f"centre_ratio_b={ratio_b35:.3f} "
                      f"err_under={errs35[0.005]:.3f} "
                      f"err_over={errs35[0.5]:.3f} "
                      f"err_oracle={errs35[0.05]:.3f}")
    for kind in ("natural", "lineart"):
        rows35 = [r for r in m35_rows if r["kind"] == kind]
        n35c = len(rows35)
        for arm, rkey in (("err_a", "ratio_a"),
                          ("err_b", "ratio_b")):
            mean35 = {k: sum(r[k] for r in rows35) / n35c
                      for k in (arm, "err_under",
                                "err_oracle", "err_over")}
            wt35 = sum(r[arm] <= min(r["err_under"],
                                     r["err_over"]) + 1e-9
                       for r in rows35)
            centre_ok35 = sum(0.25 <= r[rkey] <= 4.0
                              for r in rows35)
            print(f"SWEEP RESULT: M35-centrefree {kind} {arm} "
                  f"mean {arm}={mean35[arm]:.3f} "
                  f"err_under={mean35['err_under']:.3f} "
                  f"err_over={mean35['err_over']:.3f} "
                  f"err_oracle={mean35['err_oracle']:.3f} "
                  f"ratio_oracle="
                  f"{mean35[arm] / mean35['err_oracle']:.3f} "
                  f"wins_or_ties_vs_best_global={wt35}/{n35c} "
                  f"centre_within_4x={centre_ok35}/{n35c}")

    # M36: two-parameter spectrum-fit centre (Report 34
    # spec). E|Y|^2 = a*q + d_c fit by OLS on q-decile bin
    # means; arm a all 10 bins, arm b lowest 5 bins.
    # Intercept d_c is the centre; hedge r=4 as M35.
    # Fresh seeds 64-66.
    m36_rows = []
    for kind in ("natural", "lineart"):
        for s_true in (0.8, 1.0, 1.3, 1.5):
            for seed in (64, 65, 66):
                base36 = one(kind, seed, s_true, sigma=0.05,
                             sigma_assumed=0.05)
                y36, c36 = base36["_y"], base36["_c13"]
                x_true36 = base36["_x_true"]
                n36 = y36.shape[0]
                idx36 = [np.arange(n36), np.arange(n36) + n36]
                w2_36 = np.stack([np.stack(
                    [ex.R2[np.ix_(idx36[a], idx36[b])]
                     for b in range(2)]) for a in range(2)])
                g36 = np.exp(-0.5 * s_true * s_true * w2_36)
                P36 = 16.0 * c36 * (1.0 + w2_36) ** (-2.0)
                q36 = c36 * (g36 * g36
                             * (1.0 + w2_36) ** (-2.0)).sum(
                                 axis=(0, 1))
                Y36 = np.fft.fft2(y36)
                sig36 = (g36 * g36 * P36).sum(axis=(0, 1)) / 16.0
                d_true36 = float(n36 * n36) * 0.05 ** 2
                qf36 = q36.ravel()
                pf36 = (np.abs(Y36) ** 2).ravel()
                order36 = np.argsort(qf36)
                bins36 = np.array_split(order36, 10)
                qbar36 = np.array([qf36[b].mean()
                                   for b in bins36])
                pbar36 = np.array([pf36[b].mean()
                                   for b in bins36])

                def hedge36(nbins):
                    qb = qbar36[:nbins]
                    pb = pbar36[:nbins]
                    var_q = float(((qb - qb.mean()) ** 2).sum())
                    a_hat = float(((qb - qb.mean())
                                   * (pb - pb.mean())).sum()
                                  / var_q) if var_q > 0 else 1.0
                    d_c = float(pb.mean() - a_hat * qb.mean())
                    d_c = max(d_c, 1e-12)
                    d_hat = np.where(q36 > d_c, d_c / 4.0,
                                     4.0 * d_c)
                    denom = sig36 + d_hat
                    X = np.zeros((ex.N, ex.N), dtype=complex)
                    for a in range(2):
                        for b in range(2):
                            X[np.ix_(idx36[a], idx36[b])] = (
                                P36[a, b] * (0.25 * g36[a, b])
                                / denom * Y36)
                    x = np.fft.ifft2(X).real
                    return (float(np.linalg.norm(x - x_true36)),
                            d_c / d_true36, a_hat)

                err_a36, ratio_a36, a_a36 = hedge36(10)
                err_b36, ratio_b36, a_b36 = hedge36(5)
                errs36 = {}
                for sg in (0.005, 0.05, 0.5):
                    xg36 = m12_posterior(y36, s_true, 2.0, c36,
                                         sigma=sg)
                    errs36[sg] = float(np.linalg.norm(
                        xg36 - x_true36))
                row36 = {"kind": kind,
                         "err_a": err_a36,
                         "err_b": err_b36,
                         "ratio_a": ratio_a36,
                         "ratio_b": ratio_b36,
                         "err_under": errs36[0.005],
                         "err_oracle": errs36[0.05],
                         "err_over": errs36[0.5]}
                m36_rows.append(row36)
                print(f"  M36 {kind} seed={seed} "
                      f"s_true={s_true}: "
                      f"err_a_allbins={err_a36:.3f} "
                      f"centre_ratio_a={ratio_a36:.3f} "
                      f"a_hat_a={a_a36:.3f} "
                      f"err_b_low5={err_b36:.3f} "
                      f"centre_ratio_b={ratio_b36:.3f} "
                      f"a_hat_b={a_b36:.3f} "
                      f"err_under={errs36[0.005]:.3f} "
                      f"err_over={errs36[0.5]:.3f} "
                      f"err_oracle={errs36[0.05]:.3f}")
    for kind in ("natural", "lineart"):
        rows36 = [r for r in m36_rows if r["kind"] == kind]
        n36c = len(rows36)
        for arm, rkey in (("err_a", "ratio_a"),
                          ("err_b", "ratio_b")):
            mean36 = {k: sum(r[k] for r in rows36) / n36c
                      for k in (arm, "err_under",
                                "err_oracle", "err_over")}
            wt36 = sum(r[arm] <= min(r["err_under"],
                                     r["err_over"]) + 1e-9
                       for r in rows36)
            centre_ok36 = sum(0.25 <= r[rkey] <= 4.0
                              for r in rows36)
            print(f"SWEEP RESULT: M36-specfit {kind} {arm} "
                  f"mean {arm}={mean36[arm]:.3f} "
                  f"err_under={mean36['err_under']:.3f} "
                  f"err_over={mean36['err_over']:.3f} "
                  f"err_oracle={mean36['err_oracle']:.3f} "
                  f"ratio_oracle="
                  f"{mean36[arm] / mean36['err_oracle']:.3f} "
                  f"wins_or_ties_vs_best_global={wt36}/{n36c} "
                  f"centre_within_4x={centre_ok36}/{n36c}")

    # M37: shape-corrected spectrum-fit centre (Report 35
    # spec). Lowest-5 q-decile bin means; arm a fits
    # p = a*q^beta + d_c over a fixed beta grid (OLS per
    # beta, min SSE, a >= 0); arm b fits quadratic
    # p = a*q + b*q^2 + d_c by least squares. Intercept
    # d_c is the centre; hedge r=4 as M35/M36.
    # Fresh seeds 67-69.
    m37_rows = []
    for kind in ("natural", "lineart"):
        for s_true in (0.8, 1.0, 1.3, 1.5):
            for seed in (67, 68, 69):
                base37 = one(kind, seed, s_true, sigma=0.05,
                             sigma_assumed=0.05)
                y37, c37 = base37["_y"], base37["_c13"]
                x_true37 = base37["_x_true"]
                n37 = y37.shape[0]
                idx37 = [np.arange(n37), np.arange(n37) + n37]
                w2_37 = np.stack([np.stack(
                    [ex.R2[np.ix_(idx37[a], idx37[b])]
                     for b in range(2)]) for a in range(2)])
                g37 = np.exp(-0.5 * s_true * s_true * w2_37)
                P37 = 16.0 * c37 * (1.0 + w2_37) ** (-2.0)
                q37 = c37 * (g37 * g37
                             * (1.0 + w2_37) ** (-2.0)).sum(
                                 axis=(0, 1))
                Y37 = np.fft.fft2(y37)
                sig37 = (g37 * g37 * P37).sum(axis=(0, 1)) / 16.0
                d_true37 = float(n37 * n37) * 0.05 ** 2
                qf37 = q37.ravel()
                pf37 = (np.abs(Y37) ** 2).ravel()
                order37 = np.argsort(qf37)
                bins37 = np.array_split(order37, 10)
                qbar37 = np.array([qf37[b].mean()
                                   for b in bins37])[:5]
                pbar37 = np.array([pf37[b].mean()
                                   for b in bins37])[:5]

                def centre37(shape):
                    if shape == "power":
                        best = None
                        for beta in (0.5, 0.75, 1.0, 1.25,
                                     1.5, 2.0):
                            u = qbar37 ** beta
                            var_u = float(
                                ((u - u.mean()) ** 2).sum())
                            if var_u <= 0:
                                continue
                            a_hat = float(
                                ((u - u.mean())
                                 * (pbar37
                                    - pbar37.mean())).sum()
                                / var_u)
                            if a_hat < 0:
                                continue
                            d_c = float(pbar37.mean()
                                        - a_hat * u.mean())
                            sse = float(
                                ((pbar37 - a_hat * u - d_c)
                                 ** 2).sum())
                            if best is None or sse < best[0]:
                                best = (sse, d_c, beta)
                        if best is None:
                            return 1e-12, -1.0
                        return max(best[1], 1e-12), best[2]
                    design = np.stack(
                        [qbar37, qbar37 ** 2,
                         np.ones_like(qbar37)], axis=1)
                    coef, _, _, _ = np.linalg.lstsq(
                        design, pbar37, rcond=None)
                    return max(float(coef[2]), 1e-12), float(
                        coef[1])

                def hedge37(shape):
                    d_c, shape_par = centre37(shape)
                    d_hat = np.where(q37 > d_c, d_c / 4.0,
                                     4.0 * d_c)
                    denom = sig37 + d_hat
                    X = np.zeros((ex.N, ex.N), dtype=complex)
                    for a in range(2):
                        for b in range(2):
                            X[np.ix_(idx37[a], idx37[b])] = (
                                P37[a, b] * (0.25 * g37[a, b])
                                / denom * Y37)
                    x = np.fft.ifft2(X).real
                    return (float(np.linalg.norm(x - x_true37)),
                            d_c / d_true37, shape_par)

                err_a37, ratio_a37, beta_a37 = hedge37("power")
                err_b37, ratio_b37, quad_b37 = hedge37("quad")
                errs37 = {}
                for sg in (0.005, 0.05, 0.5):
                    xg37 = m12_posterior(y37, s_true, 2.0, c37,
                                         sigma=sg)
                    errs37[sg] = float(np.linalg.norm(
                        xg37 - x_true37))
                row37 = {"kind": kind,
                         "err_a": err_a37,
                         "err_b": err_b37,
                         "ratio_a": ratio_a37,
                         "ratio_b": ratio_b37,
                         "err_under": errs37[0.005],
                         "err_oracle": errs37[0.05],
                         "err_over": errs37[0.5]}
                m37_rows.append(row37)
                print(f"  M37 {kind} seed={seed} "
                      f"s_true={s_true}: "
                      f"err_a_power={err_a37:.3f} "
                      f"centre_ratio_a={ratio_a37:.3f} "
                      f"beta_hat_a={beta_a37:.2f} "
                      f"err_b_quad={err_b37:.3f} "
                      f"centre_ratio_b={ratio_b37:.3f} "
                      f"quad_coef_b={quad_b37:.4f} "
                      f"err_under={errs37[0.005]:.3f} "
                      f"err_over={errs37[0.5]:.3f} "
                      f"err_oracle={errs37[0.05]:.3f}")
    for kind in ("natural", "lineart"):
        rows37 = [r for r in m37_rows if r["kind"] == kind]
        n37c = len(rows37)
        for arm, rkey in (("err_a", "ratio_a"),
                          ("err_b", "ratio_b")):
            mean37 = {k: sum(r[k] for r in rows37) / n37c
                      for k in (arm, "err_under",
                                "err_oracle", "err_over")}
            wt37 = sum(r[arm] <= min(r["err_under"],
                                     r["err_over"]) + 1e-9
                       for r in rows37)
            centre_ok37 = sum(0.25 <= r[rkey] <= 4.0
                              for r in rows37)
            print(f"SWEEP RESULT: M37-shapefit {kind} {arm} "
                  f"mean {arm}={mean37[arm]:.3f} "
                  f"err_under={mean37['err_under']:.3f} "
                  f"err_over={mean37['err_over']:.3f} "
                  f"err_oracle={mean37['err_oracle']:.3f} "
                  f"ratio_oracle="
                  f"{mean37[arm] / mean37['err_oracle']:.3f} "
                  f"wins_or_ties_vs_best_global={wt37}/{n37c} "
                  f"centre_within_4x={centre_ok37}/{n37c}")

    # M38: per-mode likelihood centre (Report 36 spec).
    # p_i = |Y_i|^2, Var = a*q_i + d_c, Whittle NLL
    # sum log(a*q_i + d_c) + p_i/(a*q_i + d_c), DC
    # excluded. d_c on a fixed log grid relative to
    # median q (1e-6..1e2, 0.1 dex, then 0.01 dex
    # refinement), a profiled by golden section on
    # log10 a in [-2, 2]. Arm a all modes; arm b
    # lowest-half q modes (same mode set as low-5
    # decile bins, no binning). Hedge r=4 as M35-M37.
    # Fresh seeds 70-72.
    m38_rows = []
    for kind in ("natural", "lineart"):
        for s_true in (0.8, 1.0, 1.3, 1.5):
            for seed in (70, 71, 72):
                base38 = one(kind, seed, s_true, sigma=0.05,
                             sigma_assumed=0.05)
                y38, c38 = base38["_y"], base38["_c13"]
                x_true38 = base38["_x_true"]
                n38 = y38.shape[0]
                idx38 = [np.arange(n38), np.arange(n38) + n38]
                w2_38 = np.stack([np.stack(
                    [ex.R2[np.ix_(idx38[a], idx38[b])]
                     for b in range(2)]) for a in range(2)])
                g38 = np.exp(-0.5 * s_true * s_true * w2_38)
                P38 = 16.0 * c38 * (1.0 + w2_38) ** (-2.0)
                q38 = c38 * (g38 * g38
                             * (1.0 + w2_38) ** (-2.0)).sum(
                                 axis=(0, 1))
                Y38 = np.fft.fft2(y38)
                sig38 = (g38 * g38 * P38).sum(axis=(0, 1)) / 16.0
                d_true38 = float(n38 * n38) * 0.05 ** 2
                qf38 = q38.ravel()
                pf38 = (np.abs(Y38) ** 2).ravel()
                order38 = np.argsort(qf38)
                mask_a38 = np.ones(qf38.size, dtype=bool)
                mask_a38[0] = False
                mask_b38 = np.zeros(qf38.size, dtype=bool)
                mask_b38[order38[:qf38.size // 2]] = True
                mask_b38[0] = False

                def centre38(mask):
                    qm = qf38[mask]
                    pm = pf38[mask]
                    pos = qm[qm > 0]
                    q_ref = float(np.median(pos)) \
                        if pos.size else 1.0

                    def profile_a(d_c):
                        lo, hi = -2.0, 2.0
                        gr = (ex.math.sqrt(5.0) - 1.0) / 2.0

                        def nll(log_a):
                            v = (10.0 ** log_a) * qm + d_c
                            return float((np.log(v)
                                          + pm / v).sum())

                        c1 = hi - gr * (hi - lo)
                        c2 = lo + gr * (hi - lo)
                        f1, f2 = nll(c1), nll(c2)
                        for _ in range(30):
                            if f1 < f2:
                                hi, c2, f2 = c2, c1, f1
                                c1 = hi - gr * (hi - lo)
                                f1 = nll(c1)
                            else:
                                lo, c1, f1 = c1, c2, f2
                                c2 = lo + gr * (hi - lo)
                                f2 = nll(c2)
                        log_a = 0.5 * (lo + hi)
                        return nll(log_a), 10.0 ** log_a

                    best = None
                    for expo in np.arange(-6.0, 2.0001, 0.1):
                        d_c = q_ref * 10.0 ** float(expo)
                        val, a_hat = profile_a(d_c)
                        if best is None or val < best[0]:
                            best = (val, d_c, a_hat,
                                    float(expo))
                    for off in np.arange(-0.09, 0.0901, 0.01):
                        expo = best[3] + float(off)
                        d_c = q_ref * 10.0 ** expo
                        val, a_hat = profile_a(d_c)
                        if val < best[0]:
                            best = (val, d_c, a_hat, expo)
                    return max(best[1], 1e-12), best[2]

                def hedge38(mask):
                    d_c, a_hat = centre38(mask)
                    d_hat = np.where(q38 > d_c, d_c / 4.0,
                                     4.0 * d_c)
                    denom = sig38 + d_hat
                    X = np.zeros((ex.N, ex.N), dtype=complex)
                    for a in range(2):
                        for b in range(2):
                            X[np.ix_(idx38[a], idx38[b])] = (
                                P38[a, b] * (0.25 * g38[a, b])
                                / denom * Y38)
                    x = np.fft.ifft2(X).real
                    return (float(np.linalg.norm(x - x_true38)),
                            d_c / d_true38, a_hat)

                err_a38, ratio_a38, a_a38 = hedge38(mask_a38)
                err_b38, ratio_b38, a_b38 = hedge38(mask_b38)
                errs38 = {}
                for sg in (0.005, 0.05, 0.5):
                    xg38 = m12_posterior(y38, s_true, 2.0, c38,
                                         sigma=sg)
                    errs38[sg] = float(np.linalg.norm(
                        xg38 - x_true38))
                row38 = {"kind": kind,
                         "err_a": err_a38,
                         "err_b": err_b38,
                         "ratio_a": ratio_a38,
                         "ratio_b": ratio_b38,
                         "err_under": errs38[0.005],
                         "err_oracle": errs38[0.05],
                         "err_over": errs38[0.5]}
                m38_rows.append(row38)
                print(f"  M38 {kind} seed={seed} "
                      f"s_true={s_true}: "
                      f"err_a_allmodes={err_a38:.3f} "
                      f"centre_ratio_a={ratio_a38:.3f} "
                      f"a_hat_a={a_a38:.3f} "
                      f"err_b_lowhalf={err_b38:.3f} "
                      f"centre_ratio_b={ratio_b38:.3f} "
                      f"a_hat_b={a_b38:.3f} "
                      f"err_under={errs38[0.005]:.3f} "
                      f"err_over={errs38[0.5]:.3f} "
                      f"err_oracle={errs38[0.05]:.3f}")
    for kind in ("natural", "lineart"):
        rows38 = [r for r in m38_rows if r["kind"] == kind]
        n38c = len(rows38)
        for arm, rkey in (("err_a", "ratio_a"),
                          ("err_b", "ratio_b")):
            mean38 = {k: sum(r[k] for r in rows38) / n38c
                      for k in (arm, "err_under",
                                "err_oracle", "err_over")}
            wt38 = sum(r[arm] <= min(r["err_under"],
                                     r["err_over"]) + 1e-9
                       for r in rows38)
            centre_ok38 = sum(0.25 <= r[rkey] <= 4.0
                              for r in rows38)
            print(f"SWEEP RESULT: M38-permode {kind} {arm} "
                  f"mean {arm}={mean38[arm]:.3f} "
                  f"err_under={mean38['err_under']:.3f} "
                  f"err_over={mean38['err_over']:.3f} "
                  f"err_oracle={mean38['err_oracle']:.3f} "
                  f"ratio_oracle="
                  f"{mean38[arm] / mean38['err_oracle']:.3f} "
                  f"wins_or_ties_vs_best_global={wt38}/{n38c} "
                  f"centre_within_4x={centre_ok38}/{n38c}")

    # M39: boundary-triggered spatial fallback (Report 37
    # spec). Spectral centre = M38 arm a (all modes).
    # Spatial centre d_mad = n^2 * mad_hat^2 with the M28
    # MAD-Laplacian hat. Arm a: use d_mad iff the spectral
    # MLE sits at the lower grid boundary (expo <= -5.9,
    # i.e. no identifiable spectral noise floor). Arm b:
    # use d_mad iff a_hat < 0.90 (fitted signal scale at
    # least 10% below prior q: spectral family
    # misspecified). Hedge r=4 as M33-M38. Fresh seeds
    # 73-75.
    m39_rows = []
    for kind in ("natural", "lineart"):
        for s_true in (0.8, 1.0, 1.3, 1.5):
            for seed in (73, 74, 75):
                base39 = one(kind, seed, s_true, sigma=0.05,
                             sigma_assumed=0.05)
                y39, c39 = base39["_y"], base39["_c13"]
                x_true39 = base39["_x_true"]
                n39 = y39.shape[0]
                idx39 = [np.arange(n39), np.arange(n39) + n39]
                w2_39 = np.stack([np.stack(
                    [ex.R2[np.ix_(idx39[a], idx39[b])]
                     for b in range(2)]) for a in range(2)])
                g39 = np.exp(-0.5 * s_true * s_true * w2_39)
                P39 = 16.0 * c39 * (1.0 + w2_39) ** (-2.0)
                q39 = c39 * (g39 * g39
                             * (1.0 + w2_39) ** (-2.0)).sum(
                                 axis=(0, 1))
                Y39 = np.fft.fft2(y39)
                sig39 = (g39 * g39 * P39).sum(axis=(0, 1)) / 16.0
                d_true39 = float(n39 * n39) * 0.05 ** 2
                qf39 = q39.ravel()
                pf39 = (np.abs(Y39) ** 2).ravel()
                mask39 = np.ones(qf39.size, dtype=bool)
                mask39[0] = False
                qm39 = qf39[mask39]
                pm39 = pf39[mask39]
                q_ref39 = float(np.median(qm39[qm39 > 0]))

                def profile_a39(d_c):
                    lo, hi = -2.0, 2.0
                    gr = (ex.math.sqrt(5.0) - 1.0) / 2.0

                    def nll(log_a):
                        v = (10.0 ** log_a) * qm39 + d_c
                        return float((np.log(v)
                                      + pm39 / v).sum())

                    c1 = hi - gr * (hi - lo)
                    c2 = lo + gr * (hi - lo)
                    f1, f2 = nll(c1), nll(c2)
                    for _ in range(30):
                        if f1 < f2:
                            hi, c2, f2 = c2, c1, f1
                            c1 = hi - gr * (hi - lo)
                            f1 = nll(c1)
                        else:
                            lo, c1, f1 = c1, c2, f2
                            c2 = lo + gr * (hi - lo)
                            f2 = nll(c2)
                    log_a = 0.5 * (lo + hi)
                    return nll(log_a), 10.0 ** log_a

                best39 = None
                for expo in np.arange(-6.0, 2.0001, 0.1):
                    d_c = q_ref39 * 10.0 ** float(expo)
                    val, a_hat = profile_a39(d_c)
                    if best39 is None or val < best39[0]:
                        best39 = (val, d_c, a_hat, float(expo))
                for off in np.arange(-0.09, 0.0901, 0.01):
                    expo = best39[3] + float(off)
                    d_c = q_ref39 * 10.0 ** expo
                    val, a_hat = profile_a39(d_c)
                    if val < best39[0]:
                        best39 = (val, d_c, a_hat, expo)
                d_spec39 = max(best39[1], 1e-12)
                a_hat39, expo39 = best39[2], best39[3]
                mad39 = m28_mad_sigma_hat(y39)
                d_mad39 = float(n39 * n39) * mad39 ** 2
                sel_a39 = expo39 <= -5.9
                sel_b39 = a_hat39 < 0.90

                def hedge39(d_c):
                    d_hat = np.where(q39 > d_c, d_c / 4.0,
                                     4.0 * d_c)
                    denom = sig39 + d_hat
                    X = np.zeros((ex.N, ex.N), dtype=complex)
                    for a in range(2):
                        for b in range(2):
                            X[np.ix_(idx39[a], idx39[b])] = (
                                P39[a, b] * (0.25 * g39[a, b])
                                / denom * Y39)
                    x = np.fft.ifft2(X).real
                    return float(np.linalg.norm(x - x_true39))

                d_a39 = d_mad39 if sel_a39 else d_spec39
                d_b39 = d_mad39 if sel_b39 else d_spec39
                err_a39 = hedge39(d_a39)
                err_b39 = hedge39(d_b39)
                errs39 = {}
                for sg in (0.005, 0.05, 0.5):
                    xg39 = m12_posterior(y39, s_true, 2.0, c39,
                                         sigma=sg)
                    errs39[sg] = float(np.linalg.norm(
                        xg39 - x_true39))
                m39_rows.append(
                    {"kind": kind, "err_a": err_a39,
                     "err_b": err_b39,
                     "ratio_a": d_a39 / d_true39,
                     "ratio_b": d_b39 / d_true39,
                     "err_under": errs39[0.005],
                     "err_oracle": errs39[0.05],
                     "err_over": errs39[0.5]})
                print(f"  M39 {kind} seed={seed} "
                      f"s_true={s_true}: "
                      f"err_a_boundary={err_a39:.3f} "
                      f"centre_ratio_a={d_a39 / d_true39:.3f} "
                      f"sel_a={sel_a39} "
                      f"err_b_ahat={err_b39:.3f} "
                      f"centre_ratio_b={d_b39 / d_true39:.3f} "
                      f"sel_b={sel_b39} "
                      f"spec_ratio={d_spec39 / d_true39:.3f} "
                      f"mad_ratio={d_mad39 / d_true39:.3f} "
                      f"a_hat={a_hat39:.3f} expo={expo39:.2f} "
                      f"err_under={errs39[0.005]:.3f} "
                      f"err_over={errs39[0.5]:.3f} "
                      f"err_oracle={errs39[0.05]:.3f}")
    for kind in ("natural", "lineart"):
        rows39 = [r for r in m39_rows if r["kind"] == kind]
        n39c = len(rows39)
        for arm, rkey in (("err_a", "ratio_a"),
                          ("err_b", "ratio_b")):
            mean39 = {k: sum(r[k] for r in rows39) / n39c
                      for k in (arm, "err_under",
                                "err_oracle", "err_over")}
            wt39 = sum(r[arm] <= min(r["err_under"],
                                     r["err_over"]) + 1e-9
                       for r in rows39)
            centre_ok39 = sum(0.25 <= r[rkey] <= 4.0
                              for r in rows39)
            print(f"SWEEP RESULT: M39-fallback {kind} {arm} "
                  f"mean {arm}={mean39[arm]:.3f} "
                  f"err_under={mean39['err_under']:.3f} "
                  f"err_over={mean39['err_over']:.3f} "
                  f"err_oracle={mean39['err_oracle']:.3f} "
                  f"ratio_oracle="
                  f"{mean39[arm] / mean39['err_oracle']:.3f} "
                  f"wins_or_ties_vs_best_global={wt39}/{n39c} "
                  f"centre_within_4x={centre_ok39}/{n39c}")

    # M40: realistic joint estimation (Report 38 spec).
    # Joint Whittle over (s, gamma, sigma) from y alone:
    # s 0.4..1.6 step 0.1, gamma 1.0..3.0 step 0.25,
    # sigma 10^(-3+0.25k) k=0..12, C profiled by golden
    # section per (s, gamma, sigma) as M11/M25 (vectorised
    # over the sigma grid). Reconstruction at the fitted
    # (s_hat, gamma_hat, c_hat) with r=4 hedge around the
    # selected centre. Arm a: MAD centre iff sigma_hat at
    # the lower grid boundary (k=0). Arm b: MAD centre iff
    # sigma_hat < 0.02. Competitors: oracle-parameter
    # under/over/oracle as M33-M39. Fresh seeds 76-78.
    m40_rows = []
    for kind in ("natural", "lineart"):
        for s_true in (0.8, 1.0, 1.3, 1.5):
            for seed in (76, 77, 78):
                base40 = one(kind, seed, s_true, sigma=0.05,
                             sigma_assumed=0.05)
                y40, c40 = base40["_y"], base40["_c13"]
                x_true40 = base40["_x_true"]
                n40 = y40.shape[0]
                idx40 = [np.arange(n40), np.arange(n40) + n40]
                w2_40 = np.stack([np.stack(
                    [ex.R2[np.ix_(idx40[a], idx40[b])]
                     for b in range(2)]) for a in range(2)])
                Y40 = np.fft.fft2(y40)
                pf40 = (np.abs(Y40) ** 2).ravel()
                mask40 = np.ones(pf40.size, dtype=bool)
                mask40[0] = False
                pm40 = pf40[mask40]
                sig_grid40 = 10.0 ** (-3.0 + 0.25
                                      * np.arange(13))
                noise40 = (float(n40 * n40)
                           * sig_grid40 ** 2)[:, None]
                best40 = None
                for s_cand in np.arange(0.40, 1.601, 0.1):
                    gauss40 = np.exp(-float(s_cand) ** 2
                                     * w2_40)
                    for gam_cand in np.arange(1.0, 3.001,
                                              0.25):
                        v40 = (gauss40
                               * (1.0 + w2_40)
                               ** (-float(gam_cand))
                               ).sum(axis=(0, 1)).ravel()
                        v40 = v40[mask40]

                        def nll40(log_c, v=v40):
                            var = (np.exp(log_c)[:, None]
                                   * v[None, :] + noise40)
                            return (np.log(var)
                                    + pm40[None, :] / var
                                    ).sum(axis=1)

                        gr40 = (ex.math.sqrt(5.0) - 1.0) / 2.0
                        lo40 = np.full(13, -20.0)
                        hi40 = np.full(13, 20.0)
                        for _ in range(40):
                            c1_40 = hi40 - gr40 * (hi40 - lo40)
                            c2_40 = lo40 + gr40 * (hi40 - lo40)
                            left40 = nll40(c1_40) < nll40(c2_40)
                            hi40 = np.where(left40, c2_40,
                                            hi40)
                            lo40 = np.where(left40, lo40,
                                            c1_40)
                        log_c40 = 0.5 * (lo40 + hi40)
                        nlls40 = nll40(log_c40)
                        k40 = int(np.argmin(nlls40))
                        if best40 is None \
                                or nlls40[k40] < best40[0]:
                            best40 = (float(nlls40[k40]),
                                      float(s_cand),
                                      float(gam_cand),
                                      float(np.exp(
                                          log_c40[k40])),
                                      float(sig_grid40[k40]),
                                      k40)
                _, s_hat40, gam_hat40, c_hat40, \
                    sigma_hat40, k_hat40 = best40
                d_spec40 = float(n40 * n40) * sigma_hat40 ** 2
                mad40 = m28_mad_sigma_hat(y40)
                d_mad40 = float(n40 * n40) * mad40 ** 2
                sel_a40 = k_hat40 == 0
                sel_b40 = sigma_hat40 < 0.02
                d_true40 = float(n40 * n40) * 0.05 ** 2
                g40 = np.exp(-0.5 * s_hat40 ** 2 * w2_40)
                P40 = 16.0 * c_hat40 * (1.0 + w2_40) \
                    ** (-gam_hat40)
                q40 = c_hat40 * (np.exp(-s_hat40 ** 2
                                        * w2_40)
                                 * (1.0 + w2_40)
                                 ** (-gam_hat40)).sum(
                                     axis=(0, 1))

                def hedge40(d_c):
                    d_hat = np.where(q40 > d_c, d_c / 4.0,
                                     4.0 * d_c)
                    denom = q40 + d_hat
                    X = np.zeros((ex.N, ex.N), dtype=complex)
                    for a in range(2):
                        for b in range(2):
                            X[np.ix_(idx40[a], idx40[b])] = (
                                P40[a, b] * (0.25 * g40[a, b])
                                / denom * Y40)
                    x = np.fft.ifft2(X).real
                    return float(np.linalg.norm(x - x_true40))

                d_a40 = d_mad40 if sel_a40 else d_spec40
                d_b40 = d_mad40 if sel_b40 else d_spec40
                err_a40 = hedge40(d_a40)
                err_b40 = hedge40(d_b40)
                errs40 = {}
                for sg in (0.005, 0.05, 0.5):
                    xg40 = m12_posterior(y40, s_true, 2.0,
                                         c40, sigma=sg)
                    errs40[sg] = float(np.linalg.norm(
                        xg40 - x_true40))
                m40_rows.append(
                    {"kind": kind, "err_a": err_a40,
                     "err_b": err_b40,
                     "ratio_a": d_a40 / d_true40,
                     "ratio_b": d_b40 / d_true40,
                     "err_under": errs40[0.005],
                     "err_oracle": errs40[0.05],
                     "err_over": errs40[0.5]})
                print(f"  M40 {kind} seed={seed} "
                      f"s_true={s_true}: "
                      f"s_hat={s_hat40:.2f} "
                      f"gamma_hat={gam_hat40:.2f} "
                      f"sigma_hat={sigma_hat40:.5f} "
                      f"k={k_hat40} "
                      f"err_a_boundary={err_a40:.3f} "
                      f"centre_ratio_a={d_a40 / d_true40:.3f} "
                      f"sel_a={sel_a40} "
                      f"err_b_lowsigma={err_b40:.3f} "
                      f"centre_ratio_b={d_b40 / d_true40:.3f} "
                      f"sel_b={sel_b40} "
                      f"spec_ratio={d_spec40 / d_true40:.3f} "
                      f"mad_ratio={d_mad40 / d_true40:.3f} "
                      f"err_under={errs40[0.005]:.3f} "
                      f"err_over={errs40[0.5]:.3f} "
                      f"err_oracle={errs40[0.05]:.3f}")
    for kind in ("natural", "lineart"):
        rows40 = [r for r in m40_rows if r["kind"] == kind]
        n40c = len(rows40)
        for arm, rkey in (("err_a", "ratio_a"),
                          ("err_b", "ratio_b")):
            mean40 = {k: sum(r[k] for r in rows40) / n40c
                      for k in (arm, "err_under",
                                "err_oracle", "err_over")}
            wt40 = sum(r[arm] <= min(r["err_under"],
                                     r["err_over"]) + 1e-9
                       for r in rows40)
            centre_ok40 = sum(0.25 <= r[rkey] <= 4.0
                              for r in rows40)
            print(f"SWEEP RESULT: M40-realistic {kind} "
                  f"{arm} mean {arm}={mean40[arm]:.3f} "
                  f"err_under={mean40['err_under']:.3f} "
                  f"err_over={mean40['err_over']:.3f} "
                  f"err_oracle={mean40['err_oracle']:.3f} "
                  f"ratio_oracle="
                  f"{mean40[arm] / mean40['err_oracle']:.3f} "
                  f"wins_or_ties_vs_best_global="
                  f"{wt40}/{n40c} "
                  f"centre_within_4x={centre_ok40}/{n40c}")

    # M41: parameter ablation (Report 39 spec). Same joint
    # Whittle fit and boundary-selector centre as M40, but
    # one parameter held at truth per arm to localise which
    # estimation error binds: arm A s=s_true fixed, fit
    # (gamma, sigma, C); arm B gamma=2 fixed, fit
    # (s, sigma, C); arm C s=s_true and gamma=2 fixed, fit
    # (sigma, C). Fresh seeds 79-81, same bars.
    m41_rows = []
    for kind in ("natural", "lineart"):
        for s_true in (0.8, 1.0, 1.3, 1.5):
            for seed in (79, 80, 81):
                base41 = one(kind, seed, s_true, sigma=0.05,
                             sigma_assumed=0.05)
                y41, c41 = base41["_y"], base41["_c13"]
                x_true41 = base41["_x_true"]
                n41 = y41.shape[0]
                idx41 = [np.arange(n41), np.arange(n41) + n41]
                w2_41 = np.stack([np.stack(
                    [ex.R2[np.ix_(idx41[a], idx41[b])]
                     for b in range(2)]) for a in range(2)])
                Y41 = np.fft.fft2(y41)
                pf41 = (np.abs(Y41) ** 2).ravel()
                mask41 = np.ones(pf41.size, dtype=bool)
                mask41[0] = False
                pm41 = pf41[mask41]
                sig_grid41 = 10.0 ** (-3.0 + 0.25
                                      * np.arange(13))
                noise41 = (float(n41 * n41)
                           * sig_grid41 ** 2)[:, None]
                d_mad41 = float(n41 * n41) \
                    * m28_mad_sigma_hat(y41) ** 2
                d_true41 = float(n41 * n41) * 0.05 ** 2

                def fit41(s_cands, gam_cands):
                    best = None
                    for s_cand in s_cands:
                        gauss = np.exp(-float(s_cand) ** 2
                                       * w2_41)
                        for gam_cand in gam_cands:
                            v = (gauss * (1.0 + w2_41)
                                 ** (-float(gam_cand))
                                 ).sum(axis=(0, 1)).ravel()
                            v = v[mask41]

                            def nll(log_c, v=v):
                                var = (np.exp(log_c)[:, None]
                                       * v[None, :]
                                       + noise41)
                                return (np.log(var)
                                        + pm41[None, :] / var
                                        ).sum(axis=1)

                            gr = (ex.math.sqrt(5.0) - 1.0) / 2.0
                            lo = np.full(13, -20.0)
                            hi = np.full(13, 20.0)
                            for _ in range(40):
                                c1 = hi - gr * (hi - lo)
                                c2 = lo + gr * (hi - lo)
                                left = nll(c1) < nll(c2)
                                hi = np.where(left, c2, hi)
                                lo = np.where(left, lo, c1)
                            log_c = 0.5 * (lo + hi)
                            nlls = nll(log_c)
                            k = int(np.argmin(nlls))
                            if best is None \
                                    or nlls[k] < best[0]:
                                best = (float(nlls[k]),
                                        float(s_cand),
                                        float(gam_cand),
                                        float(np.exp(
                                            log_c[k])),
                                        float(sig_grid41[k]),
                                        k)
                    return best

                def err41(fit):
                    _, s_h, gam_h, c_h, sig_h, k_h = fit
                    d_spec = float(n41 * n41) * sig_h ** 2
                    d_c = d_mad41 if k_h == 0 else d_spec
                    g = np.exp(-0.5 * s_h ** 2 * w2_41)
                    P = 16.0 * c_h * (1.0 + w2_41) ** (-gam_h)
                    q = c_h * (np.exp(-s_h ** 2 * w2_41)
                               * (1.0 + w2_41)
                               ** (-gam_h)).sum(axis=(0, 1))
                    d_hat = np.where(q > d_c, d_c / 4.0,
                                     4.0 * d_c)
                    denom = q + d_hat
                    X = np.zeros((ex.N, ex.N), dtype=complex)
                    for a in range(2):
                        for b in range(2):
                            X[np.ix_(idx41[a], idx41[b])] = (
                                P[a, b] * (0.25 * g[a, b])
                                / denom * Y41)
                    x = np.fft.ifft2(X).real
                    return (float(np.linalg.norm(
                        x - x_true41)), d_c / d_true41)

                s_grid41 = np.arange(0.40, 1.601, 0.1)
                gam_grid41 = np.arange(1.0, 3.001, 0.25)
                fits41 = {
                    "A_sfixed": fit41([s_true], gam_grid41),
                    "B_gamfixed": fit41(s_grid41, [2.0]),
                    "C_bothfixed": fit41([s_true], [2.0]),
                }
                errs41 = {}
                for sg in (0.005, 0.05, 0.5):
                    xg41 = m12_posterior(y41, s_true, 2.0,
                                         c41, sigma=sg)
                    errs41[sg] = float(np.linalg.norm(
                        xg41 - x_true41))
                row41 = {"kind": kind,
                         "err_under": errs41[0.005],
                         "err_oracle": errs41[0.05],
                         "err_over": errs41[0.5]}
                log41 = []
                for arm41, fit in fits41.items():
                    e41, r41 = err41(fit)
                    row41[arm41] = e41
                    row41[arm41 + "_ratio"] = r41
                    log41.append(
                        f"{arm41}: s_hat={fit[1]:.2f} "
                        f"gamma_hat={fit[2]:.2f} "
                        f"sigma_hat={fit[4]:.5f} k={fit[5]} "
                        f"err={e41:.3f} "
                        f"centre_ratio={r41:.3f}")
                m41_rows.append(row41)
                print(f"  M41 {kind} seed={seed} "
                      f"s_true={s_true}: "
                      + " | ".join(log41)
                      + f" err_under={errs41[0.005]:.3f} "
                      f"err_over={errs41[0.5]:.3f} "
                      f"err_oracle={errs41[0.05]:.3f}")
    for kind in ("natural", "lineart"):
        rows41 = [r for r in m41_rows if r["kind"] == kind]
        n41c = len(rows41)
        for arm41 in ("A_sfixed", "B_gamfixed",
                      "C_bothfixed"):
            mean41 = {k: sum(r[k] for r in rows41) / n41c
                      for k in (arm41, "err_under",
                                "err_oracle", "err_over")}
            wt41 = sum(r[arm41] <= min(r["err_under"],
                                       r["err_over"]) + 1e-9
                       for r in rows41)
            centre_ok41 = sum(
                0.25 <= r[arm41 + "_ratio"] <= 4.0
                for r in rows41)
            print(f"SWEEP RESULT: M41-ablation {kind} "
                  f"{arm41} mean {arm41}="
                  f"{mean41[arm41]:.3f} "
                  f"err_under={mean41['err_under']:.3f} "
                  f"err_over={mean41['err_over']:.3f} "
                  f"err_oracle={mean41['err_oracle']:.3f} "
                  f"ratio_oracle="
                  f"{mean41[arm41] / mean41['err_oracle']:.3f} "
                  f"wins_or_ties_vs_best_global="
                  f"{wt41}/{n41c} "
                  f"centre_within_4x={centre_ok41}/{n41c}")

    # M42: trimmed Whittle (Report 40 spec). M41 showed s
    # estimation binds on lineart even at true gamma, with
    # s_hat systematically over-estimated. Hypothesis: a few
    # very large periodogram ordinates (sparse strong edges)
    # drive the Gaussian Whittle fit to excess blur. Arms:
    # A gamma=2 fixed, drop top 2% ordinates; B gamma=2
    # fixed, drop top 5%; C joint (s,gamma), drop top 2%.
    # Fresh seeds 82-84, same bars.
    m42_rows = []
    for kind in ("natural", "lineart"):
        for s_true in (0.8, 1.0, 1.3, 1.5):
            for seed in (82, 83, 84):
                base42 = one(kind, seed, s_true, sigma=0.05,
                             sigma_assumed=0.05)
                y42, c42 = base42["_y"], base42["_c13"]
                x_true42 = base42["_x_true"]
                n42 = y42.shape[0]
                idx42 = [np.arange(n42), np.arange(n42) + n42]
                w2_42 = np.stack([np.stack(
                    [ex.R2[np.ix_(idx42[a], idx42[b])]
                     for b in range(2)]) for a in range(2)])
                Y42 = np.fft.fft2(y42)
                pf42 = (np.abs(Y42) ** 2).ravel()
                mask42 = np.ones(pf42.size, dtype=bool)
                mask42[0] = False
                pm42 = pf42[mask42]
                sig_grid42 = 10.0 ** (-3.0 + 0.25
                                      * np.arange(13))
                noise42 = (float(n42 * n42)
                           * sig_grid42 ** 2)[:, None]
                d_mad42 = float(n42 * n42) \
                    * m28_mad_sigma_hat(y42) ** 2
                d_true42 = float(n42 * n42) * 0.05 ** 2

                def fit42(s_cands, gam_cands, trim):
                    thr42 = np.quantile(pf42[1:], 1.0 - trim)
                    tmask42 = pf42 <= thr42
                    tmask42[0] = False
                    pm42t = pf42[tmask42]
                    best = None
                    for s_cand in s_cands:
                        gauss = np.exp(-float(s_cand) ** 2
                                       * w2_42)
                        for gam_cand in gam_cands:
                            v = (gauss * (1.0 + w2_42)
                                 ** (-float(gam_cand))
                                 ).sum(axis=(0, 1)).ravel()
                            v = v[tmask42]

                            def nll(log_c, v=v):
                                var = (np.exp(log_c)[:, None]
                                       * v[None, :]
                                       + noise42)
                                return (np.log(var)
                                        + pm42t[None, :] / var
                                        ).sum(axis=1)

                            gr = (ex.math.sqrt(5.0) - 1.0) / 2.0
                            lo = np.full(13, -20.0)
                            hi = np.full(13, 20.0)
                            for _ in range(40):
                                c1 = hi - gr * (hi - lo)
                                c2 = lo + gr * (hi - lo)
                                left = nll(c1) < nll(c2)
                                hi = np.where(left, c2, hi)
                                lo = np.where(left, lo, c1)
                            log_c = 0.5 * (lo + hi)
                            nlls = nll(log_c)
                            k = int(np.argmin(nlls))
                            if best is None \
                                    or nlls[k] < best[0]:
                                best = (float(nlls[k]),
                                        float(s_cand),
                                        float(gam_cand),
                                        float(np.exp(
                                            log_c[k])),
                                        float(sig_grid42[k]),
                                        k)
                    return best

                def err42(fit):
                    _, s_h, gam_h, c_h, sig_h, k_h = fit
                    d_spec = float(n42 * n42) * sig_h ** 2
                    d_c = d_mad42 if k_h == 0 else d_spec
                    g = np.exp(-0.5 * s_h ** 2 * w2_42)
                    P = 16.0 * c_h * (1.0 + w2_42) ** (-gam_h)
                    q = c_h * (np.exp(-s_h ** 2 * w2_42)
                               * (1.0 + w2_42)
                               ** (-gam_h)).sum(axis=(0, 1))
                    d_hat = np.where(q > d_c, d_c / 4.0,
                                     4.0 * d_c)
                    denom = q + d_hat
                    X = np.zeros((ex.N, ex.N), dtype=complex)
                    for a in range(2):
                        for b in range(2):
                            X[np.ix_(idx42[a], idx42[b])] = (
                                P[a, b] * (0.25 * g[a, b])
                                / denom * Y42)
                    x = np.fft.ifft2(X).real
                    return (float(np.linalg.norm(
                        x - x_true42)), d_c / d_true42)

                s_grid42 = np.arange(0.40, 1.601, 0.1)
                gam_grid42 = np.arange(1.0, 3.001, 0.25)
                fits42 = {
                    "A_gamfixed_trim2": fit42(s_grid42, [2.0], 0.02),
                    "B_gamfixed_trim5": fit42(s_grid42, [2.0], 0.05),
                    "C_joint_trim2": fit42(s_grid42, gam_grid42, 0.02),
                }
                errs42 = {}
                for sg in (0.005, 0.05, 0.5):
                    xg42 = m12_posterior(y42, s_true, 2.0,
                                         c42, sigma=sg)
                    errs42[sg] = float(np.linalg.norm(
                        xg42 - x_true42))
                row42 = {"kind": kind,
                         "err_under": errs42[0.005],
                         "err_oracle": errs42[0.05],
                         "err_over": errs42[0.5]}
                log42 = []
                for arm42, fit in fits42.items():
                    e42, r42 = err42(fit)
                    row42[arm42] = e42
                    row42[arm42 + "_ratio"] = r42
                    log42.append(
                        f"{arm42}: s_hat={fit[1]:.2f} "
                        f"gamma_hat={fit[2]:.2f} "
                        f"sigma_hat={fit[4]:.5f} k={fit[5]} "
                        f"err={e42:.3f} "
                        f"centre_ratio={r42:.3f}")
                m42_rows.append(row42)
                print(f"  M42 {kind} seed={seed} "
                      f"s_true={s_true}: "
                      + " | ".join(log42)
                      + f" err_under={errs42[0.005]:.3f} "
                      f"err_over={errs42[0.5]:.3f} "
                      f"err_oracle={errs42[0.05]:.3f}")
    for kind in ("natural", "lineart"):
        rows42 = [r for r in m42_rows if r["kind"] == kind]
        n42c = len(rows42)
        for arm42 in ("A_gamfixed_trim2",
                      "B_gamfixed_trim5",
                      "C_joint_trim2"):
            mean42 = {k: sum(r[k] for r in rows42) / n42c
                      for k in (arm42, "err_under",
                                "err_oracle", "err_over")}
            wt42 = sum(r[arm42] <= min(r["err_under"],
                                       r["err_over"]) + 1e-9
                       for r in rows42)
            centre_ok42 = sum(
                0.25 <= r[arm42 + "_ratio"] <= 4.0
                for r in rows42)
            print(f"SWEEP RESULT: M42-trimmed {kind} "
                  f"{arm42} mean {arm42}="
                  f"{mean42[arm42]:.3f} "
                  f"err_under={mean42['err_under']:.3f} "
                  f"err_over={mean42['err_over']:.3f} "
                  f"err_oracle={mean42['err_oracle']:.3f} "
                  f"ratio_oracle="
                  f"{mean42[arm42] / mean42['err_oracle']:.3f} "
                  f"wins_or_ties_vs_best_global="
                  f"{wt42}/{n42c} "
                  f"centre_within_4x={centre_ok42}/{n42c}")

    # M43: joint trim5 + winsorised Whittle (Report 41 spec). M42-B
    # (gamma fixed, trim5) passed lineart; M42-C (joint, trim2)
    # failed. Untested: joint at trim5, and winsorising (cap
    # ordinates at quantile, keep count) vs dropping. Arms:
    # A joint trim5; B joint winsor5; C gamma=2 winsor5.
    # Fresh seeds 85-87, same bars.
    m43_rows = []
    for kind in ("natural", "lineart"):
        for s_true in (0.8, 1.0, 1.3, 1.5):
            for seed in (85, 86, 87):
                base43 = one(kind, seed, s_true, sigma=0.05,
                             sigma_assumed=0.05)
                y43, c43 = base43["_y"], base43["_c13"]
                x_true43 = base43["_x_true"]
                n43 = y43.shape[0]
                idx43 = [np.arange(n43), np.arange(n43) + n43]
                w2_43 = np.stack([np.stack(
                    [ex.R2[np.ix_(idx43[a], idx43[b])]
                     for b in range(2)]) for a in range(2)])
                Y43 = np.fft.fft2(y43)
                pf43 = (np.abs(Y43) ** 2).ravel()
                mask43 = np.ones(pf43.size, dtype=bool)
                mask43[0] = False
                pm43 = pf43[mask43]
                sig_grid43 = 10.0 ** (-3.0 + 0.25
                                      * np.arange(13))
                noise43 = (float(n43 * n43)
                           * sig_grid43 ** 2)[:, None]
                d_mad43 = float(n43 * n43) \
                    * m28_mad_sigma_hat(y43) ** 2
                d_true43 = float(n43 * n43) * 0.05 ** 2

                def fit43(s_cands, gam_cands, trim, mode):
                    thr43 = np.quantile(pf43[1:], 1.0 - trim)
                    if mode == "winsor":
                        tmask43 = np.ones(pf43.size,
                                          dtype=bool)
                        tmask43[0] = False
                        pm43t = np.minimum(
                            pf43, thr43)[tmask43]
                    else:
                        tmask43 = pf43 <= thr43
                        tmask43[0] = False
                        pm43t = pf43[tmask43]
                    best = None
                    for s_cand in s_cands:
                        gauss = np.exp(-float(s_cand) ** 2
                                       * w2_43)
                        for gam_cand in gam_cands:
                            v = (gauss * (1.0 + w2_43)
                                 ** (-float(gam_cand))
                                 ).sum(axis=(0, 1)).ravel()
                            v = v[tmask43]

                            def nll(log_c, v=v):
                                var = (np.exp(log_c)[:, None]
                                       * v[None, :]
                                       + noise43)
                                return (np.log(var)
                                        + pm43t[None, :] / var
                                        ).sum(axis=1)

                            gr = (ex.math.sqrt(5.0) - 1.0) / 2.0
                            lo = np.full(13, -20.0)
                            hi = np.full(13, 20.0)
                            for _ in range(40):
                                c1 = hi - gr * (hi - lo)
                                c2 = lo + gr * (hi - lo)
                                left = nll(c1) < nll(c2)
                                hi = np.where(left, c2, hi)
                                lo = np.where(left, lo, c1)
                            log_c = 0.5 * (lo + hi)
                            nlls = nll(log_c)
                            k = int(np.argmin(nlls))
                            if best is None \
                                    or nlls[k] < best[0]:
                                best = (float(nlls[k]),
                                        float(s_cand),
                                        float(gam_cand),
                                        float(np.exp(
                                            log_c[k])),
                                        float(sig_grid43[k]),
                                        k)
                    return best

                def err43(fit):
                    _, s_h, gam_h, c_h, sig_h, k_h = fit
                    d_spec = float(n43 * n43) * sig_h ** 2
                    d_c = d_mad43 if k_h == 0 else d_spec
                    g = np.exp(-0.5 * s_h ** 2 * w2_43)
                    P = 16.0 * c_h * (1.0 + w2_43) ** (-gam_h)
                    q = c_h * (np.exp(-s_h ** 2 * w2_43)
                               * (1.0 + w2_43)
                               ** (-gam_h)).sum(axis=(0, 1))
                    d_hat = np.where(q > d_c, d_c / 4.0,
                                     4.0 * d_c)
                    denom = q + d_hat
                    X = np.zeros((ex.N, ex.N), dtype=complex)
                    for a in range(2):
                        for b in range(2):
                            X[np.ix_(idx43[a], idx43[b])] = (
                                P[a, b] * (0.25 * g[a, b])
                                / denom * Y43)
                    x = np.fft.ifft2(X).real
                    return (float(np.linalg.norm(
                        x - x_true43)), d_c / d_true43)

                s_grid43 = np.arange(0.40, 1.601, 0.1)
                gam_grid43 = np.arange(1.0, 3.001, 0.25)
                fits43 = {
                    "A_joint_trim5": fit43(
                        s_grid43, gam_grid43, 0.05, "trim"),
                    "B_joint_winsor5": fit43(
                        s_grid43, gam_grid43, 0.05, "winsor"),
                    "C_gamfixed_winsor5": fit43(
                        s_grid43, [2.0], 0.05, "winsor"),
                }
                errs43 = {}
                for sg in (0.005, 0.05, 0.5):
                    xg43 = m12_posterior(y43, s_true, 2.0,
                                         c43, sigma=sg)
                    errs43[sg] = float(np.linalg.norm(
                        xg43 - x_true43))
                row43 = {"kind": kind,
                         "err_under": errs43[0.005],
                         "err_oracle": errs43[0.05],
                         "err_over": errs43[0.5]}
                log43 = []
                for arm43, fit in fits43.items():
                    e43, r43 = err43(fit)
                    row43[arm43] = e43
                    row43[arm43 + "_ratio"] = r43
                    log43.append(
                        f"{arm43}: s_hat={fit[1]:.2f} "
                        f"gamma_hat={fit[2]:.2f} "
                        f"sigma_hat={fit[4]:.5f} k={fit[5]} "
                        f"err={e43:.3f} "
                        f"centre_ratio={r43:.3f}")
                m43_rows.append(row43)
                print(f"  M43 {kind} seed={seed} "
                      f"s_true={s_true}: "
                      + " | ".join(log43)
                      + f" err_under={errs43[0.005]:.3f} "
                      f"err_over={errs43[0.5]:.3f} "
                      f"err_oracle={errs43[0.05]:.3f}")
    for kind in ("natural", "lineart"):
        rows43 = [r for r in m43_rows if r["kind"] == kind]
        n43c = len(rows43)
        for arm43 in ("A_joint_trim5",
                      "B_joint_winsor5",
                      "C_gamfixed_winsor5"):
            mean43 = {k: sum(r[k] for r in rows43) / n43c
                      for k in (arm43, "err_under",
                                "err_oracle", "err_over")}
            wt43 = sum(r[arm43] <= min(r["err_under"],
                                       r["err_over"]) + 1e-9
                       for r in rows43)
            centre_ok43 = sum(
                0.25 <= r[arm43 + "_ratio"] <= 4.0
                for r in rows43)
            print(f"SWEEP RESULT: M43-jointtrim {kind} "
                  f"{arm43} mean {arm43}="
                  f"{mean43[arm43]:.3f} "
                  f"err_under={mean43['err_under']:.3f} "
                  f"err_over={mean43['err_over']:.3f} "
                  f"err_oracle={mean43['err_oracle']:.3f} "
                  f"ratio_oracle="
                  f"{mean43[arm43] / mean43['err_oracle']:.3f} "
                  f"wins_or_ties_vs_best_global="
                  f"{wt43}/{n43c} "
                  f"centre_within_4x={centre_ok43}/{n43c}")

    # M44: gamma-prior joint trim5 (Report 42 spec). M43 joint
    # arms floored gamma at 1.0 and failed lineart badly;
    # gamma freedom is the binding constraint. Arms: A gamma
    # restricted to [1.5,2.5]; B penalty 100*(gamma-2)^2 on
    # NLL; C penalty 400*(gamma-2)^2. All joint trim5.
    # Fresh seeds 88-90, same bars.
    m44_rows = []
    for kind in ("natural", "lineart"):
        for s_true in (0.8, 1.0, 1.3, 1.5):
            for seed in (88, 89, 90):
                base44 = one(kind, seed, s_true, sigma=0.05,
                             sigma_assumed=0.05)
                y44, c44 = base44["_y"], base44["_c13"]
                x_true44 = base44["_x_true"]
                n44 = y44.shape[0]
                idx44 = [np.arange(n44), np.arange(n44) + n44]
                w2_44 = np.stack([np.stack(
                    [ex.R2[np.ix_(idx44[a], idx44[b])]
                     for b in range(2)]) for a in range(2)])
                Y44 = np.fft.fft2(y44)
                pf44 = (np.abs(Y44) ** 2).ravel()
                mask44 = np.ones(pf44.size, dtype=bool)
                mask44[0] = False
                pm44 = pf44[mask44]
                sig_grid44 = 10.0 ** (-3.0 + 0.25
                                      * np.arange(13))
                noise44 = (float(n44 * n44)
                           * sig_grid44 ** 2)[:, None]
                d_mad44 = float(n44 * n44) \
                    * m28_mad_sigma_hat(y44) ** 2
                d_true44 = float(n44 * n44) * 0.05 ** 2

                def fit44(s_cands, gam_cands, trim, mode, pen=0.0):
                    thr44 = np.quantile(pf44[1:], 1.0 - trim)
                    if mode == "winsor":
                        tmask44 = np.ones(pf44.size,
                                          dtype=bool)
                        tmask44[0] = False
                        pm44t = np.minimum(
                            pf44, thr44)[tmask44]
                    else:
                        tmask44 = pf44 <= thr44
                        tmask44[0] = False
                        pm44t = pf44[tmask44]
                    best = None
                    for s_cand in s_cands:
                        gauss = np.exp(-float(s_cand) ** 2
                                       * w2_44)
                        for gam_cand in gam_cands:
                            v = (gauss * (1.0 + w2_44)
                                 ** (-float(gam_cand))
                                 ).sum(axis=(0, 1)).ravel()
                            v = v[tmask44]

                            def nll(log_c, v=v):
                                var = (np.exp(log_c)[:, None]
                                       * v[None, :]
                                       + noise44)
                                return (np.log(var)
                                        + pm44t[None, :] / var
                                        ).sum(axis=1)

                            gr = (ex.math.sqrt(5.0) - 1.0) / 2.0
                            lo = np.full(13, -20.0)
                            hi = np.full(13, 20.0)
                            for _ in range(40):
                                c1 = hi - gr * (hi - lo)
                                c2 = lo + gr * (hi - lo)
                                left = nll(c1) < nll(c2)
                                hi = np.where(left, c2, hi)
                                lo = np.where(left, lo, c1)
                            log_c = 0.5 * (lo + hi)
                            nlls = nll(log_c)
                            k = int(np.argmin(nlls))
                            score44 = float(nlls[k]) + pen * (float(gam_cand) - 2.0) ** 2
                            if best is None \
                                    or score44 < best[0]:
                                best = (score44,
                                        float(s_cand),
                                        float(gam_cand),
                                        float(np.exp(
                                            log_c[k])),
                                        float(sig_grid44[k]),
                                        k)
                    return best

                def err44(fit):
                    _, s_h, gam_h, c_h, sig_h, k_h = fit
                    d_spec = float(n44 * n44) * sig_h ** 2
                    d_c = d_mad44 if k_h == 0 else d_spec
                    g = np.exp(-0.5 * s_h ** 2 * w2_44)
                    P = 16.0 * c_h * (1.0 + w2_44) ** (-gam_h)
                    q = c_h * (np.exp(-s_h ** 2 * w2_44)
                               * (1.0 + w2_44)
                               ** (-gam_h)).sum(axis=(0, 1))
                    d_hat = np.where(q > d_c, d_c / 4.0,
                                     4.0 * d_c)
                    denom = q + d_hat
                    X = np.zeros((ex.N, ex.N), dtype=complex)
                    for a in range(2):
                        for b in range(2):
                            X[np.ix_(idx44[a], idx44[b])] = (
                                P[a, b] * (0.25 * g[a, b])
                                / denom * Y44)
                    x = np.fft.ifft2(X).real
                    return (float(np.linalg.norm(
                        x - x_true44)), d_c / d_true44)

                s_grid44 = np.arange(0.40, 1.601, 0.1)
                gam_grid44 = np.arange(1.0, 3.001, 0.25)
                fits44 = {
                    "A_gamrange_trim5": fit44(
                        s_grid44,
                        np.arange(1.5, 2.501, 0.25),
                        0.05, "trim"),
                    "B_gampen100_trim5": fit44(
                        s_grid44, gam_grid44, 0.05, "trim",
                        pen=100.0),
                    "C_gampen400_trim5": fit44(
                        s_grid44, gam_grid44, 0.05, "trim",
                        pen=400.0),
                }
                errs44 = {}
                for sg in (0.005, 0.05, 0.5):
                    xg44 = m12_posterior(y44, s_true, 2.0,
                                         c44, sigma=sg)
                    errs44[sg] = float(np.linalg.norm(
                        xg44 - x_true44))
                row44 = {"kind": kind,
                         "err_under": errs44[0.005],
                         "err_oracle": errs44[0.05],
                         "err_over": errs44[0.5]}
                log44 = []
                for arm44, fit in fits44.items():
                    e44, r44 = err44(fit)
                    row44[arm44] = e44
                    row44[arm44 + "_ratio"] = r44
                    log44.append(
                        f"{arm44}: s_hat={fit[1]:.2f} "
                        f"gamma_hat={fit[2]:.2f} "
                        f"sigma_hat={fit[4]:.5f} k={fit[5]} "
                        f"err={e44:.3f} "
                        f"centre_ratio={r44:.3f}")
                m44_rows.append(row44)
                print(f"  M44 {kind} seed={seed} "
                      f"s_true={s_true}: "
                      + " | ".join(log44)
                      + f" err_under={errs44[0.005]:.3f} "
                      f"err_over={errs44[0.5]:.3f} "
                      f"err_oracle={errs44[0.05]:.3f}")
    for kind in ("natural", "lineart"):
        rows44 = [r for r in m44_rows if r["kind"] == kind]
        n44c = len(rows44)
        for arm44 in ("A_gamrange_trim5",
                      "B_gampen100_trim5",
                      "C_gampen400_trim5"):
            mean44 = {k: sum(r[k] for r in rows44) / n44c
                      for k in (arm44, "err_under",
                                "err_oracle", "err_over")}
            wt44 = sum(r[arm44] <= min(r["err_under"],
                                       r["err_over"]) + 1e-9
                       for r in rows44)
            centre_ok44 = sum(
                0.25 <= r[arm44 + "_ratio"] <= 4.0
                for r in rows44)
            print(f"SWEEP RESULT: M44-gamprior {kind} "
                  f"{arm44} mean {arm44}="
                  f"{mean44[arm44]:.3f} "
                  f"err_under={mean44['err_under']:.3f} "
                  f"err_over={mean44['err_over']:.3f} "
                  f"err_oracle={mean44['err_oracle']:.3f} "
                  f"ratio_oracle="
                  f"{mean44[arm44] / mean44['err_oracle']:.3f} "
                  f"wins_or_ties_vs_best_global="
                  f"{wt44}/{n44c} "
                  f"centre_within_4x={centre_ok44}/{n44c}")
    # M45: fixed-gamma replication + s correction (Report 43 spec).
    # M44 gamma prior failed both classes (wins bar);
    # fixed-gamma trim5 (M42-B) is the only pass so far.
    # Arms: A fixed gamma=2 trim5 replication; B same fit,
    # s_hat+0.1 at reconstruction; C same fit, s_hat shrunk
    # toward 1.15 by 0.8. Oracle wins ceiling printed.
    # Fresh seeds 91-93, same bars.
    m45_rows = []
    for kind in ("natural", "lineart"):
        for s_true in (0.8, 1.0, 1.3, 1.5):
            for seed in (91, 92, 93):
                base45 = one(kind, seed, s_true, sigma=0.05,
                             sigma_assumed=0.05)
                y45, c45 = base45["_y"], base45["_c13"]
                x_true45 = base45["_x_true"]
                n45 = y45.shape[0]
                idx45 = [np.arange(n45), np.arange(n45) + n45]
                w2_45 = np.stack([np.stack(
                    [ex.R2[np.ix_(idx45[a], idx45[b])]
                     for b in range(2)]) for a in range(2)])
                Y45 = np.fft.fft2(y45)
                pf45 = (np.abs(Y45) ** 2).ravel()
                mask45 = np.ones(pf45.size, dtype=bool)
                mask45[0] = False
                pm45 = pf45[mask45]
                sig_grid45 = 10.0 ** (-3.0 + 0.25
                                      * np.arange(13))
                noise45 = (float(n45 * n45)
                           * sig_grid45 ** 2)[:, None]
                d_mad45 = float(n45 * n45) \
                    * m28_mad_sigma_hat(y45) ** 2
                d_true45 = float(n45 * n45) * 0.05 ** 2

                def fit45(s_cands, gam_cands, trim, mode, pen=0.0):
                    thr45 = np.quantile(pf45[1:], 1.0 - trim)
                    if mode == "winsor":
                        tmask45 = np.ones(pf45.size,
                                          dtype=bool)
                        tmask45[0] = False
                        pm45t = np.minimum(
                            pf45, thr45)[tmask45]
                    else:
                        tmask45 = pf45 <= thr45
                        tmask45[0] = False
                        pm45t = pf45[tmask45]
                    best = None
                    for s_cand in s_cands:
                        gauss = np.exp(-float(s_cand) ** 2
                                       * w2_45)
                        for gam_cand in gam_cands:
                            v = (gauss * (1.0 + w2_45)
                                 ** (-float(gam_cand))
                                 ).sum(axis=(0, 1)).ravel()
                            v = v[tmask45]

                            def nll(log_c, v=v):
                                var = (np.exp(log_c)[:, None]
                                       * v[None, :]
                                       + noise45)
                                return (np.log(var)
                                        + pm45t[None, :] / var
                                        ).sum(axis=1)

                            gr = (ex.math.sqrt(5.0) - 1.0) / 2.0
                            lo = np.full(13, -20.0)
                            hi = np.full(13, 20.0)
                            for _ in range(40):
                                c1 = hi - gr * (hi - lo)
                                c2 = lo + gr * (hi - lo)
                                left = nll(c1) < nll(c2)
                                hi = np.where(left, c2, hi)
                                lo = np.where(left, lo, c1)
                            log_c = 0.5 * (lo + hi)
                            nlls = nll(log_c)
                            k = int(np.argmin(nlls))
                            score45 = float(nlls[k]) + pen * (float(gam_cand) - 2.0) ** 2
                            if best is None \
                                    or score45 < best[0]:
                                best = (score45,
                                        float(s_cand),
                                        float(gam_cand),
                                        float(np.exp(
                                            log_c[k])),
                                        float(sig_grid45[k]),
                                        k)
                    return best

                def err45(fit, s_use=None):
                    _, s_h, gam_h, c_h, sig_h, k_h = fit
                    if s_use is not None:
                        s_h = s_use
                    d_spec = float(n45 * n45) * sig_h ** 2
                    d_c = d_mad45 if k_h == 0 else d_spec
                    g = np.exp(-0.5 * s_h ** 2 * w2_45)
                    P = 16.0 * c_h * (1.0 + w2_45) ** (-gam_h)
                    q = c_h * (np.exp(-s_h ** 2 * w2_45)
                               * (1.0 + w2_45)
                               ** (-gam_h)).sum(axis=(0, 1))
                    d_hat = np.where(q > d_c, d_c / 4.0,
                                     4.0 * d_c)
                    denom = q + d_hat
                    X = np.zeros((ex.N, ex.N), dtype=complex)
                    for a in range(2):
                        for b in range(2):
                            X[np.ix_(idx45[a], idx45[b])] = (
                                P[a, b] * (0.25 * g[a, b])
                                / denom * Y45)
                    x = np.fft.ifft2(X).real
                    return (float(np.linalg.norm(
                        x - x_true45)), d_c / d_true45)

                s_grid45 = np.arange(0.40, 1.601, 0.1)
                gam_grid45 = np.arange(1.0, 3.001, 0.25)
                fit_a45 = fit45(s_grid45,
                                np.array([2.0]),
                                0.05, "trim")
                fits45 = {
                    "A_fixedgam_trim5": fit_a45,
                    "B_splus_trim5": fit_a45,
                    "C_sshrink_trim5": fit_a45,
                }
                errs45 = {}
                for sg in (0.005, 0.05, 0.5):
                    xg45 = m12_posterior(y45, s_true, 2.0,
                                         c45, sigma=sg)
                    errs45[sg] = float(np.linalg.norm(
                        xg45 - x_true45))
                row45 = {"kind": kind,
                         "err_under": errs45[0.005],
                         "err_oracle": errs45[0.05],
                         "err_over": errs45[0.5]}
                log45 = []
                for arm45, fit in fits45.items():
                    if arm45 == "B_splus_trim5":
                        s_use45 = fit[1] + 0.1
                    elif arm45 == "C_sshrink_trim5":
                        s_use45 = 1.15 + 0.8 * (fit[1] - 1.15)
                    else:
                        s_use45 = None
                    e45, r45 = err45(fit, s_use45)
                    row45[arm45] = e45
                    row45[arm45 + "_ratio"] = r45
                    log45.append(
                        f"{arm45}: s_hat={fit[1]:.2f} "
                        f"gamma_hat={fit[2]:.2f} "
                        f"sigma_hat={fit[4]:.5f} k={fit[5]} "
                        f"err={e45:.3f} "
                        f"centre_ratio={r45:.3f}")
                m45_rows.append(row45)
                print(f"  M45 {kind} seed={seed} "
                      f"s_true={s_true}: "
                      + " | ".join(log45)
                      + f" err_under={errs45[0.005]:.3f} "
                      f"err_over={errs45[0.5]:.3f} "
                      f"err_oracle={errs45[0.05]:.3f}")
    for kind in ("natural", "lineart"):
        rows45 = [r for r in m45_rows if r["kind"] == kind]
        n45c = len(rows45)
        for arm45 in ("A_fixedgam_trim5",
                      "B_splus_trim5",
                      "C_sshrink_trim5"):
            mean45 = {k: sum(r[k] for r in rows45) / n45c
                      for k in (arm45, "err_under",
                                "err_oracle", "err_over")}
            wt45 = sum(r[arm45] <= min(r["err_under"],
                                       r["err_over"]) + 1e-9
                       for r in rows45)
            oracle_wt45 = sum(
                r["err_oracle"] <= min(r["err_under"],
                                       r["err_over"]) + 1e-9
                for r in rows45)
            centre_ok45 = sum(
                0.25 <= r[arm45 + "_ratio"] <= 4.0
                for r in rows45)
            print(f"SWEEP RESULT: M45-scorrect {kind} "
                  f"{arm45} mean {arm45}="
                  f"{mean45[arm45]:.3f} "
                  f"err_under={mean45['err_under']:.3f} "
                  f"err_over={mean45['err_over']:.3f} "
                  f"err_oracle={mean45['err_oracle']:.3f} "
                  f"ratio_oracle="
                  f"{mean45[arm45] / mean45['err_oracle']:.3f} "
                  f"wins_or_ties_vs_best_global="
                  f"{wt45}/{n45c} "
                  f"centre_within_4x={centre_ok45}/{n45c} "
                  f"oracle_wins={oracle_wt45}/{n45c}")
    # M46: C-shrink replication on fresh seeds 94-96 (Report 44 spec).
    # M44 gamma prior failed both classes (wins bar);
    # fixed-gamma trim5 (M42-B) is the only pass so far.
    # Arms: A fixed gamma=2 trim5 replication; B same fit,
    # s_hat+0.1 at reconstruction; C same fit, s_hat shrunk
    # toward 1.15 by 0.8. Oracle wins ceiling printed.
    # Fresh seeds 94-96, same bars (last block only).
    m46_rows = []
    for kind in ("natural", "lineart"):
        for s_true in (0.8, 1.0, 1.3, 1.5):
            for seed in (94, 95, 96):
                base46 = one(kind, seed, s_true, sigma=0.05,
                             sigma_assumed=0.05)
                y46, c46 = base46["_y"], base46["_c13"]
                x_true46 = base46["_x_true"]
                n46 = y46.shape[0]
                idx46 = [np.arange(n46), np.arange(n46) + n46]
                w2_46 = np.stack([np.stack(
                    [ex.R2[np.ix_(idx46[a], idx46[b])]
                     for b in range(2)]) for a in range(2)])
                Y46 = np.fft.fft2(y46)
                pf46 = (np.abs(Y46) ** 2).ravel()
                mask46 = np.ones(pf46.size, dtype=bool)
                mask46[0] = False
                pm46 = pf46[mask46]
                sig_grid46 = 10.0 ** (-3.0 + 0.25
                                      * np.arange(13))
                noise46 = (float(n46 * n46)
                           * sig_grid46 ** 2)[:, None]
                d_mad46 = float(n46 * n46) \
                    * m28_mad_sigma_hat(y46) ** 2
                d_true46 = float(n46 * n46) * 0.05 ** 2

                def fit46(s_cands, gam_cands, trim, mode, pen=0.0):
                    thr46 = np.quantile(pf46[1:], 1.0 - trim)
                    if mode == "winsor":
                        tmask46 = np.ones(pf46.size,
                                          dtype=bool)
                        tmask46[0] = False
                        pm46t = np.minimum(
                            pf46, thr46)[tmask46]
                    else:
                        tmask46 = pf46 <= thr46
                        tmask46[0] = False
                        pm46t = pf46[tmask46]
                    best = None
                    for s_cand in s_cands:
                        gauss = np.exp(-float(s_cand) ** 2
                                       * w2_46)
                        for gam_cand in gam_cands:
                            v = (gauss * (1.0 + w2_46)
                                 ** (-float(gam_cand))
                                 ).sum(axis=(0, 1)).ravel()
                            v = v[tmask46]

                            def nll(log_c, v=v):
                                var = (np.exp(log_c)[:, None]
                                       * v[None, :]
                                       + noise46)
                                return (np.log(var)
                                        + pm46t[None, :] / var
                                        ).sum(axis=1)

                            gr = (ex.math.sqrt(5.0) - 1.0) / 2.0
                            lo = np.full(13, -20.0)
                            hi = np.full(13, 20.0)
                            for _ in range(40):
                                c1 = hi - gr * (hi - lo)
                                c2 = lo + gr * (hi - lo)
                                left = nll(c1) < nll(c2)
                                hi = np.where(left, c2, hi)
                                lo = np.where(left, lo, c1)
                            log_c = 0.5 * (lo + hi)
                            nlls = nll(log_c)
                            k = int(np.argmin(nlls))
                            score46 = float(nlls[k]) + pen * (float(gam_cand) - 2.0) ** 2
                            if best is None \
                                    or score46 < best[0]:
                                best = (score46,
                                        float(s_cand),
                                        float(gam_cand),
                                        float(np.exp(
                                            log_c[k])),
                                        float(sig_grid46[k]),
                                        k)
                    return best

                def err46(fit, s_use=None):
                    _, s_h, gam_h, c_h, sig_h, k_h = fit
                    if s_use is not None:
                        s_h = s_use
                    d_spec = float(n46 * n46) * sig_h ** 2
                    d_c = d_mad46 if k_h == 0 else d_spec
                    g = np.exp(-0.5 * s_h ** 2 * w2_46)
                    P = 16.0 * c_h * (1.0 + w2_46) ** (-gam_h)
                    q = c_h * (np.exp(-s_h ** 2 * w2_46)
                               * (1.0 + w2_46)
                               ** (-gam_h)).sum(axis=(0, 1))
                    d_hat = np.where(q > d_c, d_c / 4.0,
                                     4.0 * d_c)
                    denom = q + d_hat
                    X = np.zeros((ex.N, ex.N), dtype=complex)
                    for a in range(2):
                        for b in range(2):
                            X[np.ix_(idx46[a], idx46[b])] = (
                                P[a, b] * (0.25 * g[a, b])
                                / denom * Y46)
                    x = np.fft.ifft2(X).real
                    return (float(np.linalg.norm(
                        x - x_true46)), d_c / d_true46)

                s_grid46 = np.arange(0.40, 1.601, 0.1)
                gam_grid46 = np.arange(1.0, 3.001, 0.25)
                fit_a46 = fit46(s_grid46,
                                np.array([2.0]),
                                0.05, "trim")
                fits46 = {
                    "A_fixedgam_trim5": fit_a46,
                    "B_splus_trim5": fit_a46,
                    "C_sshrink_trim5": fit_a46,
                }
                errs46 = {}
                for sg in (0.005, 0.05, 0.5):
                    xg46 = m12_posterior(y46, s_true, 2.0,
                                         c46, sigma=sg)
                    errs46[sg] = float(np.linalg.norm(
                        xg46 - x_true46))
                row46 = {"kind": kind,
                         "err_under": errs46[0.005],
                         "err_oracle": errs46[0.05],
                         "err_over": errs46[0.5]}
                log46 = []
                for arm46, fit in fits46.items():
                    if arm46 == "B_splus_trim5":
                        s_use46 = fit[1] + 0.1
                    elif arm46 == "C_sshrink_trim5":
                        s_use46 = 1.15 + 0.8 * (fit[1] - 1.15)
                    else:
                        s_use46 = None
                    e46, r46 = err46(fit, s_use46)
                    row46[arm46] = e46
                    row46[arm46 + "_ratio"] = r46
                    log46.append(
                        f"{arm46}: s_hat={fit[1]:.2f} "
                        f"gamma_hat={fit[2]:.2f} "
                        f"sigma_hat={fit[4]:.5f} k={fit[5]} "
                        f"err={e46:.3f} "
                        f"centre_ratio={r46:.3f}")
                m46_rows.append(row46)
                print(f"  M46 {kind} seed={seed} "
                      f"s_true={s_true}: "
                      + " | ".join(log46)
                      + f" err_under={errs46[0.005]:.3f} "
                      f"err_over={errs46[0.5]:.3f} "
                      f"err_oracle={errs46[0.05]:.3f}")
    for kind in ("natural", "lineart"):
        rows46 = [r for r in m46_rows if r["kind"] == kind]
        n46c = len(rows46)
        for arm46 in ("A_fixedgam_trim5",
                      "B_splus_trim5",
                      "C_sshrink_trim5"):
            mean46 = {k: sum(r[k] for r in rows46) / n46c
                      for k in (arm46, "err_under",
                                "err_oracle", "err_over")}
            wt46 = sum(r[arm46] <= min(r["err_under"],
                                       r["err_over"]) + 1e-9
                       for r in rows46)
            oracle_wt46 = sum(
                r["err_oracle"] <= min(r["err_under"],
                                       r["err_over"]) + 1e-9
                for r in rows46)
            centre_ok46 = sum(
                0.25 <= r[arm46 + "_ratio"] <= 4.0
                for r in rows46)
            print(f"SWEEP RESULT: M46-replication {kind} "
                  f"{arm46} mean {arm46}="
                  f"{mean46[arm46]:.3f} "
                  f"err_under={mean46['err_under']:.3f} "
                  f"err_over={mean46['err_over']:.3f} "
                  f"err_oracle={mean46['err_oracle']:.3f} "
                  f"ratio_oracle="
                  f"{mean46[arm46] / mean46['err_oracle']:.3f} "
                  f"wins_or_ties_vs_best_global="
                  f"{wt46}/{n46c} "
                  f"centre_within_4x={centre_ok46}/{n46c} "
                  f"oracle_wins={oracle_wt46}/{n46c}")
    # M47: C-shrink sigma-robustness, seeds 97-99 (Report 45 spec).
    # M44 gamma prior failed both classes (wins bar);
    # fixed-gamma trim5 (M42-B) is the only pass so far.
    # Arms: A fixed gamma=2 trim5 replication; B same fit,
    # s_hat+0.1 at reconstruction; C same fit, s_hat shrunk
    # toward 1.15 by 0.8. Oracle wins ceiling printed.
    # Fresh seeds 97-99, same bars (last block only).
    m47_rows = []
    for kind in ("natural", "lineart"):
        for sig_true47 in (0.02, 0.10):
            for s_true in (0.8, 1.0, 1.3, 1.5):
                for seed in (97, 98, 99):
                    base47 = one(kind, seed, s_true, sigma=sig_true47,
                                 sigma_assumed=sig_true47)
                    y47, c47 = base47["_y"], base47["_c13"]
                    x_true47 = base47["_x_true"]
                    n47 = y47.shape[0]
                    idx47 = [np.arange(n47), np.arange(n47) + n47]
                    w2_47 = np.stack([np.stack(
                        [ex.R2[np.ix_(idx47[a], idx47[b])]
                         for b in range(2)]) for a in range(2)])
                    Y47 = np.fft.fft2(y47)
                    pf47 = (np.abs(Y47) ** 2).ravel()
                    mask47 = np.ones(pf47.size, dtype=bool)
                    mask47[0] = False
                    pm47 = pf47[mask47]
                    sig_grid47 = 10.0 ** (-3.0 + 0.25
                                          * np.arange(13))
                    noise47 = (float(n47 * n47)
                               * sig_grid47 ** 2)[:, None]
                    d_mad47 = float(n47 * n47) \
                        * m28_mad_sigma_hat(y47) ** 2
                    d_true47 = float(n47 * n47) * sig_true47 ** 2

                    def fit47(s_cands, gam_cands, trim, mode, pen=0.0):
                        thr47 = np.quantile(pf47[1:], 1.0 - trim)
                        if mode == "winsor":
                            tmask47 = np.ones(pf47.size,
                                              dtype=bool)
                            tmask47[0] = False
                            pm47t = np.minimum(
                                pf47, thr47)[tmask47]
                        else:
                            tmask47 = pf47 <= thr47
                            tmask47[0] = False
                            pm47t = pf47[tmask47]
                        best = None
                        for s_cand in s_cands:
                            gauss = np.exp(-float(s_cand) ** 2
                                           * w2_47)
                            for gam_cand in gam_cands:
                                v = (gauss * (1.0 + w2_47)
                                     ** (-float(gam_cand))
                                     ).sum(axis=(0, 1)).ravel()
                                v = v[tmask47]

                                def nll(log_c, v=v):
                                    var = (np.exp(log_c)[:, None]
                                           * v[None, :]
                                           + noise47)
                                    return (np.log(var)
                                            + pm47t[None, :] / var
                                            ).sum(axis=1)

                                gr = (ex.math.sqrt(5.0) - 1.0) / 2.0
                                lo = np.full(13, -20.0)
                                hi = np.full(13, 20.0)
                                for _ in range(40):
                                    c1 = hi - gr * (hi - lo)
                                    c2 = lo + gr * (hi - lo)
                                    left = nll(c1) < nll(c2)
                                    hi = np.where(left, c2, hi)
                                    lo = np.where(left, lo, c1)
                                log_c = 0.5 * (lo + hi)
                                nlls = nll(log_c)
                                k = int(np.argmin(nlls))
                                score47 = float(nlls[k]) + pen * (float(gam_cand) - 2.0) ** 2
                                if best is None \
                                        or score47 < best[0]:
                                    best = (score47,
                                            float(s_cand),
                                            float(gam_cand),
                                            float(np.exp(
                                                log_c[k])),
                                            float(sig_grid47[k]),
                                            k)
                        return best

                    def err47(fit, s_use=None):
                        _, s_h, gam_h, c_h, sig_h, k_h = fit
                        if s_use is not None:
                            s_h = s_use
                        d_spec = float(n47 * n47) * sig_h ** 2
                        d_c = d_mad47 if k_h == 0 else d_spec
                        g = np.exp(-0.5 * s_h ** 2 * w2_47)
                        P = 16.0 * c_h * (1.0 + w2_47) ** (-gam_h)
                        q = c_h * (np.exp(-s_h ** 2 * w2_47)
                                   * (1.0 + w2_47)
                                   ** (-gam_h)).sum(axis=(0, 1))
                        d_hat = np.where(q > d_c, d_c / 4.0,
                                         4.0 * d_c)
                        denom = q + d_hat
                        X = np.zeros((ex.N, ex.N), dtype=complex)
                        for a in range(2):
                            for b in range(2):
                                X[np.ix_(idx47[a], idx47[b])] = (
                                    P[a, b] * (0.25 * g[a, b])
                                    / denom * Y47)
                        x = np.fft.ifft2(X).real
                        return (float(np.linalg.norm(
                            x - x_true47)), d_c / d_true47)

                    s_grid47 = np.arange(0.40, 1.601, 0.1)
                    gam_grid47 = np.arange(1.0, 3.001, 0.25)
                    fit_a47 = fit47(s_grid47,
                                    np.array([2.0]),
                                    0.05, "trim")
                    fits47 = {
                        "A_fixedgam_trim5": fit_a47,
                        "B_splus_trim5": fit_a47,
                        "C_sshrink_trim5": fit_a47,
                    }
                    errs47 = {}
                    for sg in (sig_true47 / 10.0, sig_true47,
                               sig_true47 * 10.0):
                        xg47 = m12_posterior(y47, s_true, 2.0,
                                             c47, sigma=sg)
                        errs47[sg] = float(np.linalg.norm(
                            xg47 - x_true47))
                    row47 = {"kind": kind, "sigma": sig_true47,
                             "err_under": errs47[sig_true47 / 10.0],
                             "err_oracle": errs47[sig_true47],
                             "err_over": errs47[sig_true47 * 10.0]}
                    log47 = []
                    for arm47, fit in fits47.items():
                        if arm47 == "B_splus_trim5":
                            s_use47 = fit[1] + 0.1
                        elif arm47 == "C_sshrink_trim5":
                            s_use47 = 1.15 + 0.8 * (fit[1] - 1.15)
                        else:
                            s_use47 = None
                        e47, r47 = err47(fit, s_use47)
                        row47[arm47] = e47
                        row47[arm47 + "_ratio"] = r47
                        log47.append(
                            f"{arm47}: s_hat={fit[1]:.2f} "
                            f"gamma_hat={fit[2]:.2f} "
                            f"sigma_hat={fit[4]:.5f} k={fit[5]} "
                            f"err={e47:.3f} "
                            f"centre_ratio={r47:.3f}")
                    m47_rows.append(row47)
                    print(f"  M47 {kind} sigma={sig_true47} seed={seed} "
                          f"s_true={s_true}: "
                          + " | ".join(log47)
                          + f" err_under={errs47[sig_true47 / 10.0]:.3f} "
                          f"err_over={errs47[sig_true47 * 10.0]:.3f} "
                          f"err_oracle={errs47[sig_true47]:.3f}")
    for kind in ("natural", "lineart"):
        for sig_true47 in (0.02, 0.10):
            rows47 = [r for r in m47_rows
                      if r["kind"] == kind
                      and r["sigma"] == sig_true47]
            n47c = len(rows47)
            for arm47 in ("A_fixedgam_trim5",
                          "B_splus_trim5",
                          "C_sshrink_trim5"):
                mean47 = {k: sum(r[k] for r in rows47) / n47c
                          for k in (arm47, "err_under",
                                    "err_oracle", "err_over")}
                wt47 = sum(r[arm47] <= min(r["err_under"],
                                           r["err_over"]) + 1e-9
                           for r in rows47)
                oracle_wt47 = sum(
                    r["err_oracle"] <= min(r["err_under"],
                                           r["err_over"]) + 1e-9
                    for r in rows47)
                centre_ok47 = sum(
                    0.25 <= r[arm47 + "_ratio"] <= 4.0
                    for r in rows47)
                print(f"SWEEP RESULT: M47-sigma {kind} sigma={sig_true47} "
                      f"{arm47} mean {arm47}="
                      f"{mean47[arm47]:.3f} "
                      f"err_under={mean47['err_under']:.3f} "
                      f"err_over={mean47['err_over']:.3f} "
                      f"err_oracle={mean47['err_oracle']:.3f} "
                      f"ratio_oracle="
                      f"{mean47[arm47] / mean47['err_oracle']:.3f} "
                      f"wins_or_ties_vs_best_global="
                      f"{wt47}/{n47c} "
                      f"centre_within_4x={centre_ok47}/{n47c} "
                      f"oracle_wins={oracle_wt47}/{n47c}")
