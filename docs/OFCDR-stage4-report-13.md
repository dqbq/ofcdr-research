# OFCDR Stage 4 — Report 13: M14 Direction Audit — \(z_7\) Direction Is Weak in Both Classes

**CI run:** 53183871328 (commit 5a31ba9, GREEN, 1m17s). Same 24 cases.
M14 was the pre-registered \(z_7\) direction-quality audit of Report 12
(diagnostic only; ground truth used solely to measure
\(\rho_7=\cos\angle(x-x_0,z_7)\) and \(\rho_W=\cos\angle(x-x_0,x_6-x_0)\)).

## Verdict (numbers from CI log)

- **Mean \(\rho_7\): natural 0.320, lineart 0.359** (min 0.209 in both
  classes). Both are far below the pre-registered "direction sound"
  bar of 0.7, and the class gap is only 0.040. By the branch fixed in
  Report 12 this is **direction-limited, in both classes** — not a
  scale-only problem and not a one-class problem.
- **Oracle ceiling along \(z_7\):** mean
  \(\sqrt{1-\rho_7^2}\) is 0.946 (natural) and 0.928 (lineart), i.e.
  even with the exact oracle scale \(\alpha^*\), \(x_0+\alpha^* z_7\)
  removes only ~5–7% of the residual norm \(\|x-x_0\|\). Mean
  \(\rho_7^2\) is 0.105 / 0.137: the direction explains only about a
  tenth of the residual energy. Report 6's "oracle-scaled \(z_7\)
  wins 20/24, scale is binding" survives as a win count, but the
  headroom behind that win is small; scale estimation was never the
  whole problem.
- **\(\rho_7>\rho_W\) in 20/24** (natural 9/12, lineart 11/12), but
  the mean margin is tiny: \(\rho_7-\rho_W\) averages +0.019
  (natural: 0.320 vs 0.301) and +0.021 (lineart: 0.359 vs 0.338).
  The family-agreement iteration barely rotates its Wiener seed
  toward the truth. At \(s_{\text{true}}=0.6\) on natural it rotates
  *away* in 3/3 cases (\(\rho_7\) 0.209–0.256 vs \(\rho_W\)
  0.222–0.272).
- **Cap still binds below oracle in 18/24** (\(\alpha^*_7\) above
  the cap scale in 9/12 per class; cap scale = 1.000 in 5/12 natural
  and 8/12 lineart). So both losses are real: cap loss on top of a
  weak direction. Fixing scale alone caps out at the 0.946/0.928
  ceiling above.
- **\(\hat\gamma\) floor-hit separates the classes exactly as
  expected:** 9/12 lineart vs 0/12 natural. Recorded as a candidate
  gate signal only; it must be validated on fresh seeds before any
  hybrid use, and is not tuned on these 24 cases.

## Mechanism (labelled)

- **PROVEN** (from the 24 cases, exact): the pre-registered 0.7 bar
  is missed by a wide margin in both classes, and the oracle-scale
  ceiling along \(z_7\) is a 5–7% residual reduction. No scale rule
  — certificate-bounded or otherwise — can turn \(z_7\) into a large
  win over \(x_0\). The Report 12 "direction class-limited" branch
  applies, with the correction that it is not class-specific.
- **DISPROVEN**: the working assumption behind Reports 6–12 that
  direction was sound and only scale estimation (M9–M13) stood
  between \(z_7\) and a measurable advantage. Those estimator
  rejections stand, but they were optimising the scalar in front of
  a direction that carries ~10–14% of the residual energy.
- **CONJECTURE**: the 0.7 bar itself may be unattainable in this
  setup. The residual \(x-x_0\) contains null-space detail the
  observation barely constrains; even the exact posterior mean under
  the true generative spectrum may sit well below \(\rho=0.7\)
  (M12's natural mean error 31.10 against mean \(\|x-x_0\|\approx
  37.3\) corresponds to an equivalent \(\rho\approx0.55\)). If the
  ceiling is ~0.55, then \(z_7\) at 0.320 leaves real but bounded
  headroom, and direction construction — not another estimator — is
  where it must be won. M15 (below) measures that ceiling directly
  instead of guessing it.
- Novelty remains **UNVERIFIED**. Nothing here is OFCDR-specific;
  \(z_7\)'s direction quality is a property of the current
  construction, and the formula-level prior-art audit is still owed
  before any novelty language.

## What survives

M12/M13 remain the strongest natural-class methods (12/12 vs M6,
ratio 0.849) and unusable on lineart; the fitted-spectrum route stays
closed. The open question narrows: is there a direction construction
— family-agreement or otherwise — whose \(\rho\) approaches the
posterior ceiling in both classes without a fitted spectrum, and
does a certificate rule then add anything on top? That is a
direction question first, a scale question second.

## Next (this push): M15 direction-candidate audit

Pre-registered spec, fixed before seeing results. Diagnostic only;
ground truth used solely to measure \(\rho=\cos\angle(x-x_0,d)\) per
case, aggregated by class (mean \(\rho\), wins vs \(\rho_7\)).
Candidate directions \(d\), all constructed without oracle except
where labelled:

- \(z_7\) (current family-agreement direction) and \(z_5\) (TV-seeded);
- Wiener correction \(x_6-x_0\) and its \(\ker A_0\) projection
  (exactly \(z_7\)'s seed before iteration — isolates what the
  120-iteration family-agreement loop itself adds or destroys);
- TV correction \(x_1-x_0\) and its \(\ker A_0\) projection;
- M13 posterior direction \(x_{13}-x_0\) (fitted spectrum; diagnostic
  only, route stays closed);
- fixed-prior GP direction: exact posterior mean with
  \(s=s_0=0.8\), \(\gamma=2\), no fitting (classical, no oracle);
- oracle-GP direction: exact posterior mean with \(s=s_{\text{true}}\),
  \(\gamma=1.8\) (the natural class's true spectral exponent) —
  ceiling reference; meaningful for natural, reported for lineart
  only as a number.

Criteria, fixed now:

- **Iteration verdict:** if mean \(\rho\) of the projected Wiener
  seed is within 0.01 of \(\rho_7\) in both classes, the
  family-agreement iteration contributes nothing to direction and
  must be redesigned or dropped; if it is \(\ge0.03\) below
  \(\rho_7\) in both classes, the iteration is doing real work and
  the seed/projection is the limit.
- **Direction candidate:** any non-oracle candidate beating
  \(\rho_7\) by \(\ge0.05\) mean in both classes becomes the new
  direction-construction base for the next step. A candidate winning
  in one class only is recorded, not adopted (no class tuning on
  these 24 cases).
- **Ceiling verdict:** if oracle-GP mean \(\rho\) on natural is
  \(<0.7\), the Report 12 bar is retired as unattainable and future
  bars are set relative to the measured ceiling; if it is
  \(\ge0.7\), direction headroom is large and construction work
  continues against the 0.7 bar.
