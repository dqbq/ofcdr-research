# OFCDR Stage 4 — Report 14: M15 — Family-Agreement Iteration Adds Nothing to Direction; 0.7 Bar Retired

**CI run:** 53185188172 (commit aa363b5, GREEN, 1m59s). Same 24 cases.
M15 was the pre-registered direction-candidate audit of Report 13
(diagnostic only; \(\rho=\cos\angle(x-x_0,d)\) per candidate \(d\)).

## Verdict (numbers from CI log, mean \(\rho\) natural / lineart)

| candidate | natural | lineart | vs \(\rho_7\) (nat / lin) |
|---|---|---|---|
| \(z_7\) (family-agreement) | 0.320 | 0.359 | — |
| Wiener correction \(x_6-x_0\) | 0.301 | 0.338 | −0.019 / −0.021 |
| \(\ker A_0\)-projected Wiener seed | 0.317 | 0.354 | −0.003 / −0.005 |
| TV correction \(x_1-x_0\) | −0.142 | −0.114 | −0.462 / −0.473 |
| projected TV correction | 0.189 | 0.294 | −0.131 / −0.065 |
| \(z_5\) (TV-seeded family-agreement) | 0.194 | 0.292 | −0.126 / −0.067 |
| M13 posterior direction (fitted, diagnostic) | 0.547 | 0.416 | +0.227 / +0.057 |
| fixed-prior GP (\(s=s_0=0.8,\gamma=2\)) | 0.319 | 0.362 | −0.001 / +0.003 |
| oracle GP (\(s=s_{\text{true}},\gamma=1.8\)) | 0.558 | 0.598 | +0.238 / +0.239 |

- **Iteration verdict (pre-registered): iteration contributes
  nothing.** The projected Wiener seed — \(z_7\) before the
  120-iteration family-agreement loop — sits within 0.003 (natural)
  and 0.005 (lineart) of \(\rho_7\), inside the fixed 0.01 band in
  both classes. Per Report 13's branch, the family-agreement
  iteration as implemented must be redesigned or dropped: it
  neither rotates the seed toward the truth nor away from it in
  any material amount. What little \(z_7\) has over the raw Wiener
  correction (+0.019/+0.021) comes from the \(\ker A_0\) projection,
  not from family-response matching.
- **Ceiling verdict (pre-registered): 0.7 bar retired.**
  Oracle-GP mean \(\rho\) on natural is 0.558 \(<0.7\), even with
  \(s_{\text{true}}\) and the true spectral exponent handed to it.
  Future direction bars are set relative to this measured ceiling
  (~0.56 natural / ~0.60 lineart), not 0.7. Against that ceiling,
  \(z_7\) at 0.320/0.359 holds roughly 57%/60% of the attainable
  \(\rho\); real headroom exists, but it is bounded.
- **Direction-candidate verdict:** no *adoptable* non-oracle
  candidate beats \(\rho_7\) by \(\ge0.05\) in both classes. The
  one candidate that clears the numeric bar, M13's fitted-spectrum
  direction (+0.227/+0.057, wins vs \(\rho_7\) in 12/12 natural,
  8/12 lineart), was pre-labelled diagnostic-only with its route
  closed in Report 12 for failing the no-catastrophe guard as a
  reconstruction (lineart mean error 1.64× M6); a good mean
  \(\rho\) coexists with catastrophic scale in that class
  (its \(\rho\) at \(s_{\text{true}}=0.6\) lineart is negative:
  −0.048/−0.206/−0.143). It is recorded, not adopted — reopening
  it would need a fresh-seed guard pass, not these 24 cases.
  Fixed-prior GP is statistically indistinguishable from \(z_7\)
  as a direction (−0.001/+0.003): three different constructions
  (family-agreement, projected Wiener, fixed GP) land on the same
  \(\rho\approx0.32/0.36\). The binding limit is the assumed
  blur/spectrum (\(s_0=0.8\) vs \(s_{\text{true}}\) up to 1.4),
  not the iteration wrapped around it.
- TV-seeded directions are the worst in both classes; \(z_5\)
  inherits that. Direction source matters, iteration does not
  (at current step size / pattern target).

## Mechanism (labelled)

- **PROVEN** (24 cases, exact, against pre-registered criteria):
  (i) family-agreement iteration \(\approx\) identity on direction
  quality (Δ\(\rho\le0.005\) both classes); (ii) oracle-GP ceiling
  0.558 natural \(<0.7\), so the old bar was unattainable in this
  setup; (iii) \(z_7\), projected Wiener seed, and fixed-prior GP
  directions are equivalent within 0.005 mean \(\rho\).
- **DISPROVEN**: that family-response pattern matching, as
  implemented (120 steps, step 0.02, predicted pattern), is a
  direction-improving mechanism. Any future family-agreement
  claim must first beat its own projected seed by a pre-registered
  margin — the ablation M15 just ran is the required control.
- **CONJECTURE**: the \(\rho\) gap to oracle (0.238/0.239) is
  mostly \(s\)-mismatch, since oracle and fixed GP differ only in
  \((s,\gamma)\). If so, a direction that hedges over \(s\) instead
  of committing to \(s_0\) — or to a fitted \(\hat s\) (M9–M13 all
  failed that way) — could recover part of the gap without an
  estimator. M16 tests the simplest hedge: uniform ensemble over
  the family grid. This is classical model averaging, not an
  OFCDR novelty claim.
- Novelty remains **UNVERIFIED**. Nothing in M15 is OFCDR-specific;
  the formula-level prior-art audit is still owed before any
  novelty language, and no measurable advantage over classical
  baselines has been shown by any OFCDR-specific component
  (certificate cap and family-agreement both now have null/negative
  ablations; what wins, M12/M13 on natural, is classical
  empirical Bayes).

## Next (this push): M16 \(s\)-ensemble GP direction/reconstruction

Pre-registered spec, fixed before seeing results. Same 24 cases.
M16: \(x_{16}=\frac{1}{11}\sum_{s\in\{0.5,0.6,\dots,1.5\}}
\text{posterior-mean}(y;\,s,\gamma=2,C=\hat C_{13})\) — the exact
alias-aware GP posterior of M12 averaged uniformly over the family
grid (same grid as `FAMILY_S`), no \(s\) fitting, no cap. \(\hat C_{13}\)
is reused only as the overall spectral level (as in M15's fixed/oracle
GP), so M16 vs fixed-GP isolates \(s\)-hedging alone. Report per case:
error vs M6/M7/fixed-GP error, and \(\rho_{16}\); aggregate by class:
mean error, wins vs M6, mean \(\rho\).

Criteria, fixed now:

- **Direction:** mean \(\rho_{16}\ge\rho_7+0.05\) in both classes
  (i.e. \(\ge0.370\) natural, \(\ge0.409\) lineart) = hedging
  recovers a material share of the oracle gap; \(\le\rho_7+0.01\)
  in either class = uniform hedging is not the mechanism.
- **Reconstruction guard:** lineart mean error \(\le1.10\times\)
  M6 lineart mean (no-catastrophe, same guard M13 failed) and
  natural wins vs M6 \(\ge9/12\). Both must hold for M16 to become
  the new base; direction-only success without the guard is
  recorded, not adopted.
- **Certificate follow-up gate:** only if M16 passes both bars
  does the next step test the certificate cap on top of \(x_{16}\)
  (M6c-style ablation); otherwise the cap question stays closed
  and direction construction is redesigned first.
