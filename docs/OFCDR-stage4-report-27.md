# OFCDR Stage 4 — Report 27: M28 MAD-Laplacian Gated $\hat\sigma$ FAILED Both Blocks; M29 Identifiability Diagnostic Pre-Registered

**CI run:** 53202906543 (commit 44f75d4, GREEN, 29m15s). M28 judged
only on its 48 fresh cases per Report 26: M28a claimed correct
($\sigma_{\text{claimed}}=0.05$, seeds 37–39,
$s_{\text{true}}\in\{0.7,0.9,1.2,1.4\}$), M28b claimed wrong
($\sigma_{\text{claimed}}=0.5$, seeds 40–42,
$s_{\text{true}}\in\{0.8,1.0,1.3,1.5\}$),
$\sigma_{\text{true}}=0.05$ throughout, MAD-Laplacian $\hat\sigma$
overriding only on ≥4× disagreement.

## Verdict (numbers from CI log)

| block/class | M19 gate | M19b | M17 | M6 | fixed | M19b<M6 | $\hat s$ bias |
|---|---|---|---|---|---|---|---|
| M28a natural | 6/12 | 34.973 | 34.570 | 36.874 | 37.152 | 8/12 | +0.014 |
| M28a lineart | 6/12 | 24.093 | 26.660 | 26.816 | 26.342 | 9/12 | +0.167 |
| M28b natural | 6/12 | 39.385 | 39.493 | 37.639 | 41.112 | 6/12 | +0.267 |
| M28b lineart | 5/12 | 23.742 | 24.816 | 28.317 | 27.743 | 12/12 | +0.085 |

MAD $\hat\sigma$ within factor 2 of 0.05: **15/24** (M28a) and
**15/24** (M28b) — clause $\ge18/24$ **FAILED in both blocks**.

- **FAILED as pre-registered.** Lineart passed every clause in both
  blocks. Natural failed the wins clause in both blocks (8/12 and
  6/12 vs $\ge9/12$); in M28b natural M19b (39.385) was worse than
  M6 (37.639) outright, so the wrong-claim repair did not happen
  there. The natural mean clause $\le1.02\times$M17 passed in both
  blocks, which shows the mean clause alone is too weak a guard —
  noted, not retroactively changed.
- **Diagnosis — mirror-image bias.** The MAD hat is biased *high* on
  natural at low $s_{\text{true}}$: hats 0.216–0.336 at
  $s_{\text{true}}\le0.9$ (signal Laplacian response is dense, not
  sparse, so the median response measures signal, not noise), while
  on lineart it was accurate (0.048–0.074 across both blocks). In
  M28a natural the gate therefore opened on 6/12 cases with hats
  4–7× too large and damaged every one (M19b<M17 in 0/12); in M28b
  natural the gate stayed closed at low $s_{\text{true}}$ (hat
  0.26–0.28 is within 4× of the wrong claim 0.5), so the wrong
  claim survived exactly where repair was needed.
- **DISPROVEN**: both classical point estimators as specified —
  joint-Whittle (biased low, $(s,\gamma,C)$ confound, Report 26)
  and MAD-Laplacian (biased high on natural, dense signal response)
  — identify $\sigma$ in this regime. Per Report 26's declared
  fork, no third estimator swap: the $\sigma$ policy needs a
  different principle. First question: is $\sigma$ identifiable
  from $y$ at all under this model class, or is the failure
  structural?
- **UNVERIFIED / novelty**: unchanged. All components classical;
  combination unaudited at formula level; no novelty claimed.
  Formula-level prior-art equivalence audit remains queued after
  the $\sigma$ question closes.

## Next (this push): M29 $\sigma$ identifiability diagnostic

Pre-registered spec, fixed before seeing results. No
reconstruction, no new point estimator. For 24 fresh cases
(seeds 43–45, $s_{\text{true}}\in\{0.8,1.0,1.3,1.5\}$, both
classes, $\sigma_{\text{true}}=0.05$), compute the Whittle profile

$$\operatorname{NLL}(\sigma)=\min_{s,\gamma,C}\sum_k
\left[\log \operatorname{var}_k(\sigma,s,\gamma,C)+
P_k/\operatorname{var}_k(\sigma,s,\gamma,C)\right]$$

on the exact M25 grids, and the likelihood-ratio set
$\{\sigma:\operatorname{NLL}(\sigma)-\operatorname{NLL}_{\min}
\le1.92\}$ (95% for 1 dof under
$\operatorname{NLL}=-\log L+\text{const}$). Per case: MLE, CI
$[\text{lo},\text{hi}]$ on the grid, width factor hi/lo, coverage
of 0.05, exclusion of 0.5 ($\text{hi}<0.5$) and of 0.005
($\text{lo}>0.005$), MAD hat, and whether the
$[\min,\max]$ bracket of the two oppositely-biased hats covers
0.05 (secondary diagnostic only; adopts nothing).

Decision fixed in advance: coverage $\ge20/24$ **and** median
width factor $\le4$ **and** 0.5 excluded in $\ge18/24$ ⇒ $\sigma$
**is** identifiable from $y$ under this model class (the point
estimators were just bad summaries of a curved profile), and the
next step is a gated profile-CI policy — override the claimed
$\sigma$ only when it lies outside the CI. Otherwise $\sigma$ is
**not** point-identifiable here, and the policy must be
robust/minimax over a $\sigma$ interval instead of estimation.
Either outcome closes the estimator-swap line permanently.
