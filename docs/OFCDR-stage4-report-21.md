# OFCDR Stage 4 — Report 21: M22 Sigma Overestimate PASSED; M23 High-Noise Underestimate Pre-Registered

**CI run:** 53193474476 (commit ab08d1a, GREEN). M22 judged only on
the 24 new cases (seeds 16–18, \(s_{\text{true}}\in\{0.65,0.95,1.20,1.45\}\),
\(\sigma_{\text{true}}=0.001\), \(\sigma_{\text{assumed}}=0.01\) — a 10×
overestimate), per Report 20.

## Verdict (numbers from CI log)

| M22 class | gate hits | M19b | M17 | M6 | fixed | M19b<M6 | \(\hat s\) bias |
|---|---|---|---|---|---|---|---|
| natural | 0/12 | 31.562 | 31.562 | 36.799 | 35.995 | 12/12 | −0.061 |
| lineart | 9/12 | 21.904 | 26.405 | 28.142 | 26.639 | 12/12 | +0.171 |

- **Both pre-registered clauses PASSED under 10× \(\sigma\)
  overestimate.** Lineart: M19b 21.904 \(\le1.10\times\) M6 mean
  (30.956) and below M17 (26.405), winning 12/12 vs M6 and 9/12 vs
  M17. Natural: gate never fired (0/12), M19b = M17 exactly
  (31.562 \(\le1.02\times\) M17), wins vs M6 12/12 \(\ge9/12\) — the
  clause Report 20 flagged as genuinely at risk held with full
  margin; over-damping did not erode the advantage over the
  fixed-regulariser Wiener baseline on this family.
- Gate hit rate on lineart returned to 9/12 (the fresh2 rate at
  correctly-told \(\sigma=0.001\)), vs 6/12 (M20) and 5/12 (M21) at
  \(\sigma_{\text{true}}=0.01\) — consistent with gate firing being
  driven by true noise level, not by assumed \(\sigma\).
- M19a sanity (not judged): lineart 23.903, natural 31.562 — M19b
  still the better variant, consistent with Reports 18–20.
- \(\hat s\) bias: lineart +0.171, natural −0.061. Direction
  unchanged. M22 used different seeds/\(s\) values from prior runs,
  so absolute errors are **not** directly comparable across runs.

## Mechanism (labelled)

- **PROVEN** (pre-registered criteria, untouched cases): the
  adopted M19b base survives a 10× \(\sigma\) error in **both**
  directions at the tested levels (\(\sigma_{\text{true}}\in
  \{0.001,0.01\}\)) on this synthetic 64×64 family. \(\sigma\)
  estimation from \(y\) is not forced as the immediate redesign
  target by either direction.
- **CONJECTURE** (unchanged from Report 20, now the open edge):
  robustness may be a low-noise artefact — data term dominated by
  signal power in kept bands, so a 100× assumed-variance error
  moves the gain little. At \(\sigma_{\text{true}}=0.03\)–\(0.1\)
  the same 10× underestimate could bite. M23 tests exactly this.
- **UNVERIFIED / novelty**: unchanged. Ingredients classical,
  combination unaudited at formula level, advantage shown only vs
  M6/fixed-GP on synthetic truth, now including \(\sigma\)
  mis-estimation both directions. No novelty claimed.

## Next (this push): M23 high-noise \(\sigma\) underestimate

Pre-registered spec, fixed before seeing results:
\(\sigma_{\text{true}}=0.05\) (50× the original regime, 5×
M20/M21), \(\sigma_{\text{assumed}}=0.005\) (10× underestimate at
high noise — evidence, gate fit and posterior all told noise is
10× smaller than it is, where noise power is now comparable to
signal in the kept bands). 24 new cases: seeds \(\{19,20,21\}\),
\(s_{\text{true}}\in\{0.7,1.0,1.3,1.5\}\), both classes.
Pass criteria (same shape as M20–M22): lineart M19b mean
\(\le1.10\times\) M6 mean **and** below M17 mean; natural M19b
mean \(\le1.02\times\) M17 mean **and** wins vs M6 \(\ge9/12\).
Fail on either class ⇒ Report 20's conjecture is confirmed in
effect: \(\sigma\)-robustness was low-noise-only, and \(\sigma\)
estimation/upper-bounding from \(y\) becomes the redesign target,
recorded as such — no threshold retuning on these cases.
