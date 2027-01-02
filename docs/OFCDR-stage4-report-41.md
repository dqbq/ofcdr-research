# OFCDR Stage 4 — Report 41: M42 Trim5 Passes Lineart at Fixed $\gamma$, Joint Still Fails; M43 Joint-Trim5 + Winsorised Pre-Registered

**CI run:** 53253995226 (commit 2460694, **GREEN**, 1h1m18s). M42
judged on its 24 fresh cases per Report 40 (seeds 82–84,
$s_{\text{true}}\in\{0.8,1.0,1.3,1.5\}$, both classes,
$\sigma_{\text{true}}=0.05$), four bars per arm per class
(wins $\ge9/12$, centre $\ge9/12$, ratio $\le1.10$, beat both
globals on mean — all arms beat both globals):

`M42-trimmed natural A_gamfixed_trim2 mean=34.552 ratio_oracle=1.034 wins=6/12 centre=8/12`

`M42-trimmed natural B_gamfixed_trim5 mean=35.107 ratio_oracle=1.051 wins=6/12 centre=6/12`

`M42-trimmed natural C_joint_trim2 mean=35.385 ratio_oracle=1.059 wins=6/12 centre=11/12`

`M42-trimmed lineart A_gamfixed_trim2 mean=26.064 ratio_oracle=1.060 wins=6/12 centre=12/12`

`M42-trimmed lineart B_gamfixed_trim5 mean=25.225 ratio_oracle=1.026 wins=9/12 centre=11/12`

`M42-trimmed lineart C_joint_trim2 mean=30.172 ratio_oracle=1.227 wins=6/12 centre=10/12`

- **Arm B passes lineart** (9/12, 11/12, ratio 1.026) where
  M41-B (same fixed $\gamma=2$, no trim) failed (6/12, ratio
  1.151): per Report 40's pre-registered reading, **heavy-tail
  ordinates are implicated** and trimmed fitting is the design
  direction. $\hat s$ on lineart moved from systematic
  over-estimation (+0.1…+0.3) to near/under truth
  (0.8→0.8–0.9, 1.0→0.9–1.0, 1.3→1.1–1.2, 1.5→1.2–1.4).
- **Trimming hurts natural**: all three arms fail wins (6/12);
  A/B also fail centre (8/12, 6/12) with $\hat\sigma$ collapsing
  to the 0.001 floor at $s_{\text{true}}\le1.0$ and $\hat s$
  under-estimated (0.8→0.6–0.7). Dropping ordinates biases the
  scale/noise split on the class whose tail is genuine signal.
- **Arm C (joint, trim2) fails both classes** (lineart ratio
  1.227, $\hat\gamma$ floored at 1.0 in most lineart cases):
  trim2 is not enough once $\gamma$ is free — the slope/blur
  trade-off re-opens. It does **not** become the realistic
  estimator candidate.
- **Labels:** "heavy-tail ordinates drive lineart $\hat s$
  inflation" **CONJECTURE** strengthened (one seed set, 12 cases,
  pre-registered contrast passed); "trimming is class-neutral"
  **DISPROVEN**; joint realistic estimator still **UNVERIFIED**.
  Novelty: **UNVERIFIED**, not claimed.

## M43 (this push): joint at trim5, and winsorising instead of dropping

Two untested combinations follow directly: (i) joint
$(s,\gamma)$ at trim5 — B's trim level with C's freedom;
(ii) winsorising — cap ordinates at the 95th percentile instead
of dropping them, keeping the ordinate count so the
scale/noise split is less biased (aimed at natural's centre
failures). Same fit/hedge/centre, 24 fresh cases (seeds 85–87,
same grid):

- **Arm A** joint $(s,\gamma)$, drop top 5% ordinates.
- **Arm B** joint $(s,\gamma)$, winsorise top 5%.
- **Arm C** $\gamma=2$ fixed, winsorise top 5% (control against
  M42-B trim5).

Pre-registered reading, same four bars: if A or B passes both
classes, it becomes the realistic estimator candidate; if C
passes lineart but A/B fail, $\gamma$ freedom remains the
binding constraint even under robust fitting and the next step
is a $\gamma$ prior/penalty, not more trimming; if winsor arms
beat trim arms on natural centre while holding lineart, dropping
(not robustness itself) caused natural's failure. No threshold
retuning.
