# OFCDR Stage 4 — Report 30: M31 Minimax-Regret FAILED Natural; Interval Sigma Policy Closed; Formula-Level Prior-Art Audit; Theorem 10 (Sigma-Asymmetry Crossover)

**CI run:** 53212801303 (commit 220943f, GREEN). M31 judged on its
24 fresh cases per Report 29 (seeds 49–51,
$s_{\text{true}}\in\{0.7,0.9,1.2,1.4\}$, both classes,
$\sigma_{\text{true}}=0.05$): simplex weights minimising worst-case
regret $\max_b\|\sum_a w_a x_a-x_b\|^2$ over assumed
$\sigma\in\{0.005,0.05,0.5\}$, no $\sigma$ estimation.

## M31 verdict (numbers from CI log)

`M31-minimax natural mean err31=36.079 oracle=33.387
ratio_oracle=1.081 wrong0.5=42.196 low0.005=33.663 M6=36.451
M17oracle=33.015 err31<M6 in 8/12 err31<wrong in 12/12
mean_w=(0.354,0.146,0.500)`

`M31-minimax lineart mean err31=26.786 oracle=26.021
ratio_oracle=1.029 wrong0.5=33.647 low0.005=27.718 M6=29.081
M17oracle=27.760 err31<M6 in 10/12 err31<wrong in 12/12
mean_w=(0.250,0.250,0.500)`

- **Lineart: PASSED all clauses** (ratio 1.029 ≤ 1.05,
  26.786 < 33.647, 10/12 ≥ 9/12 vs M6).
- **Natural: FAILED clause (1)** (ratio 1.081 > 1.05) **and
  clause (3)** (36.079 > $1.02\times33.015=33.675$). Clause (2)
  passed (36.079 < 42.196, 12/12). M31 is also worse than M30
  uniform on natural ratio (1.081 vs 1.062, different cases) —
  minimax-regret weighting made the robustness cost *larger*, not
  smaller.
- **Diagnosis — PROVEN mechanism:** regret was defined against the
  scenario reconstructions $x_b$, not against truth. Minimising
  $\max_b\|x-x_b\|$ over the convex hull is the (grid) Chebyshev
  centre of $\{x_a\}$; the distant wrong-$\sigma$ member is an
  extreme point, so the centre is pulled halfway toward it. In CI,
  $w_{0.5}=0.50$ in **every one of the 24 cases** (mean_w third
  component exactly 0.500 in both classes) — worse than uniform's
  1/3. Geometry-only regret cannot know the distant member is the
  *wrong* one; it insures most against the least plausible member.
- **DISPROVEN:** minimax-regret (Chebyshev-centre) interval weights
  as the $\sigma$ policy, as specified. Per the Report 28/29
  pre-registered fork, **the interval-robust $\sigma$ policy is
  closed** (uniform M30 and minimax M31 both failed natural;
  no post-hoc member/weight retuning). What stands is the adopted
  base: s-MAP GP + misfit-gated shrink (M19b), with $\sigma$
  claimed/estimated by earlier routes and their recorded limits
  (M25 joint-Whittle passed its clauses; M29: $\sigma$ not
  point-identifiable under misspecification).

## Formula-level prior-art equivalence audit (what stands)

Standing estimator, written exactly as implemented
(`scripts/stage4_sweep.py`): per alias group, GP/Wiener posterior
mean $\hat X_k=P_k(g_k/4)Y/((1/16)\sum_j g_j^2P_j+d)$ with
$P_k=16\hat C(1+|w_k|^2)^{-2}$, $g_k=e^{-s^2|w_k|^2/2}$;
$s$ on grid $\{0.5,\dots,1.5\}$ weighted by
$w_s\propto\exp(-\mathrm{NLL}(s))$,
$\mathrm{NLL}(s)=\sum_{\text{bins}\ne DC}[\log V_s+|Y|^2/V_s]$,
$V_s=\hat C\sum_k e^{-s^2|w_k|^2}(1+|w_k|^2)^{-2}+d$ (weights
collapse to s-MAP, Report 16); gate $G=[\hat\gamma_{13}\le1.0]$
from a floored Whittle fit; if $G$, output the member at
$\max(0.5,\hat s-0.2)$, else the weighted output.

