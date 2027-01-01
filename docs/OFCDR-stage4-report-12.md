# OFCDR Stage 4 — Report 12: M13 Fails the No-Catastrophe Guard; Fitted-Spectrum Route Closes

**CI run:** 53182682499 (commit dbf1680, GREEN, 2m4s). Same 24 cases.
M13 was the pre-registered gamma-floored posterior mean of Report 11
(Whittle refit constrained to \(\gamma\in[1.0,3.0]\), then the exact
alias-aware posterior mean; no oracle, no cap).

## Verdict (numbers from CI log)

- **M13 < M6 in 13/24, M13 < M7 in 15/24, M13 < M0 in 15/24** —
  identical win counts to M12. Neither pre-registered bar is met:
  rejection needed \(\le12/24\) vs M6, continuation needed
  \(\ge16/24\) vs both M6 and M7.
- **No-catastrophe guard: FAILED.** Lineart mean error M13 49.46
  vs M6 30.18, ratio **1.64** (guard: \(<1.2\)). Per-case mean
  ratio 1.67. By the rule fixed in Report 11, a method that wins
  on one class by exploding on the other does not count as
  advantage regardless of win count, and failure of the guard
  closes the fitted-spectrum route.
- **Natural: 12/12 vs M6 and 12/12 vs M7, unchanged from M12**
  (mean 31.10 vs M6 36.65, ratio 0.849). The floor never bound:
  fitted \(\hat\gamma\) was 1.4–2.6, so M13 = M12 exactly on all
  12 natural cases, as predicted.
- **Lineart: 1/12 vs M6, 3/12 vs M7.** The floor did bind and did
  help — mean error fell from M12's 71.22 to 49.46 — but nowhere
  near parity. In the 9 cases with \(s_{\text{true}}\le1.2\),
  \(\hat\gamma\) sat exactly on the 1.00 floor in 9/9 and
  \(\hat s\) was 1.10–1.60 against \(s_{\text{true}}\) 0.6–1.2:
  the fit still trades an overestimated blur against the flattest
  spectrum the constraint allows. Only the three
  \(s_{\text{true}}=1.4\) cases (\(\hat\gamma\) 1.5–2.0, floor
  inactive) approached parity, exactly as in M12.

## Mechanism (labelled)

- **PROVEN** (from the 24 cases, exact): the gamma floor removes
  only part of the gain explosion. With \(\hat\gamma=1\) the prior
  is still far flatter than the truth on sparse-stroke content,
  and \(\hat s\) remains biased high by +0.35 to +0.55 in the
  floor-bound cases, so the posterior gain
  \(4P_k g_k/\sum_j g_j^2 P_j\) (Report 11) still amplifies
  high-frequency alias modes the observation barely contains.
  Constraining one parameter of a misspecified family moves the
  misspecification to the other parameter; it does not remove it.
- **DISPROVEN**: the Report 11 conjecture that a \(\gamma\ge1\)
  floor "should remove the gain explosion while leaving the
  natural-class fit untouched". The second half held exactly
  (12/12 natural unchanged); the first half is false at floor
  1.0 — lineart error only fell 71.22 → 49.46, still 1.64× M6.
  Raising the floor further would be tuning a classical prior
  against the same 24 cases; that is not pursued.
- **CONJECTURE**: the floor-bound indicator itself is information.
  \(\hat\gamma\) hit the floor in 9/12 lineart and 0/12 natural
  cases, i.e. the unconstrained fit's flatness is an observable
  signal that the stationary-Matérn family does not describe the
  image. Whether that signal can gate between estimators without
  overfitting these 24 cases is untested and would need fresh
  seeds; it is recorded here, not claimed.
- Novelty remains **UNVERIFIED**. M13 is classical empirical Bayes
  with a regularity constraint. No OFCDR-specific claim is made,
  and the formula-level blind-estimation prior-art audit is still
  owed before any novelty language.

## What survives

Report 6 stands (oracle-scaled \(z_7\) direction wins 20/24; scale
is binding). M9, M10, M10b, M11 rejected; M12/M13 are the
strongest natural-class methods yet (12/12, ratio 0.849) and
unusable on lineart. Per Report 11's pre-registered branch, the
fitted-spectrum route now closes: no further prior-family tuning
on these cases. The open OFCDR question is unchanged — whether a
certificate/family-agreement rule adds measurable advantage on top
of the best classical baseline — but the baseline cannot be a
fitted spectrum that explodes on one class.

## Next (this push): M14 \(z_7\) direction-quality audit

Pre-registered spec, fixed before seeing results. Diagnostic only,
not a method; uses ground truth solely to measure direction
quality, as M8o did. Per case, print and aggregate by class:

- \(\rho_7=\cos\angle(x-x_0,\,z_7)\) and
  \(\rho_W=\cos\angle(x-x_0,\,x_6-x_0)\);
- \(\|x-x_0\|\), \(\alpha^*_7\), cap scale applied to \(z_7\);
- the already-logged \(\hat\gamma\) (M13) as the candidate
  observable correlate.

Criteria, fixed now:

- **Direction sound:** mean \(\rho_7\ge0.7\) in both classes.
  Then scale estimation from \(y\) alone is the whole problem,
  and the next step is a scale rule that does not fit a spectrum
  (e.g. certificate-bounded scale search), pre-registered on
  fresh seeds.
- **Direction class-limited:** mean \(\rho_7<0.7\) in either class,
  or a class gap \(>0.2\). Then no scale rule can rescue \(z_7\)
  on that class (oracle error is
  \(\|x-x_0\|\sqrt{1-\rho_7^2}\)), and the next step is a
  direction-construction change, not another estimator.
- Either way, report whether \(\hat\gamma\) floor-hit separates
  the classes on these cases (9/12 vs 0/12 expected from M13),
  as the gate signal for any future hybrid — to be validated on
  fresh seeds before use, never tuned on these 24.
