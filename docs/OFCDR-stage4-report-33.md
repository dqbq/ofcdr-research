# OFCDR Stage 4 — Report 33: M34 r=4 Hedge PASSED Both Classes (12/12, ratio 1.010); 10×-Wrong Centre FAILED (0/12); M35 Centre-Free Tail Estimator Pre-Registered

**CI run:** 53226169255 (commit 4f9e306, **GREEN**, 46m18s). M34 judged
on its 24 fresh cases per Report 32 (seeds 58–60,
$s_{\text{true}}\in\{0.8,1.0,1.3,1.5\}$, both classes,
$\sigma_{\text{true}}=0.05$). Arms: (a) $r=4$, centre
$\sigma_0=0.05$; (b) $r=100$, centre $0.005$ (10× under);
(c) $r=100$, centre $0.5$ (10× over); $t=q/d_0$ from the nominal
centre, $\hat d=d_0/r$ if $t>1$ else $r d_0$.

## M34 verdict (numbers from CI log)

`M34-hedge natural err_a mean err_a=33.746 err_under=38.118
err_over=43.396 err_oracle=33.401 ratio_oracle=1.010
wins_or_ties_vs_best_global=12/12`

`M34-hedge lineart err_a mean err_a=24.021 err_under=31.347
err_over=31.114 err_oracle=23.782 ratio_oracle=1.010
wins_or_ties_vs_best_global=12/12`

`M34-hedge natural err_b mean=39.446 ratio_oracle=1.181 wins_or_ties=0/12`
`M34-hedge natural err_c mean=46.633 ratio_oracle=1.396 wins_or_ties=0/12`
`M34-hedge lineart err_b mean=33.142 ratio_oracle=1.394 wins_or_ties=0/12`
`M34-hedge lineart err_c mean=34.313 ratio_oracle=1.443 wins_or_ties=0/12`

- **Arm (a) PASSED all clauses, both classes:** mean below both
  global extremes (natural 33.746 < 38.118, 43.396; lineart
  24.021 < 31.347, 31.114), wins-or-ties 12/12 + 12/12 (bar ≥9/12),
  ratio to oracle 1.010 / 1.010 (bar ≤1.05). The gentler dose
  $r=4$ in variance is adopted over $r=100$: it keeps the M33
  advantage (−11.5% / −22.8% vs best global mean) and lands within
  1.0% of the oracle-$\sigma$ estimator in both classes.
- **Arms (b)/(c) FAILED every clause, both classes:** 0/12
  wins-or-ties everywhere, ratios 1.181–1.443 (bar ≤1.10), means
  above the best global extreme in all four class/arm cells.
  **Diagnosis, PROVEN by construction:** a 10×-wrong centre shifts
  $t=q/d_0$ by 100× in variance, so nearly every mode falls on one
  side of $t=1$ and the hedge degenerates to a global estimator at
  $d_0/r$ or $r d_0$ — i.e. it *amplifies* the centre error by the
  dose $r$ instead of correcting it (arm b at $s_{\text{true}}=1.5$:
  52.2–59.0 natural vs oracle 35.6–36.8; arm c: 49.9–50.6).
  The hedge as specified is centre-sensitive: **DISPROVEN** for
  10×-wrong nominal centre, exactly the fork Report 32 declared.
- **Labels:** M34a claim "r=4 mode-wise $t=1$ hedge, correct centre,
  beats best global extreme and stays within ~1% of oracle":
  supported 24/24 empirical. M34b/c centre-robustness: **DISPROVEN**.
  Novelty: **UNVERIFIED**, not claimed. Per-mode assumed noise
  variance remains a coloured-noise Wiener filter (classical); any
  claim must rest on the $t=1$ switching rule (Theorem 10) plus
  measured advantage, pending formula-level prior-art audit of that
  rule specifically — still owed, queued after centre-robustness.

## Next (this push): M35 centre-free hedge (tail-estimated centre)

Report 32's declared fork: if (b)/(c) fail while (a) passes, build a
centre-robust variant. M35 removes the nominal centre entirely —
by construction no claimed $\sigma_0$ enters, so the M34b/c failure
mode cannot occur; what is tested is whether the centre can be
estimated from $y$ itself well enough for the $r=4$ hedge.

Principle: in the isolated frame $E|Y|^2 = q + d$ per alias group
($q$ = model signal power, $d=n^2\sigma^2$). On the modes with the
smallest $q$ (selected by relative $q$ only — no $\sigma$ needed),
$\operatorname{mean}(|Y|^2-q)$ is an unbiased centre estimate
$\hat d_c$ if the $q$ model is exact. This is classical noise-floor
estimation, labelled as such; the question is purely whether it is
accurate enough here, where Whittle (M25–M27) and MAD-Laplacian
(M28) $\hat\sigma$ estimators were biased.

Pre-registered, fixed before results, same isolated frame
($s_{\text{true}}$, $c$ as in M33/M34; realistic $s,c$ estimation
is the next gate, not hidden), 24 fresh cases (seeds 61–63,
$s_{\text{true}}\in\{0.8,1.0,1.3,1.5\}$, both classes,
$\sigma_{\text{true}}=0.05$). Arms: **(a)** $\hat d_c$ from the
lowest decile of $q$; **(b)** lowest quartile (more modes, more
$q$-model bias — the trade-off under test). Then the adopted hedge:
$\hat d=\hat d_c/4$ if $q>\hat d_c$ else $4\hat d_c$, $t=1$
theorem-fixed, no nominal centre anywhere. $\hat d_c$ floored at
$10^{-12}$ only against non-positive means; centre ratio
$\hat d_c/d_{\text{true}}$ logged per case. Competitors unchanged:
global under (0.005), over (0.5), oracle (0.05).

Pass per arm per class: (1) mean err < mean err_under **and** <
mean err_over; (2) wins-or-ties vs best global ≥9/12;
(3) ratio to oracle ≤1.10 (centre estimated, bar as M34b/c);
(4) centre ratio within factor 4 in variance ($\sigma$ within 2×)
in ≥9/12 cases. Fail in either class ⇒ that arm **DISPROVEN** as
specified; no tail-fraction or dose retuning on these cases.
If an arm passes both classes, next is the realistic version
($s$ and $c$ estimated without true $\sigma$) plus the $t=1$-rule
formula-level prior-art audit. If both fail, the centre-ratio log
decides whether the $q$ model or the tail statistic is at fault
before any new estimator is proposed.
