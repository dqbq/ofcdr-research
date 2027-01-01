# OFCDR Stage 4 — Report 26: M27 Gated $\hat\sigma$ FAILED as Pre-Registered (Estimator Bias); M28 MAD-Laplacian Pre-Registered

**CI run:** 53201182810 (commit ceb43ac, GREEN, 10m12s). M27 judged
only on its 48 fresh cases per Report 25: M27a claimed correct
($\sigma_{\text{claimed}}=0.05$, seeds 31–33,
$s_{\text{true}}\in\{0.75,0.95,1.25,1.45\}$), M27b claimed wrong
($\sigma_{\text{claimed}}=0.5$, seeds 34–36,
$s_{\text{true}}\in\{0.85,1.05,1.35,1.5\}$),
$\sigma_{\text{true}}=0.05$ throughout, $\hat\sigma$ overriding only
on ≥4× disagreement.

## Verdict (numbers from CI log)

| block/class | M19 gate | M19b | M17 | M6 | fixed | M19b<M6 | $\hat s$ bias |
|---|---|---|---|---|---|---|---|
| M27a natural | 0/12 | 33.580 | 33.580 | 37.002 | 36.404 | 12/12 | −0.083 |
| M27a lineart | 5/12 | 26.110 | 27.853 | 29.581 | 28.689 | 11/12 | +0.125 |
| M27b natural | 0/12 | 34.091 | 34.091 | 37.682 | 37.481 | 12/12 | −0.049 |
| M27b lineart | 0/12 | 26.671 | 26.671 | 29.266 | 29.131 | 8/12 | +0.086 |

$\hat\sigma$ within factor 2 of 0.05: **15/24** (M27a) and **14/24**
(M27b) — clause $\ge18/24$ **FAILED in both blocks**.

- **FAILED as pre-registered**, on two counts: (1) the
  $\hat\sigma$-accuracy clause in both blocks; (2) M27b lineart
  M19b $=$ M17 exactly, not below it. Count (2) is a spec flaw, not
  a mechanism failure: the M19 gate fired 0/12 there, so M19b is M17
  by construction and strict $<$ was unachievable in that regime.
  It still counts as a fail; the correction is declared below and
  applies only prospectively.
- The gate mechanism itself did exactly what Report 25 conjectured:
  $\sigma$-gate opened 6/24 in M27a (only the floor/near-floor hats)
  and 24/24 in M27b. Do-no-harm restored — natural M19b $=$ M17
  exactly in M27a, vs M26's +2.07% damage — and the M25 repair
  preserved in M27b (natural 34.091 vs M6 37.682, 12/12; lineart
  26.671 vs M6 29.266). All error clauses except the equality above
  PASSED. **CONJECTURE (Report 25) supported on error clauses, not
  confirmed**, because the run failed its registered criteria.
- **Diagnosis — estimator bias, not gate:** the joint-Whittle
  $\hat\sigma$ is biased low, and the bias tracks $s_{\text{true}}$.
  At $s_{\text{true}}\le0.95$ hats were 0.001–0.018 (sharper truth:
  the flexible $(s,\gamma,C)$ signal spectrum absorbs the noise
  floor); at $s_{\text{true}}\ge1.25$ hats were ≈0.056, accurate.
  This $(s,\gamma,C)$–$\sigma$ confound is structural to the
  estimator, so no gate factor fixes the accuracy clause.
  **DISPROVEN**: joint-Whittle $\hat\sigma$ as specified is an
  accurate $\sigma$ estimator in this regime (15/24, 14/24, 19/24,
  18/24 within-2× across M25–M27 — at best marginal, and biased).
- **UNVERIFIED / novelty**: unchanged. Whittle likelihood, GP
  posterior, misfit gate and disagreement gate are classical; the
  combination is unaudited at formula level; advantage shown only
  vs M6/fixed-GP on synthetic truth. No novelty claimed.
  Formula-level prior-art equivalence audit remains queued after
  the $\sigma$ question closes.

## Next (this push): M28 MAD-Laplacian gated $\hat\sigma$, both regimes

Pre-registered spec, fixed before seeing results: identical 4×
disagreement gate and M19b pipeline, but the hat is the classical
Immerkäer/MAD-Laplacian estimate
$\hat\sigma=\operatorname{median}|L*y|/(0.6745\cdot6)$,
$L=[[1,-2,1],[-2,4,-2],[1,-2,1]]$, from $y$ alone — no spectral
model, hence no $(s,\gamma,C)$ confound; robust where signal
Laplacian response is sparse (edges) or blurred away. The Whittle
hat is still computed and logged for bias comparison on the same
fresh cases but never used. Two fresh blocks,
$\sigma_{\text{true}}=0.05$, both classes, 24 cases each:

- **M28a claimed correct** ($\sigma_{\text{claimed}}=0.05$):
  seeds $\{37,38,39\}$, $s_{\text{true}}\in\{0.7,0.9,1.2,1.4\}$.
- **M28b claimed wrong** ($\sigma_{\text{claimed}}=0.5$):
  seeds $\{40,41,42\}$, $s_{\text{true}}\in\{0.8,1.0,1.3,1.5\}$.

Pass criteria (fixed now): in **both** blocks — lineart M19b mean
$\le1.10\times$ M6 mean **and** $\le$ M17 mean (declared correction
of the strict-$<$ clause, per the M27b equality above); natural
M19b mean $\le1.02\times$ M17 mean **and** wins vs M6 $\ge9/12$;
and MAD $\hat\sigma$ within a factor 2 of $\sigma_{\text{true}}$ in
$\ge18/24$ per block. Pass in both ⇒ the gated MAD estimator is the
adopted $\sigma$ policy and the $\sigma$ question closes, moving to
the formula-level prior-art audit. Fail the accuracy clause ⇒
neither classical estimator identifies $\sigma$ here and the
$\sigma$ policy needs a different principle (e.g. joint
identifiability bound), not another estimator swap. No estimator or
gate retuning on these cases either way.
