# OFCDR Stage 4 — Report 18: M19b Adopted Both Classes; M20 Noise Robustness Pre-Registered

**CI run:** 53190121186 (commit 148634f, GREEN). M19 judged only on
the 24 untouched validation cases (seeds 7–9,
\(s_{\text{true}}\in\{0.75,0.95,1.15,1.35\}\)), per Report 17.

## Verdict (numbers from CI log)

| fresh2 class | gate hits | M19a | M19b | M17 | M6 | fixed | M19b<M6 | \(\hat s\) bias |
|---|---|---|---|---|---|---|---|---|
| natural | 0/12 | 31.830 | 31.830 | 31.830 | 35.922 | 35.310 | 12/12 | −0.050 |
| lineart | 9/12 | 28.753 | 26.511 | 31.498 | 29.377 | 28.821 | 10/12 | +0.225 |

- **Both variants passed both pre-registered clauses.** Lineart:
  M19a 28.753 and M19b 26.511, both \(\le1.10\times\) M6 mean
  (32.315) and below M17 (31.498) — the lineart guard failure of
  Reports 16–17 is recovered. Natural: gate never fired (0/12),
  so both variants equal M17 exactly (31.830 \(\le1.02\times\)
  M17), wins vs M6 12/12 \(\ge9/12\) — adopted base undamaged.
- **Tie-break (Report 17 rule): lower lineart mean wins → M19b**
  (gated \(\hat s\)-shrink, 26.511 vs M19a gated cap 28.753,
  −7.8% further; also below fixed GP 28.821 and M6 29.377 on
  lineart, a class where M17 lost to both). **M19b is adopted as
  the Stage 4 base for both classes.**
- Sanity sets agree in direction (not judged): design lineart
  M19b 25.157 (12/12 vs M6), fresh18 lineart M19b 26.549
  (10/12); natural gate hits 0/12 design, 2/12 fresh18 with mean
  cost +1.0% vs M17 there — false-positive gate hits are rare
  and cheap, but not zero.

## Mechanism (labelled)

- **PROVEN** (pre-registered criteria, untouched cases): the
  \(\gamma_{13}\) floor-hit gate detects the \(\hat s\)-overshoot
  regime from \(y\) alone well enough that gated shrink recovers
  lineart guard compliance (26.511 vs guard bound 32.315) with
  zero natural cost on fresh2. The Report 17 conjecture is
  confirmed at this threshold, on this synthetic family.
- **CONJECTURE**: the gate is really detecting spectral-shape
  misspecification (flatter-than-\(\gamma=2\) spectrum), not
  "lineart" as such; a third class with a different shape defect
  is untested.
- **UNVERIFIED / novelty**: M19b's ingredients (empirical-Bayes
  \(s\)-MAP GP, Whittle misfit statistic, gated shrink) are each
  classical; a gated/pre-test estimator shape is also classical
  in statistics. No novelty is claimed. The formula-level
  prior-art equivalence audit for the *combination* is still owed
  before any novelty language, and measurable advantage so far
  is only vs M6/fixed-GP on this synthetic 64×64 family at
  \(\sigma=0.001\) — one noise level, one scale factor, synthetic
  truth. That is the honest boundary of "advantage" today.

## Next (this push): M20 noise robustness at \(\sigma=0.01\)

Every case so far used \(\sigma=0.001\). Pre-registered spec,
fixed before seeing results: identical M19b pipeline with
\(\sigma_{\text{true}}=\sigma_{\text{assumed}}=0.01\) (10×;
algorithm told the true \(\sigma\), so this tests noise level,
not \(\sigma\) mis-estimation — that is a later, separate test).
24 new cases: seeds \(\{10,11,12\}\),
\(s_{\text{true}}\in\{0.8,1.0,1.2,1.4\}\), both classes.
Pass criteria (same shape as M19): lineart M19b mean
\(\le1.10\times\) M6 mean **and** below M17 mean; natural M19b
mean \(\le1.02\times\) M17 mean **and** wins vs M6 \(\ge9/12\).
Fail on either class ⇒ M19b base is noise-fragile at 10× noise
and the gate/evidence noise handling becomes the redesign
target, recorded as such — no threshold retuning on these cases.
