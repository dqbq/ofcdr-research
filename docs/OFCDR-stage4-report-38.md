# OFCDR Stage 4 — Report 38: M39 Selector PASSED Both Classes (First Both-Class Pass); M40 Realistic Joint Estimation Pre-Registered

**CI run:** 53242854171 (commit aa8047c, **GREEN**). M39 judged on its
24 fresh cases per Report 37 (seeds 73–75,
$s_{\text{true}}\in\{0.8,1.0,1.3,1.5\}$, both classes,
$\sigma_{\text{true}}=0.05$). Arm (a) boundary selector, arm (b)
$\hat a<0.90$ selector, $r=4$ hedge unchanged.

## M39 verdict (numbers from CI log)

`M39-fallback natural err_a mean err_a=34.072 err_under=39.147 err_over=43.127 err_oracle=33.656 ratio_oracle=1.012 wins_or_ties=11/12 centre_within_4x=9/12`

`M39-fallback natural err_b mean err_b=34.145 err_under=39.147 err_over=43.127 err_oracle=33.656 ratio_oracle=1.015 wins_or_ties=11/12 centre_within_4x=9/12`

`M39-fallback lineart err_a mean err_a=25.913 err_under=34.265 err_over=32.153 err_oracle=25.564 ratio_oracle=1.014 wins_or_ties=12/12 centre_within_4x=12/12`

`M39-fallback lineart err_b mean err_b=25.671 err_under=34.265 err_over=32.153 err_oracle=25.564 ratio_oracle=1.004 wins_or_ties=12/12 centre_within_4x=12/12`

- **Both arms PASS all four clauses in both classes.** This is the
  first both-class pass in the M33–M39 centre-estimation line. The
  selector mechanism works exactly as diagnosed in Report 37: arm (a)
  fired in precisely the 6 floored lineart cases ($s\le1.0$,
  exponent $-6.45$) and nowhere else; the MAD centre there had ratio
  1.29–2.01, repairing centre_within_4x from 6/12 (M38) to 12/12.
  Arm (b) additionally fired in all 6 lineart $s\ge1.3$ cases
  ($\hat a$ 0.655–0.802; MAD centre ratio 0.87–1.61 beat the spectral
  0.48–1.10, giving the best lineart ratio 1.004) and once on natural
  ($s=1.5$, $\hat a=0.890$, centre ratio 2.348 vs spectral 1.190 —
  a false firing, but harmless at these bars).
- **Remaining weakness, named:** natural centre_within_4x is exactly
  at the bar (9/12). The 3 misses are all $s_{\text{true}}=0.8$,
  spectral centre ratio 4.95–5.70 (over-estimate), where neither
  selector fires and the MAD ratio (29–31) would be far worse. The
  hedge absorbs this (wins 11/12, ratio 1.012), but the margin is
  thin and entirely hedge-borne at low $s$ on natural.
- **Labels:** M39a, M39b **PROVEN at these bars** in the isolated
  frame ($s_{\text{true}}$, $c$ known). Novelty: **UNVERIFIED**, not
  claimed — Whittle likelihood, MAD-Laplacian, boundary/$\hat a$
  selectors and the $r=4$ hedge are each classical; whether the
  combination is equivalent to a known estimator is exactly what the
  formula-level prior-art audit (still owed) must decide.

## M40 (this push): realistic version — $s$, $\gamma$, $C$, centre all estimated

Report 37's pass-fork: remove the isolated frame. Nothing true is
used: joint Whittle fit over $(s,\gamma,\sigma)$ from $y$ alone —
$s\in\{0.4,0.5,\dots,1.6\}$, $\gamma\in\{1.0,1.25,\dots,3.0\}$
(M13 floor), $\sigma\in\{10^{-3+0.25k}\}_{k=0}^{12}$ (M25 grid),
$C$ profiled by golden section per $(s,\gamma,\sigma)$ exactly as
M11/M25. Reconstruction: GP posterior mean at
$(\hat s,\hat\gamma,\hat C)$ with the $r=4$ hedge around the
selected centre, $q$ computed from the estimated parameters.
Selectors, fixed before results:

- **Arm (a) boundary:** $\hat d_c=\hat d_{\text{mad}}$ iff
  $\hat\sigma$ sits at the lower grid boundary ($k=0$,
  $\hat\sigma=0.001$), else $\hat d_c=n^2\hat\sigma^2$. Direct
  analogue of M39a.
- **Arm (b) low-$\hat\sigma$:** $\hat d_c=\hat d_{\text{mad}}$ iff
  $\hat\sigma<0.02$, else $n^2\hat\sigma^2$. Rationale: M25 showed
  the joint Whittle $\hat\sigma$ collapses toward the floor at low
  $s$ (hats 0.001–0.018) without necessarily hitting the boundary;
  M39b's earlier firing was the better arm on lineart. Risk, stated
  in advance: this may fire on healthy natural low-$s$ cases where
  the MAD centre is 12–31× too high (M39 log) — if so, arm (b) fails
  natural and that is the answer, no threshold retuning.

Competitors unchanged and deliberately strong: oracle-parameter
($s_{\text{true}}$, $\gamma=2$, $c_{13}$) global under (0.005),
over (0.5), oracle (0.05). $\hat s$, $\hat\gamma$, $\hat\sigma$,
selector firings and both centre ratios logged per case.
Pre-registered, 24 fresh cases (seeds 76–78,
$s_{\text{true}}\in\{0.8,1.0,1.3,1.5\}$, both classes,
$\sigma_{\text{true}}=0.05$).

Pass per arm per class, same bars as M35–M39: (1) mean err < mean
err_under **and** < mean err_over; (2) wins-or-ties vs best global
$\ge9/12$; (3) ratio to oracle $\le1.10$; (4) centre ratio within
factor 4 in variance in $\ge9/12$ cases. Fail in either class ⇒ that
arm **DISPROVEN** as specified. If an arm passes both classes, the
estimator is realistic end-to-end and the next step is the
formula-level prior-art audit of the $t=1$ hedge + selector
combination, then a $\sigma_{\text{true}}$-variation sweep. If both
fail, the per-case logs localise whether $\hat s/\hat\gamma$ error or
centre/selector error binds, and that diagnosis — not a retune —
sets the next step.
