# OFCDR Stage 4 — Report 8: M10 Rejected; Alias-Aware M10b

**CI run:** 53177724636 (commit ab3e11b, GREEN). Same 24 cases.
M10 was the pre-registered spectral \(\hat s\) diagnostic of Report 7
(no oracle, no reconstruction).

## Verdict (numbers from CI log)

- **\(|\hat s-s_{\text{true}}|\le0.2\) in 6/24 cases** (all six at
  \(s_{\text{true}}=0.6\)). Pre-registered rejection triggered
  (\(\le12/24\)); continuation bar \(\ge18/24\) not met.
- Mean \(\hat s\) by \(s_{\text{true}}\): 0.525 (0.6), 0.675 (1.0),
  0.750 (1.2), 0.850 (1.4) — strictly increasing, so the monotone
  regime-separation half of the bar **passed**, but estimates are
  compressed and biased low for \(s_{\text{true}}\ge1.0\)
  (errors 0.25–0.65).
- \(\hat\beta\) splits by image kind (natural \(\approx0\),
  lineart \(\approx0.5\)–\(1.1\)), i.e. the free power-law exponent
  is absorbing image-class spectral shape, not just blur.

## Mechanism

- **PROVEN** (algebra): M10 fitted \(\log P(\rho)=a-2\beta\log\rho
  -s^2\rho^2\) at LR angular frequency \(\rho\), but the blur acts
  at HR frequency \(\omega=\rho/2\) (factor-2 decimation), so the
  true Gaussian factor in \(\rho\) is \(e^{-s_{\text{true}}^2\rho^2/4}\):
  M10's \(s\) is on the wrong frequency scale by a factor 2, and
  the observed \(\hat s\) values sit above \(s_{\text{true}}/2\)
  only because truth-spectrum curvature (natural
  \((1+\omega^2)^{-1.8}\) power; lineart's extra 0.7 blur) adds
  apparent Gaussian rolloff. Rescaling alone would overshoot
  (\(2\hat s\approx1.05\)–\(1.70\)), so this is not a one-line fix.
- **PROVEN** (forward model): decimation folds four HR modes
  \(\omega_k\) (per-axis \(\rho/2\) and \(\rho/2\pm\pi\)) into each
  LR bin, so \(P_y(\rho)=\sum_k C|\omega_k|^{-2\beta}
  e^{-s^2|\omega_k|^2}+\text{noise}\), not a single-mode power law.
  M10 ignored the three alias terms, which flatten the observed
  spectrum exactly where blur should steepen it — a bias toward
  small \(\hat s\) growing with \(s_{\text{true}}\), matching the
  observed compression.
- **CONJECTURE**: with the alias-aware forward model, \(s\) and
  \(\beta\) may still be confounded over a finite band (spectral
  curvature vs Gaussian rolloff); M10b tests this rather than
  assuming it away.
- Novelty remains **UNVERIFIED**; no advantage claim is made.

## What survives

Report 6's core finding is untouched: at oracle scale the M7
direction beats Wiener 20/24; scale is the binding loss. M9
(anchored residual) and M10 (single-mode spectrum) are both
rejected as \(s\)-estimators. The spectrum of \(y\) does carry
monotone \(s_{\text{true}}\) signal (means strictly increasing),
so one corrected spectral attempt is justified before abandoning
the spectral route.

## Next (this push): M10b alias-aware spectral \(\hat s\), no oracle

Diagnostic only — no reconstruction, no advantage claim. Same bins
as M10 (LR \(|\rho|\in[0.3,2.5]\), DC excluded) for comparability;
only the forward model changes:
\(\log P_y(\rho)=a+\log\sum_{k=1}^{4}
\exp(-2\beta\log|\omega_k|-s^2|\omega_k|^2)\),
grid \(s\in\{0.40,0.45,\dots,1.60\}\),
\(\beta\in\{0,0.05,\dots,2.0\}\), \(a\) fit by mean residual;
\((\hat s,\hat\beta)\) minimise SSE of \(\log P_y\).

Pre-registered criteria (same bars as M10): M10b is rejected as an
\(s\)-estimator if \(|\hat s-s_{\text{true}}|\le0.2\) in
\(\le12/24\) cases. Continuation bar: \(\ge18/24\) within 0.2
**and** mean \(\hat s\) strictly increasing across
\(s_{\text{true}}=0.6,1.0,1.2,1.4\). If it passes, M11 may use
\(\hat s\) to rescale \(z_7\) (still no novelty claim without the
blind-estimation prior-art audit). If it fails, the spectral route
is closed and scale must come from elsewhere (e.g. SURE/GCV risk
estimation or held-out-frequency cross-validation), reported as a
failure, not routed around.
