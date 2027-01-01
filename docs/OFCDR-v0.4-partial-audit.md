# OFCDR v0.4 — Partial Audit (from supplied summary + script fragment)

**Date:** 2027-01-01
**Scope limit, stated first:** the full v0.4 document and the complete verification script were not supplied in this chat — only a verification summary and the first part of the script (it ends mid-file, after `exact_response`, with no test driver). This audit therefore verifies what can be reconstructed exactly from the fragment, checks the supplied lemma and prior-art citations, and labels everything else UNVERIFIED rather than trusting the summary. No code was run locally (standing law: CI is the judge); the script's numerical claims are audited analytically below.

---

## 1. Theorem 6 (interior maximum) — reconstructed and PROVEN

The script fragment contains the full construction, and it is correct. On an 8-sample periodic grid with factor-2 even-index decimation \(D\), take the two cosine modes

\[
C_1[n]=\cos(\pi n/4),\qquad C_2[n]=\cos(3\pi n/4),
\]

with angular frequencies \(\omega_1=\pi/4\), \(\omega_2=3\pi/4\). Gaussian blur \(H_s\) multiplies them by \(e^{-a s^2}\) and \(e^{-b s^2}\) where

\[
a=\omega_1^2/2=\pi^2/32,\qquad b=\omega_2^2/2=9\pi^2/32=9a.
\]

The key aliasing fact: on even samples the two modes are indistinguishable up to the shared pattern \(Q=C_1[\text{even}]=(1,0,-1,0)\), and \(C_2[\text{even}]=Q\) as well. So for the detail built in the script,

\[
d=e^{-b s_0^2}C_1-e^{-a s_0^2}C_2,
\]

the observed response is a scalar amplitude times \(Q\):

\[
\|DH_sd\|_2=\|Q\|_2\,\bigl|\,e^{-as^2-bs_0^2}-e^{-bs^2-as_0^2}\bigr|,
\qquad \|Q\|_2=\sqrt2.
\]

Three consequences, each **PROVEN** by direct computation:

