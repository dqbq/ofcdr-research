# OFCDR Stage 4 — Report 35: M36 Low-5 Fit PASSED Natural (12/12, ratio 1.009) but FAILED Lineart (5/12); M37 Shape-Corrected Centre Pre-Registered

**CI run:** 53233640190 (commit 98406b7, **GREEN**, 21m5s). M36 judged
on its 24 fresh cases per Report 34 (seeds 64–66,
$s_{\text{true}}\in\{0.8,1.0,1.3,1.5\}$, both classes,
$\sigma_{\text{true}}=0.05$). Arms: two-parameter OLS
$\bar p = a\bar q + \hat d_c$ on $q$-decile bin means, (a) all 10
bins, (b) lowest 5 bins; intercept is the centre, $r=4$ hedge
unchanged.

## M36 verdict (numbers from CI log)

`M36-specfit natural err_a mean err_a=38.902 err_under=38.564 err_over=43.326 err_oracle=33.778 ratio_oracle=1.152 wins_or_ties=4/12 centre_within_4x=3/12`

`M36-specfit natural err_b mean err_b=34.087 err_under=38.564 err_over=43.326 err_oracle=33.778 ratio_oracle=1.009 wins_or_ties=12/12 centre_within_4x=11/12`

`M36-specfit lineart err_a mean err_a=36.117 err_under=31.928 err_over=32.525 err_oracle=24.765 ratio_oracle=1.458 wins_or_ties=0/12 centre_within_4x=0/12`

`M36-specfit lineart err_b mean err_b=25.809 err_under=31.928 err_over=32.525 err_oracle=24.765 ratio_oracle=1.042 wins_or_ties=5/12 centre_within_4x=5/12`

- **Arm (a) all bins: DISPROVEN both classes.** High-$q$ leverage
  destroys the intercept (natural centre ratios up to 24.3, lineart
  floored at $10^{-12}$ in 12/12). No all-bin variant will be retried.
- **Arm (b) lowest 5: natural PASSED all four clauses** (12/12 wins,
  ratio 1.009, centre 11/12) — the strongest centre estimator so far
  on natural. **Lineart FAILED clauses (2) and (4)** (5/12, 5/12),
  though mean and ratio passed. The failure is exactly localised:
  centre ratio $=0.000$ (intercept $\le0$, floored) in all 6 cases
  with $s_{\text{true}}\in\{0.8,1.0\}$, and healthy (0.51–1.45) in
  5 of 6 cases at $s_{\text{true}}\ge1.3$.
- **Labels:** M36a **DISPROVEN**; M36b as a both-class claim
  **DISPROVEN**, natural-only supported 12/12 empirical. Novelty:
  **UNVERIFIED**, not claimed — spectrum fitting and the hedge are
  classical components; the $t=1$-rule formula-level prior-art audit
  is still owed before any novelty language.

## Diagnosis → M37 (this push)

Report 34's fork: $\hat a$ and centre logs decide scale vs shape.
They indict **shape**: $\hat a_b$ is systematically $\ne1$ (natural
0.87–1.53; lineart 1.04–1.39 at $s\le1.0$ where the intercept still
goes $\le0$, 0.47–1.04 at $s\ge1.3$ where it does not). A scale-only
correction $E|Y|^2 = a q + d$ cannot produce a positive intercept
where the true $p(q)$ curve is convex over the fitted range — the
secant extrapolation to $q=0$ lands below zero. That is the lineart
low-$s$ failure, and it is a statement about the shape of $p(q)$,
not its scale.

M37 therefore fits shape on the same lowest-5 decile bin means,
two classical arms, hedge unchanged
($\hat d=\hat d_c/4$ if $q>\hat d_c$ else $4\hat d_c$, floored
$10^{-12}$):

- **Arm (a) power:** $\bar p = a\bar q^{\beta} + \hat d_c$,
  $\beta\in\{0.5,0.75,1,1.25,1.5,2\}$ fixed grid, OLS per $\beta$
  with $a\ge0$, minimum SSE wins; $\hat\beta$ logged per case.
  $\beta=1$ nests M36b, so arm (a) can only improve bin fit — the
  question is whether the intercept, not the fit, improves.
- **Arm (b) quadratic:** $\bar p = a\bar q + b\bar q^2 + \hat d_c$
  by least squares; $b$ logged. A Taylor shape correction, no
  exponent search.

Pre-registered, fixed before results, same isolated frame
($s_{\text{true}}$, $c$ as in M33–M36; realistic $s,c$ estimation
remains the next gate), 24 fresh cases (seeds 67–69,
$s_{\text{true}}\in\{0.8,1.0,1.3,1.5\}$, both classes,
$\sigma_{\text{true}}=0.05$). Competitors unchanged: global under
(0.005), over (0.5), oracle (0.05).

Pass per arm per class, same bars as M35/M36: (1) mean err < mean
err_under **and** < mean err_over; (2) wins-or-ties vs best global
$\ge9/12$; (3) ratio to oracle $\le1.10$; (4) centre ratio within
factor 4 in variance in $\ge9/12$ cases. Fail in either class ⇒ that
arm **DISPROVEN** as specified; no grid/bin retuning on these cases.
If an arm passes both classes, next is the realistic version ($s$
and $c$ estimated without true $\sigma$) plus the $t=1$-rule
formula-level prior-art audit. If both fail, $\hat\beta$/$b$ logs
decide whether bin-mean fitting itself (vs per-mode likelihood) is
the bottleneck before any new estimator is proposed.
