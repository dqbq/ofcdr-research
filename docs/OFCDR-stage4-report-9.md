# OFCDR Stage 4 — Report 9: M10b Rejected; Spectral Route Closed, M11 Whittle/Matérn Scale

**CI run:** 53179058439 (commit 833b34c, GREEN). Same 24 cases.
M10b was the pre-registered alias-aware spectral \(\hat s\) diagnostic
of Report 8 (no oracle, no reconstruction).

## Verdict (numbers from CI log)

- **\(|\hat s-s_{\text{true}}|\le0.2\) in 9/24 cases** (natural 3/12,
  lineart 6/12). Pre-registered rejection triggered (\(\le12/24\));
  continuation bar \(\ge18/24\) not met. Per Report 8, the
  log-power spectral route is **closed**; no further tweaking of
  that estimator.
- Mean \(\hat s\) by \(s_{\text{true}}\): 1.017 (0.6), 1.317 (1.0),
  1.483 (1.2), 1.583 (1.4) — strictly increasing (monotone half
  passed again) but now biased **high** by 0.18–0.42, reversing
  M10's low bias. \(\hat s\) hits the grid ceiling 1.60 in 5/12
  natural cases.
- \(\hat\beta\) again splits by class (natural \(\approx0\)–0.4,
  lineart \(\approx0.55\)–1.15): the power-law family is absorbing
  image-class spectrum, not isolating blur.

## Mechanism (labelled)

- **PROVEN** (generator algebra): lineart truth is itself blurred by
  0.7 before degradation, so its observed Gaussian factor is
  \(e^{-(s_{\text{true}}^2+0.49)|\omega|^2}\); any spectrum-only
  estimator sees effective \(s_{\text{eff}}=\sqrt{s_{\text{true}}^2+0.49}\)
  \(=0.922,1.221,1.389,1.566\) at \(s_{\text{true}}=0.6,1.0,1.2,1.4\).
  Observed lineart means \(0.833,1.200,1.400,1.567\) track
  \(s_{\text{eff}}\), not \(s_{\text{true}}\). Blur-vs-truth-smoothness
  is therefore **not identifiable from \(y\)'s spectrum alone**
  without a prior that fixes truth smoothness — a structural limit,
  not an estimator bug.
- **PROVEN** (model mismatch): natural truth power is
  \((1+|\omega|^2)^{-1.8}\), flat at low frequency; the fitted
  \(|\omega|^{-2\beta}\) family cannot represent that curvature, so
  \(\hat\beta\to0\) and \(\hat s\) absorbs the rolloff (hence ceiling
  hits). M10/M10b failures are prior-family misspecification.
- **PROVEN** (scale invisibility): \(z_7\in\ker A_{s_0}\) approx., so
  any criterion depending only on \(A_{s_0}\hat x\) (data fit at the
  assumed operator, SURE/GCV on \(y\) at \(s_0\)) is invariant to the
  detail scale \(\alpha\). Scale can only come from a prior linking
  observed-band energy to null-space energy. This kills the
  SURE/GCV branch named in Report 8 before implementation.
- Novelty remains **UNVERIFIED**; no advantage claim is made.
  Whittle likelihood, Matérn spectra and GP marginal likelihood are
  established prior art; M11 below is a scale estimator built from
  them, and any advantage would still need the formula-level
  blind-estimation audit before novelty language.

## What survives

Report 6 stands: oracle-scaled M7 direction beats Wiener 20/24;
scale is the binding loss. M9, M10, M10b are rejected as
\(s\)-estimators. The target is redefined: we do not need
\(s_{\text{true}}\) itself, we need the detail-energy scale
\(\alpha\) for \(z_7\); \(s_{\text{eff}}\) plus a correctly-shaped
spectrum family may predict that energy even when \(s_{\text{true}}\)
is unidentifiable.

## Next (this push): M11 exact Whittle likelihood, Matérn spectrum

Pre-registered spec, fixed before seeing results. For each LR Fourier
bin (DC excluded), alias modes \(\omega_k\), \(k=1..4\):
\(\mathbb{E}|Y|^2 = C\sum_k e^{-s^2|\omega_k|^2}
(1+|\omega_k|^2)^{-\gamma} + d\), with known noise floor
\(d=32^2\cdot0.001^2\) (unnormalised FFT). Whittle negative
log-likelihood \(\sum \log V + |Y|^2/V\) over all bins; grid
\(s\in\{0.40,0.45,\dots,1.60\}\), \(\gamma\in\{0,0.1,\dots,3.0\}\),
\(C\) profiled by golden-section search on \(\log C\).
Predicted detail energy from the fitted spectrum over HR modes
\(|\omega|>\pi/2\) (Parseval, \(C_{\text{HR}}=16C\) from the
factor-2 decimation FFT relation), \(\hat\alpha =
E_{\text{pred}}/\|z_7\|\), output \(x_0+\hat\alpha z_7\) (no cap,
no oracle). Report \(\hat s,\hat\gamma,\hat\alpha\) vs
\(\alpha^*_{M7}\) and error vs M6/M7 per case.

Rejection criteria: M11 is rejected as a route to advantage if
M11 < M6 in \(\le12/24\) cases. Continuation bar: M11 < M6 in
\(\ge16/24\) **and** M11 < M7 in \(\ge16/24\), after which the
blind-estimation prior-art audit is mandatory. \(\hat s\) recovery
is secondary and expected to track \(s_{\text{eff}}\) on lineart;
it is not a success criterion.
