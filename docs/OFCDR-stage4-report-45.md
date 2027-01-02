# OFCDR Stage 4 — Report 45: M46 Replication Passes Both Classes; M47 Sigma-Robustness Pre-Registered

**CI run:** 53285609952 (commit b3153dc, **GREEN**, 29m14s).
M46 judged on its 24 fresh cases per Report 44 (seeds 94–96,
$s_{\text{true}}\in\{0.8,1.0,1.3,1.5\}$, both classes,
$\sigma_{\text{true}}=0.05$), four bars per arm per class
(wins $\ge9/12$, centre $\ge9/12$, ratio $\le1.10$, beat both
globals on mean — all arms beat both globals on mean):

`M46 natural A_fixedgam_trim5 mean=34.698 ratio_oracle=1.036 wins=6/12 centre=9/12 oracle_wins=12/12`

`M46 natural B_splus_trim5 mean=34.748 ratio_oracle=1.038 wins=9/12 centre=9/12 oracle_wins=12/12`

`M46 natural C_sshrink_trim5 mean=34.689 ratio_oracle=1.036 wins=9/12 centre=9/12 oracle_wins=12/12`

`M46 lineart A_fixedgam_trim5 mean=26.447 ratio_oracle=1.045 wins=9/12 centre=12/12 oracle_wins=12/12`

`M46 lineart B_splus_trim5 mean=27.078 ratio_oracle=1.070 wins=6/12 centre=12/12 oracle_wins=12/12`

`M46 lineart C_sshrink_trim5 mean=26.838 ratio_oracle=1.061 wins=9/12 centre=12/12 oracle_wins=12/12`

- **Arm C ($\hat s$ shrunk toward 1.15 by 0.8, fixed
  $\gamma=2$, trim5) passes all four bars in both classes
  again**, exactly at the wins bar (9/12 + 9/12). Per Report
  44's pre-registered reading, the estimator is **confirmed at
  $\sigma=0.05$ on this grid**: two independent seed sets
  (91–93, 94–96), C wins 10/12+9/12 natural, 9/12+9/12
  lineart. Controls replicate their failure pattern exactly
  (A fails natural wins 6/12, B fails lineart wins 6/12 in
  both runs), so the shrink is doing real work, not riding a
  generally easy grid.
- **Margin is thin:** C sits on the wins bar, not above it, and
  natural centre is exactly 9/12 (the $\hat\sigma$ floor
  collapse at $s_{\text{true}}=0.8$–$1.0$, centre ratio up to
  28.8, hedged by the MAD centre). Oracle ceiling 12/12 both
  classes again. **PROVEN** on these cases.
- **Labels:** "C-shrink passes both classes at $\sigma=0.05$,
  seeds 91–96" **PROVEN**; robustness to other noise levels,
  off-grid $s$, and spectrum mismatch ($\gamma_{\text{true}}
  \ne2$) **UNVERIFIED**; novelty **UNVERIFIED**, not claimed —
  no formula-level prior-art equivalence audit has been done
  for this estimator, and shrinkage of a Whittle $\hat s$ is
  classical empirical-Bayes machinery until that audit says
  otherwise.

## M47 (this push): sigma robustness

Identical pipeline, arms A/B/C unchanged, no retuning, 48 fresh
cases: seeds 97–99, $s_{\text{true}}\in\{0.8,1.0,1.3,1.5\}$,
both classes, at $\sigma_{\text{true}}\in\{0.02,0.10\}$
(12 cases per class per sigma). Globals and oracle rescale
with $\sigma_{\text{true}}$: under $=\sigma_{\text{true}}/10$,
oracle $=\sigma_{\text{true}}$, over $=10\sigma_{\text{true}}$,
all at true $s$, $\gamma=2$. Same four bars per class per
sigma, oracle ceiling printed.

Pre-registered reading: if C passes both classes at both
sigmas, the estimator is noise-level robust over a 5× range
and the next step is spectrum mismatch
($\gamma_{\text{true}}\in\{1.5,2.5\}$); if C fails at one
sigma, the confirmed claim stays scoped to $\sigma\approx
0.05$ and the failure mode (wins vs centre vs ratio) decides
whether $\hat s$ or $\hat\sigma$ is the binding constraint at
that noise level. A/B remain controls.
