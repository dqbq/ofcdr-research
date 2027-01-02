# OFCDR Stage 4 — Report 31: M32 Crossover Prediction PASSED (23/24); M33 Mode-Wise Sigma Hedge Pre-Registered

**CI run:** 53216173449 (commit c5cd068, **GREEN**, 42m36s). M32 judged
on its 24 fresh cases per Report 30 (seeds 52–54,
$s_{\text{true}}\in\{0.75,0.95,1.25,1.45\}$, both classes,
$\sigma_{\text{true}}=0.05$, assumed $\sigma\in\{0.005,0.05,0.5\}$,
$r=100$ in variance both ways).

## M32 verdict (numbers from CI log)

`M32-crossover natural mean err_over=42.103 err_under=36.546
err_oracle=32.764 mean_realised_diff=400.41 pred_sign=+
class_sign_match=True agree=11/12`

`M32-crossover lineart mean err_over=32.722 err_under=31.362
err_oracle=25.033 mean_realised_diff=14.21 pred_sign=+
class_sign_match=True agree=12/12`

`M32-crossover overall sign_agreement=23/24`

- **Clause (1) PASSED:** per-class mean realised
  $\text{err}_{\text{over}}^2-\text{err}_{\text{under}}^2$ has the
  Theorem-10 predicted sign in both classes (natural +400.41,
  lineart +14.21, both predicted +).
- **Clause (2) PASSED:** per-case sign agreement **23/24 ≥ 15/24**.
- **Stronger than the clauses:** the predicted sign flips negative at
  $s_{\text{true}}=1.45$ in both classes (blur kills signal-dominated
  modes, $t=q/d$ drops), and the realised sign flipped with it in
  5/6 of those cases (natural realised −138.83, −486.83, one miss
  +119.72 at seed 52; lineart −980.53, −640.17, −821.78). The
  crossover is not a fixed "overestimating $\sigma$ is worse" rule —
  it moves with $s$ exactly as Theorem 10's $t=1$ boundary says.
- **Labels:** Theorem 10 algebra **PROVEN** (Report 30). Its transfer
  to these non-GP truth classes at $r=100$: **supported, 23/24** —
  empirical, not a proof. Novelty of the $t=1$ crossover statement:
  **UNVERIFIED**, not claimed (Report 30 audit status unchanged).

## Next (this push): M33 mode-wise sigma hedge

Pre-registered, fixed before results. Same isolated frame as M32
(fixed GP member at $s=s_{\text{true}}$, $\gamma=2$, $\hat C=c_{13}$,
$\sigma_{\text{true}}=0.05$, nominal $\sigma_0=0.05$), so the only
variable is the assumed-noise policy. Per alias group, with
$t=q/d$, $q=\hat C\sum_k e^{-s^2|w_k|^2}(1+|w_k|^2)^{-2}$,
$d=32^2\cdot0.05^2$:

$$\hat d(\text{group}) = d/100 \ \text{if } t>1, \qquad
  \hat d(\text{group}) = 100\,d \ \text{if } t\le 1.$$

Rationale (Theorem 10): on signal-dominated modes ($t>1$)
underestimating $\sigma$ is the cheaper error direction; on
noise-dominated modes ($t<1$) overestimating is cheaper. A single
global $\hat\sigma$ must pick one direction for all modes; M33 picks
per mode. Competitors: global under (0.005), global over (0.5),
oracle (0.05). 24 fresh cases (seeds 55–57,
$s_{\text{true}}\in\{0.8,1.0,1.3,1.5\}$, both classes).

Pass, per class: (1) mean err33 < mean err_under **and** mean err33
< mean err_over; (2) err33 < best global extreme in ≥9/12 cases;
(3) mean err33 ≤ 1.05× mean err_oracle. Fail in either class ⇒
mode-wise hedge **DISPROVEN** as specified; no threshold retuning
($t=1$ is theorem-fixed, not a knob). Pass both ⇒ next is the
realistic version (nominal $\sigma_0$ estimated, not oracle-centred)
plus a formula-level prior-art audit: per-mode assumed noise
variance is formally a coloured-noise Wiener filter, which is
classical — any claim would have to rest on the $t=1$ switching rule
and measured advantage, and novelty stays **UNVERIFIED** until that
audit is done.
