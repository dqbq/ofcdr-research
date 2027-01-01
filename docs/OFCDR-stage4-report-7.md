# OFCDR Stage 4 — Report 7: M9 Rejected; Identifiability Failure

**CI run:** 53176615899 (commit ee1fae3, GREEN). Same 24 cases.
M9 was the pre-registered joint \((s,\alpha)\) family-consistency
estimator of Report 6 (no oracle, no cap).

## Verdict (numbers from CI log)

- **M9 < M6 in 7/24, M9 < M7 in 4/24, M9 < M0 in 4/24.**
  Pre-registered rejection triggered on both bars (success needed
  \(\ge16/24\) on each; rejection at \(\le12/24\) vs M6).
- **\(\hat s = 0.80\) in 24/24 cases**, for every
  \(s_{\text{true}}\in\{0.6,1.0,1.2,1.4\}\). \(0.80=s_0\), the
  assumed blur used to build \(x_0\).
- \(\hat\alpha\) is noise-driven at that point: exactly \(0\) in
  15/24 cases (M9 collapses to M0) and wildly overshooting in
  others (1.25 vs \(\alpha^*=0.37\); 5.57 vs \(1.25\); 10.26 vs
  \(2.60\); 18.12 vs \(5.91\)), with errors up to 98.25
  (natural seed 3, \(s_{\text{true}}=0.6\)) vs M0's 36.98.

## Mechanism (why this had to fail)

- **PROVEN** (by construction, confirmed 24/24): the M9 objective
  \(\|A_s(x_0+\alpha z_7)-y\|\) is minimised near \(s=s_0\)
  regardless of \(s_{\text{true}}\), because \(x_0\) is built as
  the min-norm reconstruction consistent with \(A_{s_0}\):
  \(A_{s_0}x_0\approx y\) by construction. The residual therefore
  measures distance from the *assumption*, not from the truth.
- **PROVEN**: at \(s=s_0\), \(z_7\in\ker A_{s_0}\) approximately
  (projected so in `family_agreement_predicted`), so
  \(\|A_{s_0}z_7\|\approx0\) and \(\alpha(s_0)\) is a ratio of two
  noise-scale quantities — hence the observed \(0\) / explosion
  bimodality. Report 6 flagged this ill-conditioning as the test;
  the test failed.
- **DISPROVEN**: " \((s,\alpha)\) are jointly identifiable from
  \(y\) via family consistency of a fixed \(x_0,z_7\) pair."
  Any estimator whose objective is anchored at an
  \(s_0\)-consistent \(x_0\) inherits \(s_0\) as its answer.
- Novelty remains **UNVERIFIED**. M9's failure also removes, for
  now, the blind-deconvolution audit obligation of Report 6: no
  advantage was shown, so no novelty language is at stake.

## What survives

Report 6's core finding is untouched: at oracle scale the M7
direction beats Wiener 20/24 (18/18 for \(s_{\text{true}}\ge1.0\));
scale is the binding loss. The open problem is estimating scale
(or \(s_{\text{true}}\)) from \(y\) *without* an \(s_0\)-anchored
residual. The only \(s_{\text{true}}\)-bearing signal not yet used
is the spectrum of \(y\) itself:
\(|Y|^2 \approx e^{-s_{\text{true}}^2 r^2}\,|X|^2\) (plus aliasing
from factor-2 decimation and noise), with \(|X|^2\) modelled as a
power law \(C r^{-2\beta}\).

## Next (this push): M10 spectral \(\hat s\) diagnostic, no oracle

Diagnostic only — no reconstruction, no advantage claim. Radial
power spectrum of \(y\) (LR grid), bins over
\(r\in[0.3,2.5]\) rad/px excluding DC; per grid
\(s\in\{0.40,0.45,\dots,1.60\}\) fit
\(\log P(r)=a-2\beta\log r-s^2r^2\) by least squares over
\((a,\beta)\); \(\hat s\) minimises SSE. Report \(\hat s\),
\(\hat\beta\) vs \(s_{\text{true}}\) per case.

Pre-registered criteria: M10 is rejected as an \(s\)-estimator if
\(|\hat s-s_{\text{true}}|\le0.2\) in \(\le12/24\) cases.
Continuation bar: \(\ge18/24\) within \(0.2\) **and** monotone
regime separation (mean \(\hat s\) strictly increasing across
\(s_{\text{true}}=0.6,1.0,1.2,1.4\)). If it passes, M11 may use
\(\hat s\) to rescale \(z_7\) (still no cap violation claim without
the blind-estimation prior-art audit). If it fails, scale must come
from elsewhere (e.g. cross-validated held-out frequencies), and
that failure is reported, not routed around.