| component | formula-equivalent prior art | label |
|---|---|---|
| alias GP posterior mean | Wiener/LMMSE filter; Bayesian SR posterior mean (e.g. Katsuki–Torii–Inoue) | classical |
| $\exp(-\mathrm{NLL})$ grid weights over $s$ | Bayesian model averaging / empirical-Bayes marginal-likelihood weights, $w_k\propto p(y\mid M_k)p(M_k)$; blind-deconvolution hyperparameter estimation by marginal likelihood (e.g. Wipf–Zhang 2014; blind hierarchical deconvolution, arXiv:2007.11391) | classical |
| Whittle $\hat\gamma$ misfit statistic | Whittle likelihood for spectral parameters | classical |
| gate-then-shrink ($\hat s-0.2$ iff floor hit) | preliminary-test / pre-test estimator shape: test selects restricted vs unrestricted estimator (classical in statistics; cf. adapting-to-misspecification literature) | classical shape |
| constants $\gamma{=}2$, floor $1.0$, shrink $0.2$, grid | empirical choices tuned/validated on this synthetic family | not invention |

- **DISPROVEN:** novelty of every component and of the estimator
  *shape*. **UNVERIFIED:** whether this exact constant combination
  appears verbatim in prior work — but tuned constants are not a
  mathematical invention, so no novelty is claimed for M19b.
  Measurable advantage remains only vs M6/fixed-GP on the synthetic
  64×64 family at tested noise levels. The search for invention
  must move to a *property* with a proof and a measurable
  consequence, not a new combination of classical parts.

## Theorem 10 — sigma-asymmetry crossover (PROVEN algebra)

One alias group: $y=a^\top x+n$, prior $\mathrm{diag}(P)$,
$q=a^\top P a$, true noise variance $d$, $t=q/d$ (mode SNR).
Posterior mean with assumed noise $\hat d$ has coefficient
$c(\hat d)=Pa/(q+\hat d)$; excess risk over the oracle is exactly
$(q+d)\|c(\hat d)-c(d)\|^2$. For a variance misspecification factor
$r>1$ ($\hat d=rd$ overestimate vs $\hat d=d/r$ underestimate —
note: $\sigma$ off by 10× is $r=100$ in variance):

$$\frac{\text{excess}_{\text{over}}}{\text{excess}_{\text{under}}}
=\left(\frac{rt+1}{t+r}\right)^{2},\qquad
\text{over worse}\iff t>1,\quad \text{equal}\iff t=1,\quad
\text{under worse}\iff t<1.$$

Proof: $1/(q+rd)-1/(q+d)=-(r-1)/(d(t+r)(t+1))$ and
$1/(q+d/r)-1/(q+d)=(r-1)/(d(rt+1)(t+1))$; square, cancel the common
$(q+d)\|Pa\|^2(r-1)^2/(d^2(t+1)^2)$; $(rt+1)^2-(t+r)^2=(r^2-1)(t^2-1)$.
∎

Consequence: "overestimating $\sigma$ is the dangerous direction"
(M21–M24 observation) is **not universal** — it holds exactly on
signal-dominated modes ($t>1$) and reverses on noise-dominated
modes. A $\sigma$ policy that is optimal mode-wise would deflate
$\hat\sigma$ only where $t>1$ and inflate it where $t<1$; a single
global $\hat\sigma$ cannot do both. Whether this crossover is
already stated in the Wiener/robust-Bayes literature at this exact
form is **UNVERIFIED** (targeted searches this run found
sensitivity discussions, no exact $t=1$ crossover statement);
novelty is **not claimed**.

## Next (this push): M32 crossover prediction test

Pre-registered, fixed before results. Isolate the posterior term
(no $s$/gate re-estimation confound): fixed GP member at
$s=s_{\text{true}}$, $\gamma=2$, $\hat C=c_{13}$ from the oracle-$\sigma$
run, varying only assumed $\sigma\in\{0.005,0.05,0.5\}$
($\sigma_{\text{true}}=0.05$, so $r=100$ in variance both ways).
24 fresh cases (seeds 52–54,
$s_{\text{true}}\in\{0.75,0.95,1.25,1.45\}$, both classes).
Predictor from Theorem 10 summed over alias groups with weights
$\|Pa\|^2/(d(t+1))$: predicted sign of
$\text{excess}_{\text{over}}-\text{excess}_{\text{under}}$ per case,
computed from $(s_{\text{true}},\hat C)$ only, never from truth.
Pass: (1) per-class mean realised
$\text{err}_{\text{over}}^2-\text{err}_{\text{under}}^2$ has the
predicted sign in both classes; (2) per-case sign agreement
$\ge15/24$. Fail ⇒ the prior-model crossover does not transfer to
these (non-GP) truth classes at $r=100$, recorded as such; the
mode-wise deflate/inflate policy idea is then CONJECTURE-dead
until a misspecification-robust version is proven. Pass ⇒ next is
the mode-wise $\hat\sigma(t)$ policy as a new estimator candidate,
with its own pre-registered clauses and prior-art audit.
