# OFCDR Stage 4 — Report 23: M24 High-Noise Sigma Overestimate FAILED Both Classes; M25 Joint-Whittle Sigma Estimation Pre-Registered

**CI run:** 53196093299 (commit b4e6134, GREEN). M24 judged only on
the 24 new cases (seeds 22–24, \(s_{\text{true}}\in\{0.75,1.05,1.25,1.45\}\),
\(\sigma_{\text{true}}=0.05\), \(\sigma_{\text{assumed}}=0.5\) — a 10×
overestimate at high noise, last corner of the \(\sigma\) 2×2), per
Report 22.

## Verdict (numbers from CI log)

| M24 class | gate hits | M19b | M17 | M6 | fixed | M19b<M6 | \(\hat s\) bias |
|---|---|---|---|---|---|---|---|
| natural | 3/12 | 45.462 | 45.707 | 38.406 | 44.403 | 0/12 | +0.310 |
| lineart | 1/12 | 33.258 | 33.412 | 29.046 | 32.333 | 0/12 | +0.358 |

- **Both pre-registered clauses FAILED.** Lineart: M19b 33.258
  \(>1.10\times\) M6 mean (31.951), though still below M17
  (33.412). Natural: M19b 45.462 \(\le1.02\times\) M17 (46.621)
  holds, but wins vs M6 are 0/12, far below the \(\ge9/12\) clause.
- **PROVEN** (pre-registered criteria, untouched cases): the
  \(\sigma\) failure mode is asymmetric. M19b survives 10×
  \(\sigma\) error in both directions at low noise (M21/M22) and
  10× underestimate at \(\sigma_{\text{true}}=0.05\) (M23), but
  10× **overestimate** at \(\sigma_{\text{true}}=0.05\)
  (\(\sigma_{\text{assumed}}=0.5\), assumed variance 100× true)
  destroys the advantage over M6 in both classes (0/24 wins).
  Over-damping, not under-damping, is the binding risk: with
  noise told 10× too large, evidence, gate fit and posterior all
  shrink toward the prior and \(\hat s\) bias flips strongly
  positive (+0.31/+0.36, vs −0.14/−0.00 in M23).
- M19a sanity (not judged): lineart 32.911, natural 43.937 —
  M19a slightly better than M19b here, but both far above M6;
  variant choice is not the failure cause.
- Per Report 22's pre-registered consequence, no threshold
  retuning on these cases. The redesign target is a
  \(\sigma\) estimation/upper-bound step from \(y\) alone, so a
  claimed \(\sigma\) 10× too large cannot silently over-damp.
- **UNVERIFIED / novelty**: unchanged. Ingredients classical,
  combination unaudited at formula level, advantage shown only vs
  M6/fixed-GP on synthetic truth. No novelty claimed. The
  formula-level prior-art equivalence audit of the s-MAP +
  misfit-gate combination remains queued after the \(\sigma\)
  estimation question closes.

## Next (this push): M25 joint-Whittle \(\sigma\) estimation

Pre-registered spec, fixed before seeing results:
\(\hat\sigma\) estimated from \(y\) alone by minimising the
Whittle NLL \(\sum \log\mathrm{var} + P/\mathrm{var}\) jointly
over \(\sigma\in\{10^{-3+0.25k}:k=0,\dots,12\}\) (generic
quarter-decade grid, 0.001–1.0), \(s\in[0.4,1.6]\) step 0.1,
\(\gamma\in[1.0,3.0]\) step 0.2 (floor as in M13), \(C\)
profiled by golden section per combination — the same alias
variance model as M11/M17. \(\hat\sigma\) then **replaces** the
claimed \(\sigma_{\text{assumed}}\) everywhere in the M19b
pipeline (evidence, gate fit, posterior). 24 new cases:
seeds \(\{25,26,27\}\), \(s_{\text{true}}\in\{0.7,0.95,1.2,1.4\}\),
both classes, \(\sigma_{\text{true}}=0.05\), claimed
\(\sigma=0.5\) (the exact M24 failure regime, fresh cases).

Pass criteria (fixed now): same clauses as M20–M24 — lineart
M19b mean \(\le1.10\times\) M6 mean **and** below M17 mean;
natural M19b mean \(\le1.02\times\) M17 mean **and** wins vs M6
\(\ge9/12\) — **and** \(\hat\sigma\) within a factor 2 of
\(\sigma_{\text{true}}\) (i.e. \([0.025,0.10]\)) in \(\ge18/24\)
cases. Fail on the \(\hat\sigma\) clause ⇒ joint Whittle
\(\sigma\) is not identifiable against the signal spectrum on
this family and a different estimator (e.g. high-frequency
residual floor, or a hard \(\sigma\) upper bound from \(y\))
becomes the redesign target. Fail on reconstruction clauses with
\(\hat\sigma\) accurate ⇒ estimation alone does not repair
over-damping damage and the pipeline's \(\sigma\) sensitivity
itself must be redesigned. No grid/threshold retuning on these
cases either way.
