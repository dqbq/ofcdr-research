# OFCDR Stage 4 — Report 34: M35 Decile Centre PASSED Natural (11/12, ratio 1.010) but FAILED Lineart (centre ≤ 0 in 6/12); M36 Two-Parameter Spectrum Fit Pre-Registered

**CI run:** 53231417704 (commit 07b6a74, **GREEN**, 19m9s). M35 judged
on its 24 fresh cases per Report 33 (seeds 61–63,
$s_{\text{true}}\in\{0.8,1.0,1.3,1.5\}$, both classes,
$\sigma_{\text{true}}=0.05$). Arms: (a) centre $\hat d_c$ = mean
$(|Y|^2-q)$ over lowest-decile-$q$ modes; (b) lowest quartile; then
$r=4$ hedge $\hat d=\hat d_c/4$ if $q>\hat d_c$ else $4\hat d_c$, no
nominal centre anywhere.

## M35 verdict (numbers from CI log)

`M35-centrefree natural err_a mean err_a=33.544 err_under=38.368
err_over=43.280 err_oracle=33.217 ratio_oracle=1.010
wins_or_ties_vs_best_global=11/12 centre_within_4x=9/12`

`M35-centrefree natural err_b mean err_b=33.665 ratio_oracle=1.013
wins_or_ties=8/12 centre_within_4x=9/12`

`M35-centrefree lineart err_a mean err_a=24.291 err_under=31.954
err_over=33.047 err_oracle=23.934 ratio_oracle=1.015
wins_or_ties=6/12 centre_within_4x=6/12`

`M35-centrefree lineart err_b mean err_b=26.206 ratio_oracle=1.095
wins_or_ties=3/12 centre_within_4x=3/12`

- **Arm (a) natural: PASSED all four clauses** (mean below both
  globals, wins 11/12 ≥ 9, ratio 1.010 ≤ 1.10, centre within 4× in
  exactly 9/12). Centre ratio falls with $s_{\text{true}}$:
  4.2–4.9 at $s=0.8$, 1.4–2.3 at $s=1.0$, 0.88–1.11 at $s\ge1.3$ —
  the $q$ model under-predicts tail power at low $s$ for natural.
- **Arm (a) lineart: FAILED clauses (2) and (4)** (wins 6/12,
  centre 6/12), though mean and ratio clauses passed. Cause is exact
  in the log: `centre_ratio_a=0.000` in all 6 cases with
  $s_{\text{true}}\in\{0.8,1.0\}$ — mean$(|Y|^2-q)\le0$ on the tail,
  floored at $10^{-12}$, so the hedge degenerates to (slightly worse
  than) global-under in those cases (e.g. 23.286 vs err_under
  23.280) and wins only the 6 cases at $s\ge1.3$, where centre
  ratios are 0.57–1.17. The $q$ model **over**-predicts tail power
  for lineart at low $s$: opposite sign to natural.
- **Arm (b) quartile: FAILED both classes** on wins (8/12, 3/12);
  lineart centre also floored at $s\le1.3$ (9/12 cases ratio 0.000).
  More tail modes made it worse, as the bias warning predicted.
- **Labels:** M35a as specified (both classes): **DISPROVEN**;
  natural-only claim supported 12/12 empirical. M35b: **DISPROVEN**.
  No tail-fraction/dose retuning on these cases, per pre-registration.
  Novelty: **UNVERIFIED**, not claimed. Tail noise-floor estimation
  and the hedge are classical components; the $t=1$ rule audit is
  still owed.

## Diagnosis → M36 (this push)

Report 33's fork: centre-ratio log decides $q$ model vs tail
statistic. It indicts the $q$ model, specifically its **scale**:
residual sign flips by class and $s$ while, where the centre lands
near truth ($s\ge1.3$ both classes), the hedge performs at
ratio ≈ 1.01–1.02 to oracle. A one-parameter centre
$\hat d_c=\text{mean}(|Y|^2-q)$ assumes $E|Y|^2 = 1\cdot q + d$
exactly; if the true spectrum is $E|Y|^2 = a\,q + d$ with $a\ne1$
(class/$s$-dependent), the tail mean estimates
$d + (a-1)\bar q_{\text{tail}}$, which is $\le0$ when $a<1$ and
$\bar q_{\text{tail}}$ is not negligible — the lineart failure.

M36 therefore fits **both** parameters from $y$ alone: modes binned
into $q$-deciles, bin means $(\bar q_j,\bar p_j)$ with
$\bar p_j=\text{mean}|Y|^2$, ordinary least squares
$\bar p = a\bar q + \hat d_c$; intercept is the centre, slope
$\hat a$ logged per case. This is classical spectrum fitting,
labelled as such — the question is only whether it repairs the
centre enough for the adopted $r=4$ hedge. Arms: **(a)** all 10
decile bins; **(b)** lowest 5 bins only (less high-$q$ leverage,
more local to the tail). Hedge unchanged:
$\hat d=\hat d_c/4$ if $q>\hat d_c$ else $4\hat d_c$,
$\hat d_c$ floored at $10^{-12}$.

Pre-registered, fixed before results, same isolated frame
($s_{\text{true}}$, $c$ as in M33–M35; realistic $s,c$ estimation
remains the next gate), 24 fresh cases (seeds 64–66,
$s_{\text{true}}\in\{0.8,1.0,1.3,1.5\}$, both classes,
$\sigma_{\text{true}}=0.05$). Competitors unchanged: global under
(0.005), over (0.5), oracle (0.05).

Pass per arm per class, same bars as M35: (1) mean err < mean
err_under **and** < mean err_over; (2) wins-or-ties vs best global
≥9/12; (3) ratio to oracle ≤1.10; (4) centre ratio within factor 4
in variance in ≥9/12 cases. Fail in either class ⇒ that arm
**DISPROVEN** as specified. If an arm passes both classes, next is
the realistic version ($s$ and $c$ estimated without true $\sigma$)
plus the $t=1$-rule formula-level prior-art audit. If both fail,
$\hat a$ and centre logs decide whether $q$'s shape (not just scale)
is wrong before any new estimator is proposed.
