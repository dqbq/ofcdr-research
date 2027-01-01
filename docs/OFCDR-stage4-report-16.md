# OFCDR Stage 4 — Report 16: M17 Evidence Weighting — Bars Passed, Ensemble Collapsed to s-MAP

**CI run:** 53187570452 (commit 6a9fef3, GREEN). Same 24 cases.
M17 was the pre-registered evidence-weighted \(s\)-ensemble of
Report 15: 11 GP members (\(s\in\{0.5,\dots,1.5\}\), \(\gamma=2\),
\(C=\hat C_{13}\)), weights \(w_s\propto e^{-\text{NLL}_s}\) from
the Whittle marginal likelihood, no cap.

## Verdict (numbers from CI log)

| class | mean err M17 | M16 | fixed GP | M6 | mean \(\rho_{17}\) | \(\rho_{16}\) | M17<M6 | max \(w>0.9\) |
|---|---|---|---|---|---|---|---|---|
| natural | 30.775 | 50.581 | 35.747 | 36.649 | 0.554 | 0.379 | 12/12 | 12/12 |
| lineart | 29.832 | 33.815 | 29.261 | 30.185 | 0.511 | 0.439 | 5/12 | 12/12 |

- **Direction bar: PASSED both classes, by a wide margin.**
  \(\rho_{17}=0.554\ge0.370\) natural, \(0.511\ge0.409\) lineart.
  Natural \(\rho_{17}\) sits essentially at the oracle-GP ceiling
  measured in Report 14 (0.558, \(s=s_{\text{true}},\gamma=1.8\)):
  on the natural class the evidence-selected member's direction is
  indistinguishable from the oracle's.
- **Reconstruction guard: PASSED as pre-registered.** Lineart mean
  error 29.832 \(\le1.10\times\) M6 mean (33.204); natural wins vs
  M6 12/12 \(\ge9/12\). Natural mean error is 16.0% below M6 and
  13.9% below fixed GP. Honest caveat the guard does not capture:
  lineart wins vs M6 are only 5/12 and lineart mean error is 2.0%
  *above* fixed GP — the lineart mean passes on the strength of
  \(s_{\text{true}}=1.4\) (err 25.0–26.6 vs M6 33.3–34.0), while
  \(s_{\text{true}}\in\{0.6,1.0,1.2\}\) mostly loses.
- **Collapse diagnostic: TRIGGERED, 24/24.** Max weight \(>0.9\) in
  every case (printed 0.998–1.000). Per Report 15's own clause M17
  is declared **\(s\)-MAP selection in disguise** and ensemble
  language is dropped from here on. What actually ran is: pick
  \(\hat s=\arg\min_s \text{NLL}_s\) at fixed \(\gamma=2\),
  \(C=\hat C_{13}\), output that member's posterior mean. The
  Whittle evidence over ~1024 bins is far too peaked for averaging
  to occur; Report 15 named this risk before running and it is
  exactly what happened.
- **Why it works on natural and biases on lineart.** Weighted-mean
  \(s\) (the MAP grid point, given collapse) vs \(s_{\text{true}}\):
  natural bias \(-0.04\) mean (selected \(s\) is \(s_{\text{true}}\)
  or one grid step below, 12/12); lineart bias \(+0.20\) mean
  (overshoot in 12/12, up to \(+0.4\) at \(s_{\text{true}}=0.6\),
  saturating at grid edge 1.5 for \(s_{\text{true}}=1.4\)). The
  \(\gamma=2\) Matérn spectrum matches the natural class, so
  evidence identifies \(s\); lineart spectra are not Matérn
  \(\gamma=2\), so evidence trades spectral-shape mismatch against
  \(s\) and lands high — the same confound family as M10b/M13,
  now measured cleanly because \(\gamma\) is fixed. Overshoot
  \(\hat s\) deconvolves too aggressively: lineart direction stays
  good (\(\rho_{17}\) 0.43–0.67 in losing cases) but error loses
  on scale. Direction is no longer the binding problem on either
  class; \(\hat s\) bias on non-Matérn spectra is.
