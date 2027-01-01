# OFCDR Stage 4 — Report 22: M23 High-Noise Sigma Underestimate PASSED; M24 High-Noise Overestimate Pre-Registered

**CI run:** 53194947116 (commit 653b16d, GREEN). M23 judged only on
the 24 new cases (seeds 19–21, \(s_{\text{true}}\in\{0.7,1.0,1.3,1.5\}\),
\(\sigma_{\text{true}}=0.05\), \(\sigma_{\text{assumed}}=0.005\) — a 10×
underestimate at 50× the original noise regime), per Report 21.

## Verdict (numbers from CI log)

| M23 class | gate hits | M19b | M17 | M6 | fixed | M19b<M6 | \(\hat s\) bias |
|---|---|---|---|---|---|---|---|
| natural | 0/12 | 34.104 | 34.104 | 36.895 | 36.255 | 12/12 | −0.142 |
| lineart | 3/12 | 28.424 | 29.887 | 30.542 | 29.687 | 8/12 | −0.000 |

- **Both pre-registered clauses PASSED at high noise.** Lineart:
  M19b 28.424 \(\le1.10\times\) M6 mean (33.596) and below M17
  (29.887). Natural: gate never fired (0/12), M19b = M17 exactly
  (34.104 \(\le1.02\times\) M17), wins vs M6 12/12 \(\ge9/12\).
- Report 20's conjecture — that \(\sigma\)-robustness was a
  low-noise artefact — is **DISPROVEN in its strong form** on this
  family: at \(\sigma_{\text{true}}=0.05\) with noise told 10× too
  small, the adopted base still beats both baselines on mean in
  both classes. Note the lineart margin narrowed (8/12 vs M6,
  vs 11–12/12 in M20–M22) and gate hits fell to 3/12, so the
  protection is thinner here; the pass is on the pre-registered
  mean clauses, not on per-case dominance.
- \(\hat s\) bias: lineart −0.000 (the +0.17…+0.24 positive bias
  seen at low noise vanished at \(\sigma=0.05\)), natural −0.142.
  CONJECTURE: at high noise the evidence is noise-dominated in
  the aliased bands, washing out the lineart spectrum's pull
  toward larger \(\hat s\). Not yet isolated; no redesign based
  on it.
- M19a sanity (not judged): lineart 28.886, natural 34.104 —
  M19b still the better variant, consistent with Reports 18–21.

## Mechanism (labelled)

- **PROVEN** (pre-registered criteria, untouched cases): M19b
  survives 10× \(\sigma\) error in both directions at
  \(\sigma_{\text{true}}\in\{0.001,0.01\}\) and 10× underestimate
  at \(\sigma_{\text{true}}=0.05\), on this synthetic 64×64
  family. The one untested corner of the 2×2 is overestimate at
  high noise, where over-damping is strongest in absolute terms
  (\(\sigma_{\text{assumed}}=0.5\)).
- **CONJECTURE**: the remaining risk is natural-class advantage
  erosion under heavy over-damping (the M22 clause that held at
  low noise), now with assumed variance 100× the true at a noise
  level already comparable to signal. M24 tests exactly this.
- **UNVERIFIED / novelty**: unchanged. Ingredients classical,
  combination unaudited at formula level, advantage shown only vs
  M6/fixed-GP on synthetic truth. No novelty claimed. After the
  \(\sigma\) 2×2 closes, the next gate is the formula-level
  prior-art equivalence audit of the s-MAP + misfit-gate
  combination, not more \(\sigma\) corners.

## Next (this push): M24 high-noise \(\sigma\) overestimate

Pre-registered spec, fixed before seeing results:
\(\sigma_{\text{true}}=0.05\), \(\sigma_{\text{assumed}}=0.5\)
(10× overestimate at high noise — evidence, gate fit and
posterior all told noise is 10× larger than it is). 24 new
cases: seeds \(\{22,23,24\}\),
\(s_{\text{true}}\in\{0.75,1.05,1.25,1.45\}\), both classes.
Pass criteria (same shape as M20–M23): lineart M19b mean
\(\le1.10\times\) M6 mean **and** below M17 mean; natural M19b
mean \(\le1.02\times\) M17 mean **and** wins vs M6 \(\ge9/12\).
Fail on either class ⇒ over-damping at high noise is the
\(\sigma\) failure mode, and a \(\sigma\) upper-bound/estimation
step from \(y\) becomes the redesign target, recorded as such —
no threshold retuning on these cases.
