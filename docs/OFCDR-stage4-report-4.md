# OFCDR Stage 4 — Report 4: Wiener Baseline Beats M5 (17/24)

**CI run:** 53173288732 (commit 688abb7, GREEN). Owner rule: research does
not stop until invention is confirmed; a losing baseline comparison is
recorded, not hidden.

## Verdict

M6 = Wiener/Tikhonov deconvolution correction (assumed blur \(s_0=0.8\),
regularisation 0.01), same 24 cases as Report 3
(natural + line-art × \(s_{\text{true}}\in\{0.6,1.0,1.2,1.4\}\) × 3 seeds):

- **M5 beats M0 in 24/24** (unchanged).
- **M5 beats M6 in only 7/24.** Wiener wins 17/24.
- M5's 7 wins concentrate at extreme low mismatch \(s_{\text{true}}=0.6\)
  (6/6 there: natural 34.64/34.29/36.45 vs Wiener 37.18/37.32/40.11;
  line-art 25.82/24.00/26.27 vs 31.47/32.22/31.70) plus one line-art
  \(s_{\text{true}}=1.0\) case (25.61 vs 25.73).
- At \(s_{\text{true}}\in\{1.2,1.4\}\) Wiener wins 12/12, often by
  1–3 error units (e.g. natural seed 1, \(s_{\text{true}}=1.2\):
  Wiener 35.32 vs M5 36.61 vs M0 37.36).

## Interpretation (labelled)

- **DISPROVEN** (at this scale/protocol): "M5's advantage over zero detail
  implies advantage over a strong classical baseline." It does not.
- **CONJECTURE:** the certificate cap \(\tau\) is over-restrictive when the
  direction is good — Wiener is uncapped, M5 is capped, so part of the gap
  may be the cap, not the direction. Needs the M6c ablation (capped
  Wiener) to separate cap effect from direction effect.
- **CONJECTURE:** M5's TV-seeded direction is weaker than Wiener's
  deconvolution direction in the observed band; family-agreement may only
  add value on top of a strong seed (M7 test) or at extreme mismatch
  where deconvolution amplifies wrongly.
- Novelty: still **UNVERIFIED**. No measurable advantage over Wiener is
  established; without that, no invention claim is possible regardless of
  prior-art outcome.

## Next (this push)

1. **M6c** — Wiener correction certificate-capped to \(\tau\): isolates
   the cap's cost/benefit on a strong direction.
2. **M7** — family-agreement predicted detail seeded from the Wiener
   correction (instead of TV), no oracle, capped: tests direction source.
3. If M7 ≤ M6 still, next candidates: cap relaxation schedule
   \(\tau(\text{mismatch estimate})\), energy-estimator calibration
   (Report 3 item 1), factor 4 / phase mismatch.