1. **Invisible at \(s=s_0\):** both exponents equal \(-(a+b)s_0^2\), the amplitude is exactly \(0\). Detail invisible under the assumed blur \(s_0\).
2. **Visible elsewhere:** for \(s\neq s_0\) the amplitude is nonzero — the counterfactual-visibility phenomenon OFCDR exists for, exhibited concretely.
3. **Unique interior maximum:** with \(u=s^2\) and \(f(u)=e^{-au-bs_0^2}-e^{-bu-as_0^2}\), setting \(f'(u)=0\) gives
   \[
   \frac{b}{a}=e^{(b-a)(u-s_0^2)}
   \;\Longrightarrow\;
   u-s_0^2=\frac{\ln 9}{b-a}=\frac{4\ln 9}{\pi^2},
   \]
   i.e. \(\boxed{s_*^2=s_0^2+\dfrac{4\ln 9}{\pi^2}}\), matching the supplied formula exactly. Since \(f(s_0^2)=0\), \(f>0\) for \(u>s_0^2\), and \(f(u)\to0\) as \(u\to\infty\), this critical point is the unique interior maximum on \(u>s_0^2\).

This closes the question my v0.3 audit left as CONJECTURE (aliasing cross-terms do produce an interior maximum) and confirms the v0.4 summary's Theorem 6 verdict. It also settles the design consequence: **endpoint-only sampling of a blur interval is unjustified in general** — the worst case can sit strictly inside.

**Not verified here:** Theorem 7 (continuous supremum enclosure via Lipschitz grid) — its statement and proof were not supplied. The approach is standard in shape (bound \(|q'(s)|\) on the interval, grid finely enough that grid max + Lipschitz slack certifies the continuum sup), but the constants matter and cannot be audited from a summary. **UNVERIFIED** until the v0.4 text is supplied. Likewise the "25 random-vector tests PASS" claim: the supplied script fragment contains no test driver, so nothing was reproduced here. **UNVERIFIED** as an execution claim; the underlying formulas it would test are proved above.

**Floating-point rigorous certificate: UNVERIFIED** — agreed with the summary. A grid enclosure computed in floating point certifies the continuum only if rounding is bounded (interval arithmetic or explicit error terms). Ordinary float evaluation gives a numerical estimate, not a certificate. This distinction must stay in every future claim.

**Practical 2D generalisation: UNVERIFIED** — agreed. The 1-D aliasing pair generalises in principle (separable modes), but 2-D decimation geometry, non-separable kernels, and boundary conditions (periodic vs reflective) each need their own check.

## 2. The \(B_k\) lemma — PROVEN

\[
B_k(y)=\|A_kR_0y-y\|_2=\|(A_k-A_0)R_0y\|_2
\le\frac{\|A_k-A_0\|_{2\to2}}{\mu}\|y\|_2,
\]

using \(A_0R_0=I\) and \(\|R_0\|\le1/\mu\) from v0.3 Lemma 1. Correct, and it is the right form: baseline mismatch is controlled by family distance divided by conditioning. Two honest caveats: the bound is loose when \(y\) has little energy in the badly conditioned directions (a sharper version would use \(\|R_0y\|\) directly instead of \(\|y\|/\mu\)), and it inherits the normalisation warning — \(\|A_k-A_0\|\), \(\mu\), and \(\|y\|\) must share one scaling convention. Notation \(\sigma\to\sigma_\eta\) for the noise budget: agreed, apply in v0.4.1.

## 3. Prior-art citations — spot-checked

Checked directly for this audit:

- **Vella & Mota (2021)**, "Robust Single-Image Super-Resolution via CNNs and TV-TV Minimization", IEEE TIP 30:7830–7841. Real. Post-processes CNN output with \(\min_x \|x\|_{TV}+\beta\|x-w\|_{TV}\) s.t. \(Ax=b\), explicitly for robustness to operator mismatch. This is the closest SR-specific relative: consistency projection against a *single* assumed operator, robustness shown empirically. OFCDR's difference, if any survives audit, is the *family* of operators with per-member response budgets — Vella–Mota has one \(A\), no family, no counterfactual bound.
- **Sharma & Trussell (1996)**, "Restoration of uncertain blurs using an error in variables criterion", ICIP 1996 (journal version IEEE TIP 1997). Real. Convex set-theoretic restoration under uncertain/stochastic blur — conceptually the oldest relative: feasible sets defined by operator uncertainty. Formula-level comparison still owed; the sets there are residual/periodogram confidence sets under a stochastic blur model, not per-operator response budgets on a correction.
- **Blanke, Hahn & Wald (2020)**, "Inverse problems with inexact forward operator", Inverse Problems 36:124001. Real. Iterative regularisation (RESESOP-Kaczmarz) with operator error bound \(\|A-A^\varepsilon\|\le\varepsilon\) and discrepancy-type stopping. Relative through the \(\delta\)-neighbourhood bound (OFCDR Corollary: \(\tau_k+\delta D\)); different mechanism (iterative projection onto stripes vs one-shot constrained projection with family budgets).
- **DDNM (ICLR 2023)** and **Elad & Feuer (1997)**: not re-checked in this audit; carried as **UNVERIFIED** citations until read. DDNM's range–null consistency is already recorded as prior art from v0.1; Elad–Feuer (multi-frame SR from multiple blurred/downsampled observations) is a different problem shape — multiple *observations*, not one observation with an operator *family* — but that distinction must be confirmed from the paper, not asserted from memory.

**Novelty verdict: UNVERIFIED** — agreed with the summary. The broad direction (consistency + operator uncertainty + convex feasible sets) is demonstrably populated since 1996. The only candidate remainder is the exact combination: correction-variable projection with simultaneous per-family-member response budgets \(\|A_kz\|\le\tau_k\), norm cap, conditioning budget, and a certified continuum supremum over a blur interval for spatial decimation. Whether that combination, or an equivalent, already exists is precisely what Stage 2 must settle formula by formula. "Not found yet" remains not novel.

## 4. Decision recorded

Owner decision (2027-01-01): advance Stage 3 exhaustive verification and Stage 2 formula-level prior-art comparison; do **not** start a neural network; Q1 (own mathematical detail-generation principle) is the most important missing piece. This audit agrees with that ordering, with one sharpening: Stage 2 before deep Stage 3 investment, because exhaustive verification of a formulation that turns out to be prior art is wasted effort, whereas the interior-maximum theorem and the \(B_k\) lemma are worth keeping regardless of the novelty outcome.

**Needed to complete this audit:** the full v0.4 document (Theorem 7 statement/proof, enclosure constants) and the complete script, supplied as files. Until then Theorem 7, the 25-test claim, and the enclosure's rigour stay UNVERIFIED.
