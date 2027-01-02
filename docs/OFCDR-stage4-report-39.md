# OFCDR Stage 4 — Report 39: M40 Realistic Joint Estimation FAILED Both Arms, Both Classes; M41 Parameter Ablation Pre-Registered

**CI run:** 53246185730 (commit 89d5f5a, **GREEN**, 29m58s). M40
judged on its 24 fresh cases per Report 38 (seeds 76–78,
$s_{\text{true}}\in\{0.8,1.0,1.3,1.5\}$, both classes,
$\sigma_{\text{true}}=0.05$): joint Whittle fit of
$(s,\gamma,\sigma,C)$ from $y$ alone, $r=4$ hedge, arm (a)
boundary selector, arm (b) low-$\hat\sigma$ selector.

## M40 verdict (numbers from CI log)

`M40-realistic natural err_a mean err_a=35.344 err_under=39.044 err_over=43.311 err_oracle=33.643 ratio_oracle=1.051 wins_or_ties_vs_best_global=7/12 centre_within_4x=8/12`

`M40-realistic natural err_b mean err_b=35.442 err_under=39.044 err_over=43.311 err_oracle=33.643 ratio_oracle=1.054 wins_or_ties_vs_best_global=7/12 centre_within_4x=8/12`

`M40-realistic lineart err_a mean err_a=37.916 err_under=32.606 err_over=33.294 err_oracle=25.002 ratio_oracle=1.517 wins_or_ties_vs_best_global=5/12 centre_within_4x=11/12`

`M40-realistic lineart err_b mean err_b=37.619 err_under=32.606 err_over=33.294 err_oracle=25.002 ratio_oracle=1.505 wins_or_ties_vs_best_global=5/12 centre_within_4x=12/12`

- **Both arms FAIL in both classes** against the pre-registered
  bars (wins $\ge9/12$, centre $\ge9/12$, ratio $\le1.10$, beat
  both globals). Natural fails on wins (7/12) and centre (8/12)
  despite a good mean ratio (1.051/1.054); lineart fails
  catastrophically — mean error 37.9/37.6 is *worse than both
  global competitors* (32.606/33.294), ratio 1.517/1.505.
  M40a and M40b are **DISPROVEN as specified**. Removing the
  isolated frame broke the estimator; M39's both-class pass does
  not transfer end-to-end.
- **Diagnosis from per-case logs (not a retune):** the binding
  error is $(s,\gamma)$ misidentification, not the centre
  selector. On lineart at $s_{\text{true}}\le1.0$,
  $\hat s$ is grossly over-estimated (0.8→1.2–1.3, 1.0→1.2–1.4)
  with $\hat\gamma$ pinned at or near the 1.0 floor in 5 of 6
  cases; per-case errors 48.4–58.2 against oracle 19.9–25.8.
  The Whittle fit trades spectral slope ($\gamma$) against blur
  ($s$): lineart's non-power-law spectrum is fit by a shallow
  prior plus heavy blur, and reconstruction at that $\hat s$
  destroys detail the oracle keeps. On natural, $\hat s$ is
  closer (0.7–1.6) but $\hat\gamma$ scatters over the full
  1.25–3.0 grid and $\hat\sigma$ collapses to the boundary in
  3 of 12 cases, where the MAD centre ratio is 12.5–26.9 (the
  known natural MAD over-estimate from Report 38) — centre
  misses are exactly those selector firings.
- **Labels:** M40a/M40b **DISPROVEN**. The slope/blur trade-off
  diagnosis is **CONJECTURE** until the ablation below isolates
  it. Novelty: **UNVERIFIED**, not claimed.

## M41 (this push): parameter ablation — which estimation error binds?

Same joint Whittle fit, hedge and boundary-selector centre as
M40a, one parameter held at truth per arm, 24 fresh cases
(seeds 79–81, same $s_{\text{true}}$ grid, both classes,
$\sigma_{\text{true}}=0.05$):

- **Arm A** $s=s_{\text{true}}$ fixed; fit $(\gamma,\sigma,C)$.
- **Arm B** $\gamma=2$ fixed; fit $(s,\sigma,C)$.
- **Arm C** $s=s_{\text{true}}$, $\gamma=2$ fixed; fit
  $(\sigma,C)$ only — closest to the M39 isolated frame, but
  $\sigma$ still estimated.

Pre-registered reading, same four bars per arm per class:
if B passes lineart where M40 failed, $\gamma$ estimation (the
slope/blur trade-off) is the binding error and a fixed-$\gamma$
or $\gamma$-regularised estimator is the next design step; if A
passes but B fails, $s$ estimation binds even at correct
$\gamma$; if C fails, $\sigma$/centre estimation alone binds and
the M39 pass was frame-dependent in a deeper way. No threshold
retuning whatever the outcome; the ablation pattern, not a new
knob, sets the next step.
