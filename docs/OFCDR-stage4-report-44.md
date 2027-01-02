# OFCDR Stage 4 — Report 44: M45 C-Shrink Passes Both Classes; M46 Replication Pre-Registered

**CI runs:** 53270985034 (commit 0a9f871, **RED** — stale M44 arm
names in the M45 summary raised `KeyError` after all 24 M45 cases
printed; a bookkeeping bug, not a result) then 53278230751
(commit e2aa54f, **GREEN**, 1h8m29s) rerunning M45 unchanged.
M45 judged on its 24 fresh cases per Report 43 (seeds 91–93,
$s_{\text{true}}\in\{0.8,1.0,1.3,1.5\}$, both classes,
$\sigma_{\text{true}}=0.05$), four bars per arm per class
(wins $\ge9/12$, centre $\ge9/12$, ratio $\le1.10$, beat both
globals on mean — all arms beat both globals on mean):

`M45 natural A_fixedgam_trim5 mean=34.418 ratio_oracle=1.035 wins=6/12 centre=10/12 oracle_wins=12/12`

`M45 natural B_splus_trim5 mean=34.236 ratio_oracle=1.030 wins=10/12 centre=10/12 oracle_wins=12/12`

`M45 natural C_sshrink_trim5 mean=34.404 ratio_oracle=1.035 wins=10/12 centre=10/12 oracle_wins=12/12`

`M45 lineart A_fixedgam_trim5 mean=27.061 ratio_oracle=1.024 wins=9/12 centre=12/12 oracle_wins=12/12`

`M45 lineart B_splus_trim5 mean=28.053 ratio_oracle=1.061 wins=6/12 centre=12/12 oracle_wins=12/12`

`M45 lineart C_sshrink_trim5 mean=27.250 ratio_oracle=1.031 wins=9/12 centre=12/12 oracle_wins=12/12`

- **Arm C ($\hat s$ shrunk toward 1.15 by 0.8 at reconstruction,
  fixed $\gamma=2$, trim5) passes all four bars in both classes**
  — the first both-class pass in this sequence. Per Report 43's
  pre-registered reading, the shrink correction is adopted as the
  estimator candidate. Arm A replicates its lineart pass (9/12)
  but fails natural wins (6/12); arm B (+0.1 shift) passes
  natural (10/12) and fails lineart (6/12), confirming the
  class-dependent bias sign.
- **Oracle ceiling is 12/12 in both classes**, so the wins bar
  was attainable; earlier failures were estimator quality, not a
  mis-set bar. **PROVEN** (on these cases).
- **Caveats, unchanged:** centre fails are $\hat\sigma$ floor
  collapse at natural $s_{\text{true}}=0.8$ (centre ratio
  26–31 in 2/12, hedged by the MAD centre so error stays
  bounded); $\gamma=2$ is assumed, not estimated — robustness
  when the true spectrum differs is untested; shrink centre 1.15
  and factor 0.8 were chosen before M45 but from the same grid
  family, so fresh-seed replication is required before any
  adoption claim hardens.
- **Labels:** "shrink correction passes both classes at
  $\sigma=0.05$" **PROVEN** on seeds 91–93, **UNVERIFIED** as a
  general claim until replication; "universal +0.1 shift"
  **DISPROVEN** (helps natural, hurts lineart); novelty
  **UNVERIFIED**, not claimed — fixed-$\gamma$ empirical-Bayes
  GP with $\hat s$ shrinkage is classical machinery until the
  formula-level prior-art audit says otherwise.

## M46 (this push): C-shrink replication, fresh seeds

Identical M45 pipeline, 24 fresh cases (seeds 94–96, same grid,
$\sigma_{\text{true}}=0.05$), arms A/B/C unchanged, same four
bars, oracle ceiling printed. No threshold or shrink retuning.

Pre-registered reading: if C passes both classes again, the
estimator is confirmed at $\sigma=0.05$ on this grid and the
next step is robustness (different $\sigma_{\text{true}}$,
off-grid $s$, spectrum mismatch); if C fails either class, the
M45 pass was seed luck, the shrink claim returns to
**CONJECTURE**, and $\hat s$ estimation quality is again the
binding constraint. A/B are controls, not candidates.
