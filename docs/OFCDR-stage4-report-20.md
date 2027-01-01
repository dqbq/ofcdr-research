# OFCDR Stage 4 — Report 20: M21 Sigma Underestimate PASSED; M22 Sigma Overestimate Pre-Registered

**CI run:** 53192235644 (commit 593f61c, GREEN). M21 judged only on
the 24 new cases (seeds 13–15, \(s_{\text{true}}\in\{0.85,1.05,1.25,1.45\}\),
\(\sigma_{\text{true}}=0.01\), \(\sigma_{\text{assumed}}=0.001\) — a 10×
underestimate), per Report 19.

## Verdict (numbers from CI log)

| M21 class | gate hits | M19b | M17 | M6 | fixed | M19b<M6 | \(\hat s\) bias |
|---|---|---|---|---|---|---|---|
| natural | 0/12 | 31.340 | 31.340 | 36.234 | 35.912 | 12/12 | −0.050 |
| lineart | 5/12 | 25.779 | 28.875 | 28.097 | 28.012 | 11/12 | +0.175 |

- **Both pre-registered clauses PASSED under 10× \(\sigma\)
  underestimate.** Lineart: M19b 25.779 \(\le1.10\times\) M6 mean
  (30.907) and below M17 (28.875) — also below M6 (28.097) and
  fixed GP (28.012) in mean, winning 11/12 vs M6. Natural: gate
  never fired (0/12), M19b = M17 exactly (31.340
  \(\le1.02\times\) M17), wins vs M6 12/12 \(\ge9/12\).
- The dangerous direction did not bite on this family: believing
  noise is 10× smaller than it is did not make the evidence,
  gate fit, or posterior over-trust \(y\) enough to break either
  clause. Gate hit rate on lineart fell again (5/12, vs 6/12 at
  correctly-told \(\sigma=0.01\) in M20 and 9/12 at
  \(\sigma=0.001\) on fresh2), yet the guard margin stayed wide
  (25.779 vs the 30.907 bound).
- M19a sanity (not judged): lineart 26.683, natural 31.340 —
  M19b still the better variant, consistent with Reports 18–19.
- \(\hat s\) bias: lineart +0.175, natural −0.050. Direction
  unchanged. Note M20 and M21 used different seeds/\(s\) values,
  so their absolute errors are **not** directly comparable; no
  claim that underestimating \(\sigma\) helps or hurts in
  absolute terms is made from these two runs.

## Mechanism (labelled)

- **PROVEN** (pre-registered criteria, untouched cases): the
  adopted M19b base survives a 10× \(\sigma\) underestimate at
  \(\sigma_{\text{true}}=0.01\) on this synthetic 64×64 family —
  \(\sigma\) estimation from \(y\) is therefore **not** forced as
  the immediate redesign target by this test.
- **CONJECTURE**: robustness here may be because the posterior's
  data term is already dominated by signal power in the kept
  bands at these noise levels, so a 100× error in assumed noise
  *variance* moves the gain little. This is untested at higher
  \(\sigma_{\text{true}}\) (e.g. 0.03–0.1), where the same 10×
  underestimate could matter.
- **UNVERIFIED / novelty**: unchanged from Report 19. Ingredients
  classical, combination unaudited at formula level, advantage
  shown only vs M6/fixed-GP on synthetic truth, now including
  \(\sigma\) mis-estimation in the underestimate direction. No
  novelty claimed.

## Next (this push): M22 \(\sigma\) overestimate

Report 19 deferred the reverse direction. Pre-registered spec,
fixed before seeing results: \(\sigma_{\text{true}}=0.001\) (the
original low-noise regime), \(\sigma_{\text{assumed}}=0.01\) (10×
overestimate — the algorithm over-damps: evidence flattened,
posterior gain shrunk toward the prior, detail under-recovered).
24 new cases: seeds \(\{16,17,18\}\),
\(s_{\text{true}}\in\{0.65,0.95,1.20,1.45\}\), both classes.
Pass criteria (same shape as M20/M21): lineart M19b mean
\(\le1.10\times\) M6 mean **and** below M17 mean; natural M19b
mean \(\le1.02\times\) M17 mean **and** wins vs M6 \(\ge9/12\).
The natural wins-vs-M6 clause is the one genuinely at risk here:
over-damping erodes exactly the margin over the fixed-regulariser
Wiener baseline. Fail on either class ⇒ M19b base is
\(\sigma\)-fragile under 10× overestimate and a \(\sigma\)
upper-bound/estimation step becomes the redesign target, recorded
as such — no threshold retuning on these cases.
