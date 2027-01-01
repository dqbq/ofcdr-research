# OFCDR Stage 4 — Report 28: M29 $\sigma$ NOT Point-Identifiable (Coverage 6/24); M30 Robust Interval Ensemble Pre-Registered

**CI run:** 53206549418 (commit 4232ff0, GREEN, 17m13s). M29 judged
on its 24 fresh cases per Report 27 (seeds 43–45,
$s_{\text{true}}\in\{0.8,1.0,1.3,1.5\}$, both classes,
$\sigma_{\text{true}}=0.05$): Whittle profile
$\operatorname{NLL}(\sigma)=\min_{s,\gamma,C}\sum_k[\log
\operatorname{var}_k+P_k/\operatorname{var}_k]$, likelihood-ratio
set $\{\sigma:\operatorname{NLL}(\sigma)-\operatorname{NLL}_{\min}
\le1.92\}$.

## Verdict (numbers from CI log)

`M29-identifiability covers 6/24 median_width 1.00x
max_width 177.83x excl0.5 24/24 excl0.005 14/24
bracket_covers 11/24`

| class | coverage of 0.05 | median width | 0.5 excluded | hat bracket covers |
|---|---|---|---|---|
| natural | 6/12 | 28.62× | 12/12 | 3/12 |
| lineart | 0/12 | 1.00× | 12/12 | 8/12 |

Pre-registered decision (Report 27): coverage $\ge20/24$ **and**
median width $\le4$ **and** 0.5 excluded $\ge18/24$ ⇒ identifiable.
Coverage **6/24 FAILED**; the other two clauses passed. Therefore,
as fixed in advance: **$\sigma$ is NOT point-identifiable from $y$
under this model class**, and the estimator-swap line is closed
permanently. No third point estimator.

- **Diagnosis — confident and wrong, not merely uncertain.** The
  profile is usually *sharply* peaked (median width 1.00×, i.e. a
  single grid point) but at the wrong $\sigma$: lineart MLEs sit at
  0.001–0.056 with 0/12 coverage; natural at
  $s_{\text{true}}\ge1.3$ collapses to the single point 0.05623
  (0/6 coverage there), while natural at low $s_{\text{true}}$ has
  honestly wide intervals (56–178×) that do cover (6/6). This is
  model misspecification, not sampling noise: the spectral family
  does not contain the truth, so the Whittle profile concentrates
  on a pseudo-true $\sigma\neq\sigma_{\text{true}}$ and the
  $\chi^2_1$ calibration of the 1.92 threshold does not hold.
- **What the profile does know:** 0.5 is excluded in 24/24 — gross
  over-claims are detectable; 0.005 is excluded in only 14/24.
  The two oppositely-biased hats bracket 0.05 in only 11/24, so
  the bracket idea is **DISPROVEN** as a policy basis too.
- **DISPROVEN**: point identification of $\sigma$ by Whittle
  profile, MAD-Laplacian, and hat-bracketing, all as specified.
- **UNVERIFIED / novelty**: unchanged. All components classical;
  combination unaudited at formula level; no novelty claimed.
  Formula-level prior-art equivalence audit remains queued after
  the $\sigma$ policy closes.

## Next (this push): M30 robust $\sigma$-interval ensemble

Per Report 27's fork, the policy must be robust over a $\sigma$
interval instead of estimating $\sigma$. Pre-registered spec, fixed
before seeing results. No estimation at all: output is the uniform
average of the M19b reconstruction over the log-spaced grid
$\sigma\in\{0.005,\,0.05,\,0.5\}$ — endpoints are exactly the two
wrong-claim regimes already tested (M23 underestimate, M24
overestimate), centre is the true regime. Rationale: averaging
reconstructions over the nuisance interval is the Bayes/minimax-
regret move when the likelihood cannot localise the nuisance;
each member is a full M19b run at that assumed $\sigma$ on the
identical case (same seed ⇒ identical truth and noise).

24 fresh cases (seeds 46–48, $s_{\text{true}}\in
\{0.75,0.95,1.25,1.45\}$, both classes,
$\sigma_{\text{true}}=0.05$). Clauses fixed in advance, per class:

1. mean err30 $\le1.05\times$ mean err of M19b at oracle
   $\sigma=0.05$ (robustness cost small);
2. mean err30 $<$ mean err of M19b at claimed-wrong $\sigma=0.5$
   (repair of the wrong claim without knowing it is wrong);
3. do-no-harm: lineart err30 $<$ err$_{M6}$ in $\ge9/12$;
   natural mean err30 $\le1.02\times$ mean err$_{M17}$ at oracle
   $\sigma$.

Pass ⇒ adopt interval-ensemble as the $\sigma$ policy and move to
the formula-level prior-art audit. Fail ⇒ the interval average is
too blunt; next fork is worst-case (minimax-regret) member
selection over the same interval, still with no estimation.
