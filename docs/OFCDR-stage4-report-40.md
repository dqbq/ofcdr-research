# OFCDR Stage 4 — Report 40: M41 Ablation — $s$ Estimation Binds on Lineart Even at True $\gamma$; M42 Trimmed-Whittle Pre-Registered

**CI run:** 53249486948 (commit 4e8914b, **GREEN**, 42m21s). M41
judged on its 24 fresh cases per Report 39 (seeds 79–81,
$s_{\text{true}}\in\{0.8,1.0,1.3,1.5\}$, both classes,
$\sigma_{\text{true}}=0.05$): arm A $s=s_{\text{true}}$ fixed,
arm B $\gamma=2$ fixed, arm C both fixed.

## M41 verdict (numbers from CI log)

`M41-ablation natural A_sfixed mean=33.862 ratio_oracle=1.017 wins=9/12 centre=9/12`

`M41-ablation natural B_gamfixed mean=34.003 ratio_oracle=1.021 wins=10/12 centre=10/12`

`M41-ablation natural C_bothfixed mean=33.660 ratio_oracle=1.011 wins=12/12 centre=12/12`

`M41-ablation lineart A_sfixed mean=26.508 ratio_oracle=1.007 wins=11/12 centre=11/12`

`M41-ablation lineart B_gamfixed mean=30.297 ratio_oracle=1.151 wins=6/12 centre=10/12`

`M41-ablation lineart C_bothfixed mean=26.665 ratio_oracle=1.013 wins=12/12 centre=12/12`

- **Arm C passes both classes 12/12** (ratio 1.011/1.013):
  $\sigma$/centre estimation alone does **not** bind; the M39
  pass was not frame-dependent in that deeper way.
- **Arm A passes both classes** (natural exactly at the
  9/12+9/12 bars, ratio 1.017; lineart 11/12, ratio 1.007):
  $\gamma$ estimation alone is survivable, though natural is
  borderline ($\hat\gamma=1.75$ with $\hat\sigma$ collapsing to
  the 0.001 floor at $s_{\text{true}}=0.8$ in 2 of 3 seeds,
  centre ratio 26.5–28.7 there).
- **Arm B passes natural (10/12, ratio 1.021) but FAILS lineart
  (6/12, ratio 1.151):** per Report 39's pre-registered reading,
  **$s$ estimation binds on lineart even at correct $\gamma$**.
  $\hat s$ is systematically over-estimated in every lineart
  case (+0.1 to +0.3: 0.8→1.1, 1.0→1.1–1.2, 1.3→1.3–1.4,
  1.5→1.6). The slope/blur trade-off is therefore **not** the
  whole story — with $\gamma$ pinned at truth the Whittle fit
  still prefers excess blur on lineart, i.e. the lineart
  periodogram itself, under the power-law model, looks more
  blurred than it is. A fixed-$\gamma$ estimator is
  **DISPROVEN** as the fix.
- **Labels:** fixed-$\gamma$ remedy **DISPROVEN**; "$s$
  over-estimation is intrinsic to the lineart periodogram under
  this model" is **CONJECTURE** (one seed set, 12 cases).
  Novelty: **UNVERIFIED**, not claimed.

## M42 (this push): trimmed Whittle — do heavy-tail ordinates drive $\hat s$?

Hypothesis: lineart's sparse strong edges put a few very large
periodogram ordinates in the tail; the Gaussian Whittle
likelihood fits those by inflating blur. Trimming the largest
ordinates before fitting should pull $\hat s$ back toward truth
if so. Same fit/hedge/centre as M41 arm B/C, 24 fresh cases
(seeds 82–84, same grid):

- **Arm A** $\gamma=2$ fixed, drop top 2% periodogram ordinates.
- **Arm B** $\gamma=2$ fixed, drop top 5% ordinates.
- **Arm C** joint $(s,\gamma)$ fit, drop top 2% ordinates —
  the fully realistic version.

Pre-registered reading, same four bars per arm per class
(wins $\ge9/12$, centre $\ge9/12$, ratio $\le1.10$, beat both
globals): if A or B passes lineart where M41-B failed,
heavy-tail ordinates are implicated and trimmed fitting is the
design direction; if C also passes both classes, it becomes
the realistic estimator candidate; if all fail lineart, the
trim hypothesis is **DISPROVEN** and the next step is a
different $s$ identification route (e.g. aliasing-band ratios),
not a larger trim. No threshold retuning.
