# OFCDR Stage 4 — Report 42: M43 Joint Trim5/Winsor Fail; $\gamma$ Freedom Binding; M44 $\gamma$-Prior Pre-Registered

**CI run:** 53260206690 (commit d0f2cc8, **GREEN**, 37m44s). M43
judged on its 24 fresh cases per Report 41 (seeds 85–87,
$s_{\text{true}}\in\{0.8,1.0,1.3,1.5\}$, both classes,
$\sigma_{\text{true}}=0.05$), four bars per arm per class
(wins $\ge9/12$, centre $\ge9/12$, ratio $\le1.10$, beat both
globals on mean — all arms beat both globals on mean):

`M43 natural A_joint_trim5 mean=34.809 ratio_oracle=1.046 wins=6/12 centre=9/12`

`M43 natural B_joint_winsor5 mean=35.472 ratio_oracle=1.065 wins=6/12 centre=10/12`

`M43 natural C_gamfixed_winsor5 mean=34.343 ratio_oracle=1.032 wins=6/12 centre=7/12`

`M43 lineart A_joint_trim5 mean=30.833 ratio_oracle=1.229 wins=6/12 centre=11/12`

`M43 lineart B_joint_winsor5 mean=33.391 ratio_oracle=1.331 wins=5/12 centre=12/12`

`M43 lineart C_gamfixed_winsor5 mean=26.857 ratio_oracle=1.071 wins=7/12 centre=12/12`

- **No arm passes either class.** Joint arms A/B fail lineart
  badly (ratio 1.229/1.331) with $\hat\gamma$ floored at 1.0 in
  most low-$s$ cases and $\hat s$ inflated (0.8→1.1–1.2):
  trim5 does **not** rescue joint estimation. Per Report 41's
  pre-registered reading, $\gamma$ freedom remains the binding
  constraint even under robust fitting.
- **Winsorising does not beat dropping**: C (winsor, fixed
  $\gamma$) fails lineart wins 7/12 where M42-B (trim5, fixed
  $\gamma$, different seeds) passed 9/12; B is the worst lineart
  arm. "Dropping caused natural's failure" is **not supported** —
  natural wins stay 6/12 in every arm despite ratio $\le1.065$.
- **Labels:** "joint $(s,\gamma)$ Whittle is viable under robust
  fitting" **DISPROVEN** at trim5/winsor5; "$\gamma$ must be
  constrained/prior-weighted" **CONJECTURE** strengthened;
  natural wins-bar failure at good ratio remains unexplained
  (**UNVERIFIED** mechanism). Novelty: **UNVERIFIED**, not claimed.

## M44 (this push): $\gamma$ prior / range restriction, joint trim5

Same fit/hedge/centre, 24 fresh cases (seeds 88–90, same grid):

- **Arm A** joint, $\gamma\in[1.5,2.5]$ hard range, trim5.
- **Arm B** joint, penalty $100(\gamma-2)^2$ added to NLL, trim5.
- **Arm C** joint, penalty $400(\gamma-2)^2$ added to NLL, trim5.

Pre-registered reading, same four bars: if any arm passes both
classes, it becomes the realistic estimator candidate; if arms
pass lineart but natural wins stay $\le6/12$, the natural
wins-bar mechanism (not $\gamma$) is the next investigation; if
all fail lineart, $\gamma$ prior at these strengths is
insufficient and fixed-$\gamma$ trim5 (M42-B) remains the only
passing configuration. No threshold retuning.
