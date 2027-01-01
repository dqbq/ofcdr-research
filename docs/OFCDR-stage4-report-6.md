# OFCDR Stage 4 — Report 6: M8o Oracle-Alpha Diagnostic

**CI run:** 53175339860 (commit 21607aa, GREEN). Same 24 cases.
M8o is a diagnostic only (oracle scale
\(\alpha^*=\langle x-x_0,z\rangle/\|z\|^2\)), not a method.

## Verdict (numbers from CI log)

- **M8o7 < M8o6 in 20/24**: at oracle scale, the M7 family-agreement
  direction beats the Wiener direction in every \(s_{\text{true}}\ge1.0\)
  case (18/18) and loses in 4/6 of the \(s_{\text{true}}=0.6\) cases.
- **M8o6 < M6 and M8o7 < M6 in 24/24** (expected: \(\alpha=1\) for
  Wiener is in the oracle family, so this alone proves little).
- \(\alpha^*_{\text{Wiener}}\) separates by regime:
  \(s_{\text{true}}=0.6\): 0.276–0.491; \(1.0\): 0.603–1.083;
  \(1.2\): 0.865–1.569; \(1.4\): 1.138–2.079. The applied cap scale
  (0.31–0.89) is near \(\alpha^*\) only at \(s_{\text{true}}=0.6\)
  (natural) and far below it for \(s_{\text{true}}\ge1.0\).
- \(\alpha^*_{M7}\) explodes where the predicted detail energy
  collapses: up to 6.15 (natural, \(s_{\text{true}}=1.4\)) and 13.97
  (line-art, \(s_{\text{true}}=1.4\)), with cap scale already 1.000 —
  i.e. the cap is not even binding there; the *energy prediction*
  itself is far too small, so M7 barely moves from M0.

## Interpretation (labelled)

- **PROVEN** (this scale/protocol): for \(s_{\text{true}}\ge1.0\) the
  M7 direction is better than Wiener's; scale, not direction, is the
  binding loss. Two distinct scale failures: (i) certificate cap
  \(\tau\) binds below \(\alpha^*\) at \(s_{\text{true}}\ge1.0\);
  (ii) spectral-continuation energy under-predicts by up to ~14× at
  \(s_{\text{true}}=1.4\) line-art.
- **DISPROVEN**: "cap/energy scale is roughly right and direction is
  the problem" — the reverse holds for \(s_{\text{true}}\ge1.0\).
- **CONJECTURE**: \(\alpha\) and \(s_{\text{true}}\) are jointly
  identifiable from \(y\) alone via family consistency:
  \(\min_{s,\alpha}\|A_s(x_0+\alpha z_7)-y\|^2\), closed-form
  \(\alpha(s)\) per grid \(s\). Note \(z_7\in\ker A_{s_0}\) approx., so
  \(A_s z_7\approx0\) near \(s=s_0\) and \(\alpha(s)\) is
  ill-conditioned there; whether the residual minimum still lands
  near \((s_{\text{true}},\alpha^*)\) is exactly the test.
- **Tension named**: oracle-scale gains violate the certificate cap
  \(\tau\) by a large factor. A scaled-up M9 is no longer
  certificate-bounded; it becomes a blind kernel/scale estimation
  method, where prior art is dense. Novelty remains **UNVERIFIED**
  and now additionally requires a formula-level audit against blind
  deconvolution / kernel estimation if M9 shows advantage.

## Next (this push): M9 joint \((s,\alpha)\) estimator, no oracle

Pre-registered spec, fixed before seeing results: grid
\(s\in\{0.40,0.45,\dots,1.60\}\); per \(s\),
\(\alpha(s)=\mathrm{clip}(\langle y-A_sx_0,A_sz_7\rangle/
\|A_sz_7\|^2,\,0,\,20)\); pick \(s\) minimising
\(\|A_s(x_0+\alpha(s)z_7)-y\|^2\); output \(x_0+\hat\alpha z_7\)
(no cap). Report \(\hat s,\hat\alpha\) vs \(\alpha^*_{M7}\) per case.

Rejection criteria: M9 is rejected as a route to advantage if
M9 < M6 in \(\le12/24\) cases, or if \(\hat\alpha\) shows no
regime separation (e.g. saturates the clip or collapses to ~0 in
most \(s_{\text{true}}\ge1.0\) cases). Success bar to continue:
M9 < M6 in \(\ge16/24\) **and** M9 < M7 in \(\ge16/24\), after which
the blind-deconvolution prior-art audit is mandatory before any
novelty language.
