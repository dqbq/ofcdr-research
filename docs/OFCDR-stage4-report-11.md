# OFCDR Stage 4 — Report 11: M12 Split Verdict (Natural 12/12, Lineart 1/12); M13 Gamma Floor

**CI run:** 53181745166 (commit 4bca166, GREEN). Same 24 cases.
M12 was the pre-registered exact alias-aware posterior mean of
Report 10 (M11 Whittle fit, per-mode shrinkage, no oracle, no cap).

## Verdict (numbers from CI log)

- **M12 < M6 in 13/24, M12 < M7 in 15/24, M12 < M0 in 15/24.**
  Neither pre-registered bar is met: rejection needed \(\le12/24\)
  vs M6, continuation needed \(\ge16/24\) vs both. By the letter of
  Report 10 the result is inconclusive; by class it is not.
- **Natural: 12/12 vs M6 and 12/12 vs M7.** Mean error M12 31.10
  vs M6 36.65 vs M7 36.06; mean per-case ratio M12/M6 = 0.854.
  Where the Matérn family matches the truth, fitted-spectrum
  posterior mean is the best method so far in this sweep.
- **Lineart: 1/12 vs M6, 3/12 vs M7.** Mean error M12 71.22 vs
  M6 30.18; mean ratio 2.43. At \(s_{\text{true}}\le1.2\) errors
  are 59–104 (catastrophic, worse than doing nothing); only at
  \(s_{\text{true}}=1.4\) does M12 approach parity (33.1–34.0).
- Fitted \(\hat\gamma\) explains the split exactly: natural
  1.4–2.6 in 12/12; lineart \(\hat\gamma\le0.8\) in 9/12 (all
  \(s_{\text{true}}\le1.2\) cases), with \(\hat s\) pinned at the
  1.60 grid ceiling in 7/12. The three lineart cases with
  \(\hat\gamma\ge1.5\) are the three \(s_{\text{true}}=1.4\)
  cases — the only ones near parity.

## Mechanism (labelled)

- **PROVEN** (algebra): posterior gain for alias mode \(k\) is
  \(\hat X_k/Y = 4P_k g_k/\sum_j g_j^2P_j\) (noise neglected).
  With a flat fitted spectrum (\(\hat\gamma\to0\), all \(P_k\)
  equal) and overestimated \(\hat s\), every \(g_j\) in a high-LR-
  frequency bin is small, so the gain is bounded only by
  \(\approx 4/g_{\max}\), which grows without limit as
  \(\hat s\) grows. Per-mode shrinkage does **not** protect
  against a flat prior: shrinkage is relative across alias modes,
  while the explosion is in the bin's total gain. This is the
  same misspecification as Reports 9–10, now proven to survive
  the move from energy matching (M11) to exact posterior mean
  (M12). The defect is in the fitted prior family, not the
  reconstruction rule.
- **CONJECTURE**: the binding constraint is spectral regularity.
  Natural-image power spectra decay roughly as \(|\omega|^{-2}\)
  (i.e. \(\gamma\approx1\) in the \((1+|\omega|^2)^{-\gamma}\)
  parametrisation); an unconstrained Whittle fit on sparse-stroke
  content trades \(\hat\gamma\to0\) against \(\hat s\to\) ceiling
  because the stroke spectrum is not stationary-Matérn. A floor
  \(\gamma\ge1\) should remove the gain explosion while leaving
  the natural-class fit untouched (its \(\hat\gamma\) was already
  1.4–2.6, above the floor).
- Novelty remains **UNVERIFIED**. M12 is classical empirical
  Bayes; a gamma floor is a regularity prior, also classical.
  No OFCDR-specific claim is made. The open OFCDR question is
  unchanged: whether a certificate/family-agreement rule adds
  measurable advantage **on top of** the best classical baseline,
  which first requires that baseline to not explode on either
  class. The formula-level blind-estimation prior-art audit is
  still owed before any novelty language.

## What survives

Report 6 stands (oracle-scaled \(z_7\) direction 20/24; scale is
binding). M9, M10, M10b, M11 rejected. M12 is the strongest
natural-class method yet (12/12, ratio 0.854) and unusable on
lineart as fitted. The fitted-spectrum route is therefore not
closed, but it is conditional on prior regularity — exactly the
kind of condition a certificate rule would need to enforce or
detect.

## Next (this push): M13 gamma-floored posterior mean

Pre-registered spec, fixed before seeing results. Identical to
M12 except the Whittle refit is constrained to
\(\gamma\in[1.0,\,3.0]\) (same \(s\) grid, same profiled \(C\),
same posterior-mean formula). No oracle, no cap, no \(z_7\).

Criteria, fixed now:

- **Rejection:** M13 < M6 in \(\le12/24\) cases.
- **Continuation:** M13 < M6 in \(\ge16/24\) **and** M13 < M7 in
  \(\ge16/24\).
- **No-catastrophe guard (new, from the M12 lesson):** lineart
  mean error must be \(<1.2\times\) lineart mean M6 error;
  a method that wins on one class by exploding on the other
  does not count as advantage regardless of win count.

If M13 meets continuation + guard, the classical baseline is
settled and the next step is the OFCDR-specific test on top of
it (certificate-capped detail beyond the posterior mean, its own
pre-registered spec) plus the owed prior-art audit. If M13 is
rejected or fails the guard, the fitted-spectrum route closes
and the next step is the \(z_7\) direction-quality audit
(\(\rho\) distribution per class) deferred in Report 10.
