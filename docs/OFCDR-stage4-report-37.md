# OFCDR Stage 4 — Report 37: M38 Per-Mode Likelihood PASSED Natural, FAILED Lineart (Centre Floored Exactly at $s\le1.0$); M39 Boundary-Triggered Spatial Fallback Pre-Registered

**CI run:** 53239196231 (commit 0dcbf07, **GREEN**, 31m47s). M38 judged
on its 24 fresh cases per Report 36 (seeds 70–72,
$s_{\text{true}}\in\{0.8,1.0,1.3,1.5\}$, both classes,
$\sigma_{\text{true}}=0.05$). Arm (a) all modes, arm (b) lowest-half
$q$ modes, per-mode Whittle centre, $r=4$ hedge unchanged.

## M38 verdict (numbers from CI log)

`M38-permode natural err_a mean err_a=34.121 err_under=38.691 err_over=43.780 err_oracle=33.856 ratio_oracle=1.008 wins_or_ties=11/12 centre_within_4x=11/12`

`M38-permode natural err_b mean err_b=34.113 err_under=38.691 err_over=43.780 err_oracle=33.856 ratio_oracle=1.008 wins_or_ties=12/12 centre_within_4x=11/12`

`M38-permode lineart err_a mean err_a=26.792 err_under=33.218 err_over=34.000 err_oracle=26.210 ratio_oracle=1.022 wins_or_ties=6/12 centre_within_4x=6/12`

`M38-permode lineart err_b mean err_b=26.775 err_under=33.218 err_over=34.000 err_oracle=26.210 ratio_oracle=1.022 wins_or_ties=6/12 centre_within_4x=6/12`

- **Natural: both arms PASS all four clauses.** Per-mode likelihood
  fixes what bin-mean OLS (M35–M37) could not: centre ratio
  0.717–1.948 in 11/12 cases (one 4.787), $\hat a\in[1.002,1.248]$,
  oracle ratio 1.008 — the best centre result so far. Binning was
  indeed the bottleneck on natural, as Report 36 diagnosed.
- **Lineart: both arms FAIL clauses (2) and (4)** (6/12 vs $\ge9$;
  mean and oracle ratio pass). The failure is exact and structural:
  centre ratio **0.000 in all 6 cases with $s_{\text{true}}\le1.0$**
  (MLE at the grid floor, both arms identical errors), while at
  $s_{\text{true}}\ge1.3$ the centre is 0.402–0.974 and every such
  case is within factor 4. $\hat a$ in the floored cases is
  0.508–0.843 (arm a): the fitted signal scale drops well below the
  prior $q$, i.e. the lineart spectrum is not in the $a q + d_c$
  family and the intercept is absorbed into the scale deficit.
  Mode-set choice is irrelevant (a≈b everywhere) — this is model
  misspecification, not weighting or binning.
- **Mirror image with M28 (Report 27).** The spatial MAD-Laplacian
  centre was accurate on lineart ($\hat\sigma$ 0.048–0.074) and
  biased 4–7× high on natural at low $s$; the spectral Whittle
  centre is accurate on natural and floors to zero on lineart at
  $s\le1.0$. Each information source fails exactly where the other
  works. Neither $\min$ nor $\max$ of the two centres can work
  (min keeps the floor, max keeps the MAD inflation); a *selector*
  is needed, and M38 supplies two candidate signals that are
  observable without knowing the class: the MLE hitting the grid
  boundary, and $\hat a$ falling below 1.
- **Labels:** M38a, M38b **DISPROVEN as specified** (fail lineart);
  spectral-only centre estimation **DISPROVEN** as a family at these
  bars; per-mode likelihood centre on natural **PROVEN** at these
  bars (11–12/12, ratio 1.008). Novelty: **UNVERIFIED**, not
  claimed — Whittle likelihood, MAD-Laplacian and the hedge are all
  classical; any novelty would have to live in the selector/hedge
  combination and survive the formula-level prior-art audit, still
  owed.

## M39 (this push): selector between spectral and spatial centre

Same isolated frame ($s_{\text{true}}$, $c$ as in M33–M38; realistic
$s,c$ estimation remains the gate after a pass). Spectral centre
$\hat d_{\text{spec}}$ = M38 arm (a) exactly. Spatial centre
$\hat d_{\text{mad}} = n^2\hat\sigma_{\text{MAD}}^2$ with the M28
MAD-Laplacian hat. Two arms, selectors fixed before results:

- **Arm (a) boundary selector:** $\hat d_c=\hat d_{\text{mad}}$ iff
  the spectral MLE sits at the lower grid boundary
  (exponent $\le-5.9$ relative to median $q$), else
  $\hat d_{\text{spec}}$. Rationale: a boundary MLE is the
  likelihood itself reporting that no spectral noise floor is
  identifiable under the fitted family — precisely the floored
  lineart cases — so the information source must change there and
  only there.
- **Arm (b) $\hat a$ selector:** $\hat d_c=\hat d_{\text{mad}}$ iff
  $\hat a<0.90$ (fitted signal scale ≥10% below prior $q$:
  spectral family misspecified), else $\hat d_{\text{spec}}$. This
  fires earlier than the boundary (all 6 floored M38 cases had
  $\hat a\le0.843$; no natural M38 case had $\hat a<1.002$), at the
  risk of firing on healthy cases in fresh data.

Hedge $r=4$ unchanged. Pre-registered, 24 fresh cases (seeds 73–75,
$s_{\text{true}}\in\{0.8,1.0,1.3,1.5\}$, both classes,
$\sigma_{\text{true}}=0.05$). Competitors unchanged: global under
(0.005), over (0.5), oracle (0.05). Selector firings, both centre
ratios, $\hat a$ and grid exponent logged per case.

Pass per arm per class, same bars as M35–M38: (1) mean err < mean
err_under **and** < mean err_over; (2) wins-or-ties vs best global
$\ge9/12$; (3) ratio to oracle $\le1.10$; (4) centre ratio within
factor 4 in variance in $\ge9/12$ cases. Fail in either class ⇒
that arm **DISPROVEN** as specified; no selector-threshold retuning
on these cases. If an arm passes both classes, next is the realistic
version ($s$ and $c$ estimated without true $\sigma$) plus the
$t=1$-rule/selector formula-level prior-art audit. If both arms
fail, the selector idea joins the DISPROVEN list and the next step
must rethink the centre problem itself (e.g. a joint
spatial+spectral likelihood), not another selector.
