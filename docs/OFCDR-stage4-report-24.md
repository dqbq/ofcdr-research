# OFCDR Stage 4 — Report 24: M25 Joint-Whittle Sigma Estimation PASSED (Exactly at Threshold); M26 Do-No-Harm Pre-Registered

**CI run:** 53197727562 (commit 954e62d, GREEN, 7m35s). Note: the
first M25 push (2f3de41, CI 53197542171) crashed in the sweep on a
`sigma_hat=None` print and `tee` masked the exit code; 954e62d
fixed the print and added `pipefail` to all CI script steps, so
M25 numbers below are from the fixed, honestly-green run. M25
judged only on the 24 new cases (seeds 25–27,
\(s_{\text{true}}\in\{0.7,0.95,1.2,1.4\}\),
\(\sigma_{\text{true}}=0.05\), claimed \(\sigma=0.5\) replaced by
joint-Whittle \(\hat\sigma\) from \(y\) alone), per Report 23.

## Verdict (numbers from CI log)

| M25 class | gate hits | M19b | M17 | M6 | fixed | M19b<M6 | \(\hat s\) bias |
|---|---|---|---|---|---|---|---|
| natural | 0/12 | 34.003 | 34.003 | 37.382 | 36.554 | 12/12 | −0.078 |
| lineart | 3/12 | 24.397 | 25.870 | 28.090 | 26.676 | 11/12 | +0.121 |

\(\hat\sigma\) within factor 2 of \(\sigma_{\text{true}}=0.05\)
(i.e. \([0.025,0.10]\)): **18/24**, exactly the pre-registered
\(\ge18/24\) threshold. Sorted hats: five at the grid floor
0.001, one 0.01778, eight 0.03162, ten 0.05623.

- **All pre-registered clauses PASSED.** Lineart: M19b 24.397
  \(\le1.10\times\) M6 (30.899) and below M17 (25.870).
  Natural: M19b 34.003 \(=1.00\times\) M17 and 12/12 wins vs M6
  (\(\ge9/12\)). \(\hat\sigma\) clause met exactly at 18/24.
- **PROVEN** (pre-registered criteria, untouched cases): joint
  Whittle \(\sigma\) estimation from \(y\) alone repairs the M24
  failure regime. Where claimed \(\sigma=0.5\) (10× overestimate
  at \(\sigma_{\text{true}}=0.05\)) gave 0/24 wins vs M6 and
  M19b above M6 in both classes (M24), replacing the claimed
  \(\sigma\) with \(\hat\sigma\) restores 23/24 wins vs M6 and
  M19b below both M17 and M6 means in lineart, equal to M17 and
  below M6 in natural. Over-damping damage is therefore an
  input-trust failure, not a pipeline-structure failure, on this
  synthetic family.
- **CONJECTURE / caution**: the \(\hat\sigma\) clause passed with
  zero margin — 6/24 hats fell below the factor-2 band, five at
  the 0.001 grid floor. The estimator can collapse to the floor
  (signal spectrum absorbing the noise floor) yet reconstruction
  still passed, consistent with M23 (10× underestimate is
  survivable). Whether floor collapse hurts when the claimed
  \(\sigma\) was actually correct is untested — that is M26.
- **UNVERIFIED / novelty**: unchanged. Ingredients classical
  (Whittle likelihood, GP posterior, misfit gate), combination
  unaudited at formula level, advantage shown only vs M6/fixed-GP
  on synthetic truth. No novelty claimed. The formula-level
  prior-art equivalence audit of the s-MAP + misfit-gate +
  \(\hat\sigma\) combination remains queued; M26 closes the
  \(\sigma\)-estimation question first.

## Next (this push): M26 do-no-harm \(\hat\sigma\)

Pre-registered spec, fixed before seeing results: identical
joint-Whittle estimator and pipeline to M25, but now the claimed
\(\sigma\) is **correct** (\(\sigma_{\text{true}}=
\sigma_{\text{claimed}}=0.05\)) and \(\hat\sigma\) still replaces
it everywhere. This tests whether always estimating \(\sigma\)
damages the regime where the claimed value needed no repair,
including the floor-collapse cases seen in M25. 24 new cases:
seeds \(\{28,29,30\}\), \(s_{\text{true}}\in\{0.8,1.0,1.3,1.5\}\),
both classes, \(\sigma_{\text{true}}=0.05\).

Pass criteria (fixed now): same clauses as M20–M25 — lineart
M19b mean \(\le1.10\times\) M6 mean **and** below M17 mean;
natural M19b mean \(\le1.02\times\) M17 mean **and** wins vs M6
\(\ge9/12\) — **and** \(\hat\sigma\) within a factor 2 of
\(\sigma_{\text{true}}\) in \(\ge18/24\) cases. Fail on
reconstruction clauses ⇒ always-estimate is not safe and the
estimator must be gated (e.g. only override a claimed \(\sigma\)
when \(\hat\sigma\) disagrees by a pre-registered factor, tested
on fresh cases). Fail only on the \(\hat\sigma\) clause with
reconstruction passing ⇒ floor collapse is benign for
reconstruction on this family and the \(\hat\sigma\)-accuracy
clause should be dropped or redesigned before any novelty audit.
No grid/threshold retuning on these cases either way.
