# OFCDR Stage 4 — Report 32: M33 Mode-Wise Hedge — Literal Clause (2) FAILED on Ties; Mechanism Won Every Non-Degenerate Case; M34 Dose + Centre-Misspecification Pre-Registered

**CI run:** 53221070452 (commit 3d5885c, **GREEN**). M33 judged on its
24 fresh cases per Report 31 (seeds 55–57,
$s_{\text{true}}\in\{0.8,1.0,1.3,1.5\}$, both classes,
$\sigma_{\text{true}}=0.05$, hedge $\hat d=d/100$ if $t=q/d>1$ else
$100d$, $t=1$ theorem-fixed).

## M33 verdict (numbers from CI log)

`M33-modewise natural mean err33=34.687 err_under=38.642
err_over=44.158 err_oracle=33.995 ratio_oracle=1.020
wins_vs_best_global=7/12`

`M33-modewise lineart mean err33=25.705 err_under=32.945
err_over=33.189 err_oracle=25.274 ratio_oracle=1.017
wins_vs_best_global=6/12`

- **Clause (1) PASSED both classes:** mean err33 below both global
  extremes (natural 34.687 < 38.642, 44.158; lineart 25.705 <
  32.945, 33.189). Margin vs best global: natural −10.2%, lineart
  −22.0%.
- **Clause (2) FAILED as written:** strict wins 7/12 and 6/12, bar
  ≥9/12. **Diagnosis, PROVEN by construction:** every non-win is an
  exact tie. Where $\text{frac}_{t>1}=1.000$ (natural $s=0.8$ all
  seeds; lineart $s=0.8,1.0$ all seeds) the hedge *is* the global
  under-estimator, identically — err33 = err_under to all printed
  digits (e.g. 32.301 = 32.301). A tie against itself cannot be a
  strict win; the clause as pre-registered did not account for the
  degenerate regime. This is a specification defect in the clause,
  recorded as a literal FAIL — not retuned after the fact.
- **Clause (3) PASSED both classes:** ratio to oracle 1.020 / 1.017
  ≤ 1.05. The hedge recovers to within ~2% of the oracle-$\sigma$
  estimator while beating the best global extreme by 10–22% in mean.
- **Where the hedge actually differs from both globals**
  ($s_{\text{true}}\ge1.3$, 6 cases/class, plus natural $s=1.0$
  seed 57): err33 beat the best global extreme in **13/13** cases,
  with the largest gains exactly where Theorem 10 says a global
  $\hat\sigma$ must lose one way or the other (natural $s=1.5$:
  38.1–38.9 vs best global 47.9–49.6; lineart $s=1.5$: 27.0–28.3 vs
  36.8–39.8).
- **Labels:** literal M33 pass/fail = **FAILED clause (2)**. Claim
  "mode-wise $t=1$ hedge beats best global extreme wherever it is
  non-degenerate, and ties it where degenerate": supported 24/24
  (13 wins + 11 exact ties, 0 losses), empirical. Novelty:
  **UNVERIFIED**, not claimed. Per-mode assumed noise variance is
  formally a coloured-noise Wiener filter (classical); any claim
  must rest on the $t=1$ switching rule derived from Theorem 10 plus
  measured advantage, pending formula-level prior-art audit of that
  rule specifically.

## Next (this push): M34 dose + centre misspecification

Two open risks before any realistic version: (i) $r=100$ in variance
is extreme — is a gentler hedge ($r=4$) as good or better, and
closer to oracle? (ii) M33 centred the hedge at the true
$\sigma_0=0.05$. If the nominal centre is wrong by 10×, $t$ computed
from the nominal $d_0$ shifts too, and the hedge could amplify the
centre error instead of correcting it. M34 tests both, pre-registered
fixed before results, same isolated frame, 24 fresh cases (seeds
58–60, $s_{\text{true}}\in\{0.8,1.0,1.3,1.5\}$, both classes).
Arms: **(a)** $r=4$, centre $\sigma_0=0.05$; **(b)** $r=100$, centre
$\sigma_0=0.005$ (10× under); **(c)** $r=100$, centre
$\sigma_0=0.5$ (10× over). In all arms $t=q/d_0$ with nominal
$d_0=n^2\sigma_0^2$, $\hat d=d_0/r$ if $t>1$ else $r\,d_0$.
Competitors unchanged: global under (0.005), over (0.5), oracle
(0.05). Tie handling declared in advance this time: wins-or-ties
($\le$ best global $+10^{-9}$).

Pass per arm per class: (1) mean err < mean err_under **and** <
mean err_over; (2) wins-or-ties vs best global ≥9/12; (3) ratio to
oracle ≤1.05 for arm (a), ≤1.10 for arms (b)/(c) (centre wrong, bar
looser, declared now). Fail in either class ⇒ that arm **DISPROVEN**
as specified; no threshold retuning ($t=1$ theorem-fixed). If (b)/(c)
fail while (a) passes, the hedge is centre-sensitive and the next
step is a centre-robust variant (e.g. $t$ from a $\sigma$-free
statistic, or bounded $\hat d$ range) — designed after seeing which
way it breaks, pre-registered before its own test. If all pass, next
is the realistic version ($\sigma_0$ estimated, $s$ estimated) plus
the $t=1$-rule prior-art audit.
