# OFCDR Stage 4 — Report 36: M37 Shape Fit FAILED Both Arms (beta_hat at Grid Extremes, Centre Floored or 11–25×); M38 Per-Mode Likelihood Centre Pre-Registered

**CI run:** 53236208860 (commit 3184ebd, **GREEN**, 26m1s). M37 judged
on its 24 fresh cases per Report 35 (seeds 67–69,
$s_{\text{true}}\in\{0.8,1.0,1.3,1.5\}$, both classes,
$\sigma_{\text{true}}=0.05$). Arms on lowest-5 $q$-decile bin means:
(a) power $\bar p = a\bar q^{\beta}+\hat d_c$, $\beta$ on a fixed
grid; (b) quadratic $\bar p = a\bar q + b\bar q^2+\hat d_c$;
$r=4$ hedge unchanged.

## M37 verdict (numbers from CI log)

`M37-shapefit natural err_a mean err_a=34.343 err_under=38.538 err_over=43.076 err_oracle=33.414 ratio_oracle=1.028 wins_or_ties=6/12 centre_within_4x=6/12`

`M37-shapefit natural err_b mean err_b=34.030 err_under=38.538 err_over=43.076 err_oracle=33.414 ratio_oracle=1.018 wins_or_ties=7/12 centre_within_4x=9/12`

`M37-shapefit lineart err_a mean err_a=27.623 err_under=33.939 err_over=33.654 err_oracle=26.443 ratio_oracle=1.045 wins_or_ties=5/12 centre_within_4x=5/12`

`M37-shapefit lineart err_b mean err_b=27.796 err_under=33.939 err_over=33.654 err_oracle=26.443 ratio_oracle=1.051 wins_or_ties=9/12 centre_within_4x=6/12`

- **Both arms DISPROVEN as specified** (fail clause (2) and/or (4) in
  at least one class; means and oracle ratios passed everywhere).
  No $\beta$-grid/bin retuning on these cases.
- **$\hat\beta$ is not a shape estimate.** It sits at grid extremes:
  $\beta=0.5$ in 4/12 natural cases, $\beta=2.0$ in 6/12 lineart
  cases — exactly the 6 lineart cases with $s_{\text{true}}\le1.0$,
  where the power intercept still floors at $10^{-12}$
  (centre ratio 0.000). Five bin means cannot identify a shape
  exponent plus scale plus intercept; the extra parameter absorbs
  bin-mean noise and the intercept pays for it.
- **Quadratic fails in the opposite direction:** lineart
  $s_{\text{true}}=0.8$ centre ratios 14.0/11.5/24.7 (intercept
  explodes), while other cases floor. Sign of $\hat b$ flips across
  seeds at fixed $s_{\text{true}}$. Complementary failures:
  natural-quad centre 9/12 but wins 7/12; lineart-quad wins 9/12
  but centre 6/12.
- **Diagnosis (Report 35 fork, now decided):** bin-mean OLS is the
  bottleneck, not the linear-vs-shape question. Bin means are
  heteroscedastic — $\mathrm{Var}(\bar p_{\text{bin}})\propto
  \overline{(aq+d)^2}/k$ for $k$ modes per bin — yet OLS weights
  the 5 bins equally, and the intercept is an extrapolation to
  $q=0$ whose variance the shape parameters inflate further.
  M36b (linear, low-5) remains the best bin-mean variant
  (natural 12/12, ratio 1.009) and it too failed lineart.
- **Labels:** M37a, M37b **DISPROVEN**; bin-mean centre estimation
  as a family **DISPROVEN** at these bars. Novelty: **UNVERIFIED**,
  not claimed — spectrum fitting and the hedge are classical; the
  $t=1$-rule formula-level prior-art audit is still owed before any
  novelty language.

## M38 (this push): per-mode likelihood centre, no binning

Same isolated frame ($s_{\text{true}}$, $c$ as in M33–M37;
realistic $s,c$ estimation remains the next gate after a pass).
Model per mode $i$ (DC excluded):
$p_i=|Y_i|^2$, $\mathrm{Var}=a q_i+\hat d_c$, exponential
(complex-Gaussian/Whittle) NLL
$\sum_i \log(a q_i+\hat d_c)+p_i/(a q_i+\hat d_c)$, minimised over
$a>0$, $\hat d_c>0$ by a fixed log-grid in $\hat d_c$ (relative to
median $q$, $10^{-6}$–$10^{2}$, then 0.01-dex refinement) with
$a$ profiled by golden section on $\log_{10}a\in[-2,2]$. Hedge
$r=4$ unchanged. Two arms isolate binning from mode-set choice:

- **Arm (a) all modes** (DC excluded): correct likelihood weighting
  of high-$q$ modes, where all-bin OLS (M36a) was destroyed by
  leverage. If (a) fails while (b) passes, high-$q$ model
  misspecification (lineart spectrum $\ne$ fitted family) is the
  bottleneck, not weighting.
- **Arm (b) lowest-half $q$ modes:** the same mode set the low-5
  decile bins summarised, but per-mode. (b) vs M36b/M37 on fresh
  cases is the clean binning-vs-likelihood comparison.

Pre-registered, fixed before results, 24 fresh cases (seeds 70–72,
$s_{\text{true}}\in\{0.8,1.0,1.3,1.5\}$, both classes,
$\sigma_{\text{true}}=0.05$). Competitors unchanged: global under
(0.005), over (0.5), oracle (0.05). $\hat a$ logged per case.

Pass per arm per class, same bars as M35–M37: (1) mean err < mean
err_under **and** < mean err_over; (2) wins-or-ties vs best global
$\ge9/12$; (3) ratio to oracle $\le1.10$; (4) centre ratio within
factor 4 in variance in $\ge9/12$ cases. Fail in either class ⇒
that arm **DISPROVEN** as specified; no grid/mode-set retuning on
these cases. If an arm passes both classes, next is the realistic
version ($s$ and $c$ estimated without true $\sigma$) plus the
$t=1$-rule formula-level prior-art audit — Whittle likelihood is
classical, so any novelty would have to live in the hedge rule
itself and survive that audit. If both arms fail, spectral centre
estimation under this model family is exhausted at these bars and
the next step must change the information source (e.g. spatial
noise estimation), not the spectral estimator.
