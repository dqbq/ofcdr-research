# OFCDR Stage 4 — Report 10: M11 Rejected (Energy Matching Overshoots); M12 Posterior Mean

**CI run:** 53180496385 (commit 5e031a0, GREEN). Same 24 cases.
M11 was the pre-registered Whittle/Matérn detail-energy scale of
Report 9 (no oracle, no cap, output \(x_0+\hat\alpha z_7\)).

## Verdict (numbers from CI log)

- **M11 < M6 in 3/24 cases, M11 < M7 in 1/24, M11 < M0 in 6/24.**
  Pre-registered rejection triggered (\(\le12/24\) vs M6);
  continuation bar (\(\ge16/24\) vs both) not met. M11 is
  **rejected** as a route to advantage.
- \(\hat\alpha>\alpha^*_{M7}\) in **24/24** cases. Mean ratio
  \(\hat\alpha/\alpha^*\approx2.5\) on natural, \(\approx17.5\) on
  lineart. The scale error is one-sided, not noise.
- \(\hat s\) recovery split by class: natural 12/12 within 0.2 of
  \(s_{\text{true}}\) (the Whittle fit works when the Matérn family
  is correct — natural truth power is \((1+|\omega|^2)^{-1.8}\),
  fitted \(\hat\gamma=1.4\)–\(2.6\)); lineart 3/12, with
  \(\hat\gamma\approx0\) at low \(s_{\text{true}}\) and \(\hat s\)
  pinned at the 1.60 grid ceiling in 7/12 cases. A flat fitted
  spectrum makes predicted detail energy explode
  (\(E_{\text{pred}}=112\)–\(254\) on lineart vs \(19\)–\(46\) on
  natural).

## Mechanism (labelled)

- **PROVEN** (algebra): the oracle scale is
  \(\alpha^*=\langle x-x_0,z_7\rangle/\|z_7\|^2
  =\rho\,\|x-x_0\|/\|z_7\|\), where
  \(\rho=\cos\angle(x-x_0,z_7)\le1\). Energy matching sets
  \(\hat\alpha=E_{\text{pred}}/\|z_7\|\), i.e. it assumes
  \(\rho=1\) and \(E_{\text{pred}}=\|x-x_0\|\). Whenever the detail
  direction is imperfectly aligned, energy matching overshoots by
  the factor \(1/\rho\) even with a perfect energy estimate. This
  is a structural defect of scalar energy matching, not a tuning
  failure; no better \(E_{\text{pred}}\) fixes it.
- **PROVEN** (model mismatch, lineart): sparse-stroke truth is not
  a stationary Matérn field; the Whittle fit trades
  \(\hat\gamma\to0\) against \(\hat s\to\) ceiling, and the
  extrapolated detail band then carries far more energy than the
  truth. Same prior-family misspecification as Report 9, now with
  larger consequences because energy (not just \(\hat s\)) is read
  off the fitted tail.
- Novelty remains **UNVERIFIED**. Whittle likelihood, Matérn
  spectra, GP marginal likelihood and Wiener/posterior-mean
  reconstruction are established prior art. Nothing in M11/M12 is
  claimed as new; they are scale/reconstruction baselines that any
  OFCDR-specific rule must beat, and the formula-level
  blind-estimation audit is still owed before novelty language.

## What survives

Report 6 stands: oracle-scaled \(z_7\) direction beats Wiener
20/24; scale is the binding loss. M9, M10, M10b, M11 are rejected.
The Whittle fit itself is not useless: on the class matching its
family it recovers \(s\) 12/12 within 0.2. The failure is in
converting a fitted spectrum into a scalar multiple of \(z_7\).

## Next (this push): M12 exact alias-aware posterior mean

Pre-registered spec, fixed before seeing results. Use the M11
Whittle fit \((\hat s,\hat\gamma,\hat C)\) unchanged, but replace
energy matching with the exact Gaussian posterior mean under that
prior. For each LR bin, the 4 HR alias modes \(k\) satisfy
\(Y=\tfrac14\sum_k g_k X_k+\text{noise}\) with
\(g_k=e^{-\hat s^2|\omega_k|^2/2}\),
\(\mathbb{E}|X_k|^2=P_k=16\hat C(1+|\omega_k|^2)^{-\hat\gamma}\),
noise variance \(d=32^2\cdot0.001^2\). Then

\[
\hat X_k=\frac{P_k\,(g_k/4)}{\tfrac1{16}\sum_j g_j^2P_j+d}\;Y,
\]

assembled over all bins and inverse-FFT'd. Per-mode shrinkage
replaces the \(\rho=1\) assumption: modes the observation cannot
see are shrunk toward zero instead of being filled to full
predicted energy. No oracle, no cap, no \(z_7\).

Rejection criteria: M12 is rejected as a route to advantage if
M12 < M6 in \(\le12/24\) cases. Continuation bar: M12 < M6 in
\(\ge16/24\) **and** M12 < M7 in \(\ge16/24\). Even if the bar is
met, M12 is classical empirical Bayes; the OFCDR question then
becomes whether a certificate/family-agreement rule adds anything
**on top of** M12 (e.g. capped detail beyond the posterior mean),
which would need its own pre-registered test and the prior-art
audit. If M12 is rejected, the fitted-spectrum route closes and
the next step is a direction-quality audit of \(z_7\) itself
(\(\rho\) distribution per class) before any new scale rule.