- **A design flaw in the evidence so far, stated plainly:** every
  \(s_{\text{true}}\in\{0.6,1.0,1.2,1.4\}\) is a grid point of the
  \(s\)-MAP, and only seeds 1–3 have ever run. Natural 12/12 may
  partly be grid alignment. No adoption claim is honest until
  off-grid \(s_{\text{true}}\) and fresh seeds are tested.

## Mechanism (labelled)

- **PROVEN** (24 cases, against pre-registered criteria): (i)
  evidence weighting at fixed \(\gamma=2\) passes the direction
  bar and reconstruction guard that uniform averaging (M16)
  failed, removing the \(s_{\text{true}}=0.6\) catastrophe
  (natural err 98–105 \(\to\) 31–33); (ii) the weighting collapses
  to \(s\)-MAP in 24/24 — there is no ensemble effect to claim;
  (iii) \(\hat s\) bias is class-dependent: \(-0.04\) natural,
  \(+0.20\) lineart.
- **DISPROVEN**: Bayesian model averaging over \(s\) as the
  mechanism here (weights degenerate); also any claim that M17's
  gain comes from hedging — it comes from \(s\) identification at
  fixed \(\gamma\), the one estimator configuration M9–M13 did not
  test (they fitted \(\gamma\) or used family consistency).
- **CONJECTURE**: the natural-class gain survives off-grid
  \(s_{\text{true}}\) and fresh seeds, because \(\hat s\) tracks
  within one grid step and the GP posterior mean is smooth in
  \(s\). Lineart will keep losing at low \(s_{\text{true}}\) until
  the evidence model stops confounding spectral shape with \(s\).
- Novelty remains **UNVERIFIED**. \(s\)-MAP empirical-Bayes GP is
  classical; no OFCDR-specific component (certificate cap,
  family agreement) has shown a measurable advantage, and the
  formula-level prior-art audit is still owed before any novelty
  language. The certificate gate from Report 15 opens by the
  letter (all bars passed) and is tested below — as a diagnostic
  against a strong base, where M6c precedent (cap beats M6 only
  8/24) says it will probably fail.

## Next (this push): M18 fresh-case validation + M17c certificate diagnostic

Pre-registered spec, fixed before seeing results.

**M18** reruns the identical pipeline (M17 unchanged) on 24 fresh
cases never used in any design decision: seeds \(\{4,5,6\}\),
\(s_{\text{true}}\in\{0.7,0.9,1.1,1.3\}\) (all off-grid), both
classes. Report per class: mean err M17 vs M6/fixed, wins,
mean \(\rho_{17}\), max-weight collapse count, mean \(\hat s\)
bias. Criteria, fixed now:

- **Natural adoption bar:** M17<M6 in \(\ge9/12\) fresh cases
  **and** mean err below M6 mean **and** mean
  \(\rho_{17}\ge0.370\). All three \(\Rightarrow\) \(s\)-MAP GP
  (fixed \(\gamma=2\)) is adopted as the Stage 4 base for the
  natural class; any failure \(\Rightarrow\) Report 16's natural
  result is recorded as grid/seed overfit and \(s\) identification
  is redesigned.
- **Lineart guard:** mean err \(\le1.10\times\) M6 mean on fresh
  cases; wins and \(\hat s\) bias reported whatever happens.
  Lineart adoption is *not* on the table this round (5/12 wins
  on the design cases); the fresh \(\hat s\) bias sizes the
  spectral-shape confound for the redesign that follows.

**M17c** (certificate diagnostic, Report 15 gate): on both the
original 24 and the fresh 24, \(x_{17c}=\) certificate-capped
\(x_{17}\) exactly as M6c capped M6
(\(x_0+(x_{17}-x_0)\min(1,\tau/\rho_{\text{fam}})\),
\(\tau=0.05\|y\|\)). Report cap scale, mean err, M17c<M17 wins
per class. The cap is adopted only if mean error improves on
**both** classes on the fresh cases; otherwise the certificate
cap on a strong direction is recorded DISPROVEN at this \(\tau\)
and OFCDR's remaining novelty candidates narrow to the
certificate's *form*, not this scaling rule.
