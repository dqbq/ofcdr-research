# OFCDR Stage 4 — Report 29: M30 Uniform Interval Ensemble FAILED Natural Clauses; M31 Minimax-Regret Weights Pre-Registered

**CI run:** 53208855737 (commit 455cc25, GREEN, 31m46s). M30 judged
on its 24 fresh cases per Report 28 (seeds 46–48,
$s_{\text{true}}\in\{0.75,0.95,1.25,1.45\}$, both classes,
$\sigma_{\text{true}}=0.05$): output = uniform average of M19b over
assumed $\sigma\in\{0.005,\,0.05,\,0.5\}$, no $\sigma$ estimation.

## Verdict (numbers from CI log)

`M30-interval natural mean err30=35.457 oracle=33.383
ratio_oracle=1.062 wrong0.5=43.304 low0.005=34.296 M6=36.779
M17oracle=33.383 err30<M6 in 9/12 err30<wrong in 12/12`

`M30-interval lineart mean err30=26.040 oracle=25.684
ratio_oracle=1.014 wrong0.5=33.482 low0.005=27.573 M6=28.875
M17oracle=27.136 err30<M6 in 12/12 err30<wrong in 12/12`

Pre-registered clauses (Report 28), per class: (1) mean err30
$\le1.05\times$ oracle; (2) mean err30 $<$ wrong-0.5 mean;
(3) lineart err30 $<$ M6 in $\ge9/12$, natural mean err30
$\le1.02\times$ M17-oracle mean.

- **Lineart: PASSED all clauses** (ratio 1.014, 26.040 $<$ 33.482,
  12/12 vs M6 — it even beats M17-oracle 27.136).
- **Natural: FAILED clause (1)** (ratio 1.062 $>$ 1.05) **and
  clause (3)** (35.457 $>$ $1.02\times33.383=34.051$). Clause (2)
  passed (35.457 $<$ 43.304, 12/12): the average does repair the
  wrong claim, but at too high a robustness cost on natural images.
- **Diagnosis:** the uniform weight gives the badly-wrong
  $\sigma=0.5$ member (natural mean err 43.304) a full third of the
  output. Natural low-$\sigma$ member alone (34.296) and oracle
  (33.383) both beat the average (35.457) — averaging with a distant
  member hurts more than the interval insurance pays on this class.
  Lineart members are closer together, so the same average is cheap
  insurance there.
- **DISPROVEN**: uniform $\sigma$-interval averaging as the
  $\sigma$ policy (as specified). Not adopted.
- **UNVERIFIED / novelty**: unchanged. All components classical;
  combination unaudited at formula level; no novelty claimed.

## Next (this push): M31 minimax-regret interval weights

Report 28's pre-fixed fail-fork: worst-case (minimax-regret)
selection over the same interval, still with no estimation.
Formalised as weights, not a single member, so M30 stays a special
case: with members $x_a$ = M19b at assumed
$\sigma_a\in\{0.005,\,0.05,\,0.5\}$,

$$w^*=\arg\min_{w\in\Delta}\ \max_b\ \Big\|\sum_a w_a x_a-x_b\Big\|^2,$$

$\Delta$ the probability simplex (grid step 0.05, deterministic).
The regret term is the excess squared error against scenario $b$'s
own reconstruction; weights come from member geometry alone, never
from truth and never from a $\sigma$ estimate. **PROVEN** (trivial,
finite grid): uniform $w$ is feasible, so M31 worst-case regret
$\le$ M30's. Whether that geometry-only down-weighting of the
distant member fixes the natural clauses is **CONJECTURE** until CI
judges it.

24 fresh cases (seeds 49–51, $s_{\text{true}}\in
\{0.7,0.9,1.2,1.4\}$, both classes, $\sigma_{\text{true}}=0.05$).
Same clauses as M30, per class: (1) mean err31 $\le1.05\times$
oracle; (2) mean err31 $<$ wrong-0.5 mean; (3) lineart err31 $<$
M6 in $\ge9/12$, natural mean err31 $\le1.02\times$ M17-oracle.

Pass both classes ⇒ adopt minimax-regret weights as the $\sigma$
policy and move to the formula-level prior-art equivalence audit.
Fail ⇒ interval-robust $\sigma$ policy closed, and the audit runs
on what stands (s-MAP GP base + gated repair) instead.
