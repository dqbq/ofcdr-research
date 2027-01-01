# OFCDR Stage 4 — Report 15: M16 Uniform s-Ensemble — Direction Bar Passed, Guard Failed

**CI run:** 53186365831 (commit 498ae75, GREEN, 1m41s). Same 24 cases.
M16 was the pre-registered uniform \(s\)-ensemble GP of Report 14:
\(x_{16}=\frac1{11}\sum_{s\in\{0.5,\dots,1.5\}}\) posterior-mean
\((y;s,\gamma=2,C=\hat C_{13})\), no \(s\) fitting, no cap.

## Verdict (numbers from CI log)

| class | mean err M16 | fixed GP | M6 | M7 | mean \(\rho_{16}\) | \(\rho_7\) | M16<M6 |
|---|---|---|---|---|---|---|---|
| natural | 50.581 | 35.747 | 36.649 | 36.065 | 0.379 | 0.320 | 6/12 |
| lineart | 33.815 | 29.261 | 30.185 | 29.874 | 0.439 | 0.359 | 7/12 |

- **Direction bar (pre-registered): PASSED both classes.**
  \(\rho_{16}=0.379\ge0.370\) natural (\(+0.059\) over \(\rho_7\)),
  \(0.439\ge0.409\) lineart (\(+0.080\)). Uniform hedging recovers a
  material share of the oracle gap (0.238/0.239) as a *direction*,
  confirming Report 14's conjecture that much of the gap is
  \(s\)-mismatch, not iteration or seed choice.
- **Reconstruction guard (pre-registered): FAILED both parts.**
  Lineart mean error 33.815 \(>1.10\times\) M6 mean (33.204);
  natural wins vs M6 only 6/12 \(<9/12\). Per Report 14's branch,
  M16 is recorded, not adopted, and the certificate-cap follow-up
  gate does **not** open.
- **Failure is one-sided and localised.** All catastrophe sits at
  \(s_{\text{true}}=0.6\): natural err 98.1–104.5 (vs M6 37.2–40.1,
  \(\rho_{16}\approx-0.18\)), lineart err 53.1–59.8 (vs M6
  29.9–32.2, \(\rho_{16}<0\)). At \(s_{\text{true}}\in\{1.2,1.4\}\)
  M16 wins 12/12 vs both M6 and fixed GP with large margins
  (e.g. lineart \(s_{\text{true}}=1.4\): err 28.1–29.0 vs M6
  33.3–34.0, \(\rho_{16}\) 0.67–0.75); at \(s_{\text{true}}=1.0\)
  it is roughly break-even on error despite better \(\rho\).
  Mechanism: ensemble members with \(s\gg s_{\text{true}}\)
  deconvolve aggressively and their correction norm explodes;
  uniform weights give those members 1/11 each regardless of how
  badly \(s\) mismatches \(y\). The hedge's downside is unbounded,
  its upside bounded — uniform averaging is the wrong weighting,
  not evidence against hedging itself.

## Mechanism (labelled)

- **PROVEN** (24 cases, against pre-registered criteria): (i)
  \(s\)-hedging improves direction by \(\ge0.05\) mean \(\rho\) in
  both classes over \(\rho_7\); (ii) uniform weights fail the
  no-catastrophe guard, with failure concentrated exactly where
  ensemble members overshoot \(s_{\text{true}}\).
- **DISPROVEN**: uniform model averaging over \(s\) as a
  reconstruction. Any ensemble claim must now show its weighting
  suppresses overshoot members using \(y\) alone.
- **CONJECTURE**: evidence (marginal-likelihood) weighting —
  proper Bayesian model averaging over the same grid — keeps the
  \(s_{\text{true}}\ge1.2\) gains while down-weighting the
  overshoot members at \(s_{\text{true}}=0.6\), because those
  members predict LR spectra \(y\) does not have. Risk, stated
  before running: Whittle evidence over ~1024 bins may be so
  peaked that M17 collapses to \(s\)-MAP selection, re-entering
  the estimator-failure regime of M9–M13 (though with \(\gamma\)
  fixed at 2, which those did not test). M17 therefore also
  reports max weight and evidence-weighted mean \(s\) per case so
  collapse, if it happens, is visible rather than inferred.
- Novelty remains **UNVERIFIED**. M16/M17 are classical model
  averaging; no OFCDR-specific component has shown a measurable
  advantage, and the formula-level prior-art audit is still owed
  before any novelty language.

## Next (this push): M17 evidence-weighted s-ensemble GP

Pre-registered spec, fixed before seeing results. Same 24 cases,
same 11 members as M16 (\(s\in\{0.5,\dots,1.5\}\), \(\gamma=2\),
\(C=\hat C_{13}\)). Weights from the Whittle marginal likelihood of
\(y\) under each member's alias variance model (same variance model
as M11): \(\text{var}_s(\text{bin})=\hat C_{13}\sum_k
e^{-s^2|w_k|^2}(1+|w_k|^2)^{-2}+\text{noise}\),
\(\text{NLL}_s=\sum_{\text{bins}\ne DC}\log\text{var}_s+
|Y|^2/\text{var}_s\), \(w_s\propto e^{-\text{NLL}_s}\)
(so \(-\log p(y|s)\approx\text{NLL}_s+\text{const}\)).
\(x_{17}=\sum_s w_s\,x_s\). No \(s\) point estimate, no cap.
Report per case: err vs M6/fixed/M16, \(\rho_{17}\), max weight,
weighted mean \(s\); aggregate by class as M16.

Criteria, fixed now (same bars as M16, so the comparison is exact):

- **Direction:** mean \(\rho_{17}\ge0.370\) natural and
  \(\ge0.409\) lineart.
- **Reconstruction guard:** lineart mean error \(\le1.10\times\)
  M6 lineart mean (33.204 on these cases) **and** natural wins vs
  M6 \(\ge9/12\). Both bars plus direction must hold for M17 to
  become the new base.
- **Collapse diagnostic:** if max weight \(>0.9\) in \(\ge18/24\)
  cases, M17 is declared \(s\)-MAP selection in disguise whatever
  its error, and ensemble language is dropped from then on.
- **Certificate gate:** only if M17 passes all bars does the next
  step test the certificate cap on \(x_{17}\); otherwise direction
  construction is redesigned first (Report 14 branch, unchanged).
