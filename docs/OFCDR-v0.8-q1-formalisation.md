# OFCDR v0.8 — Q1 Candidate 2 Formalisation + Measurable-Advantage Experiment Protocol

**Date:** 2027-01-01
**Order:** owner "cholte thakuk" (keep going). This step formalises Q1 candidate 2 (family self-consistency) as mathematics, proves what it guarantees, states where it must fail, and pre-registers the experiment that can kill it. No architecture adopted, no novelty claimed, no code run (CI law).

---

## 1. The rule, stated precisely

Given primary operator \(A_0\) (full row rank), baseline \(R_0y\), family \(\Phi\) (v0.7 parametric Gaussian×phase, convex mixtures included free by Theorem 9), certificate budget \(\tau\), norm cap \(D\), and a **detail-energy target** \(E>0\):

\[
z^\star=\arg\min_{z}\ \rho_\Phi(z)
\quad\text{s.t.}\quad
\|A_0z\|_2\le\sigma_\eta,\quad
\|z\|_2=E,\quad
\|z\|_2\le D.
\]

Read: among all corrections carrying exactly energy \(E\) and consistent with the observation, choose the one *least visible to every plausible degradation*. The certificate is then \(\rho_\Phi(z^\star)\); the rule is admissible only if \(\rho_\Phi(z^\star)\le\tau\), else reduce \(E\).

**Why this is a generator and not only a controller:** \(z_{\rm raw}\) is not needed. The rule *constructs* detail from \((y,A_0,\Phi,E)\) alone. That is the Q1 shape required: a mathematical map with stated inputs, objective, guarantees, and failure cases.

## 2. What is PROVEN about it

**Proposition 10 (existence).** The feasible set \(\{z:\|A_0z\|\le\sigma_\eta,\|z\|=E\}\) is compact and nonempty iff \(E\) does not exceed the largest norm attainable under the consistency constraint (always true for \(E\le D\) when \(\ker A_0\neq\{0\}\), taking \(z\in\ker A_0\)). \(\rho_\Phi\) is continuous (supremum of continuous functions over compact \(\Phi\), jointly continuous in \((\phi,z)\) for the v0.7 family), so a minimiser exists. **PROVEN.**

**Proposition 11 (homogeneity / energy scaling).** \(\rho_\Phi\) is a seminorm (v0.4 Lemma 1), so the minimal visibility per unit energy
\[
\lambda^\star=\min_{\|z\|=1,\ A_0z=0}\rho_\Phi(z)
\]
is a single number characterising the family, and \(\rho_\Phi(z^\star)=\lambda^\star E\) in the exact-consistency case. Admissibility \(\lambda^\star E\le\tau\) gives the largest certifiable detail energy \(E_{\max}=\tau/\lambda^\star\). **PROVEN.** Note \(\lambda^\star=0\) iff \(\ker A_0\cap\bigcap_\phi\ker A_\phi\neq\{0\}\) (common null space) — then arbitrarily energetic invisible detail exists and the certificate says nothing; the norm cap \(D\) is the only guard. This is the v0.1 common-null-space counterexample, now appearing as a computable diagnostic: **report \(\lambda^\star\) with every certificate.**

**Proposition 12 (non-uniqueness warning).** The objective is convex in \(z\) but the constraint \(\|z\|=E\) is not; minimisers need not be unique, and the problem is a (generally nonconvex) seminorm minimisation over a sphere intersected with a convex set. No polynomial-time guarantee is claimed. Practical solution would use the relaxed form \(\min \rho_\Phi(z)-\mu\|z\|^2\) or alternating projection — **UNVERIFIED** as algorithms. **PROVEN as a warning.**

## 3. Where it must fail — stated before any experiment

1. **Least visible ≠ most true.** The minimiser concentrates energy where the family is blindest (typically highest frequencies / aliasing directions, cf. Theorem 6). Natural detail is not adversarially invisible; expect texture-like artefacts. CONJECTURE (testable).
2. **Energy target \(E\) is unprincipled (Q3).** Nothing yet sets \(E\) from \(y\). Spectral continuation (candidate 1) is the natural supplier of \(E\) per frequency band; the hybrid — candidate 1 sets band energies, candidate 2 chooses the least-visible detail meeting them — is the actual research object. CONJECTURE.
3. **Phase blindness.** Energy constraints do not fix phase; two minimisers can differ by sign/phase with equal certificate. Any quality claim must survive phase ambiguity, e.g. by anchoring phase to LR edge structure — an additional rule, not yet stated. UNVERIFIED.

## 4. Pre-registered measurable-advantage experiment (Stage 4 design)

**Setup.** Synthetic ground truth \(x\) (procedural images with known spectrum + natural-image patches), true degradation \(A_{\text{true}}=A_{s_{\text{true}},\theta_{\text{true}}}\) drawn from \(\Phi\) but **not** equal to \(A_0\); \(y=A_{\text{true}}x+\eta\), \(\|\eta\|\le\sigma_\eta\). Methods, all given only \((y,A_0,\Phi)\):
- **M0:** zero detail, \(\hat x=R_0y\).
- **M1:** Vella–Mota-style TV-TV post-processing around M0 with consistency \(\|A_0\hat x-y\|\le\sigma_\eta\).
- **M2:** OFCDR projection of M1's correction onto \(\mathcal C\) (certificate control only).
- **M3:** Q1 candidate 2 (and hybrid with candidate 1 band energies), certified \(\rho_\Phi(z)\le\tau\).

**Metrics.** Ground-truth error \(\|\hat x-x\|\) (primary), worst-case family residual \(\rho_\Phi(\hat x-R_0y)\) vs budget, and error specifically under mismatch \(s_{\text{true}}\neq s_0\). Equal \(\tau\) for M2/M3; M1 unconstrained by \(\tau\) but reported.

**Rejection criteria (fixed now):**
- OFCDR control (M2) is rejected if it does not beat M1 on ground-truth error under mismatch at equal or better family residual.
- Q1 rule (M3) is rejected if it does not beat M0 and M1 on ground-truth error under mismatch. Beating them only at \(s_{\text{true}}=s_0\) does not count — mismatch robustness is the claimed advantage.
- Any win that vanishes when \(\lambda^\star\) is reported and \(E\) is capped by \(\tau/\lambda^\star\) is recorded as certificate gaming, not advantage.

**Execution:** GitHub Actions CI only, exact files, versions and hashes retained (Stage 3 rules). No local runs. Repository creation is an owner gate (public repo = irreversible-ish); protocol is ready to drop in.

## 5. Status

Q1 candidate 2 formalised with existence, scaling law \(E_{\max}=\tau/\lambda^\star\), common-null-space diagnostic \(\lambda^\star\), non-uniqueness warning, and three named failure modes. Experiment protocol pre-registered with rejection criteria. Still absent: \(E\) selection principle, phase rule, solver guarantee, any empirical result, novelty (UNVERIFIED). Next: owner gate on CI repository for Stage 3/4 execution; hybrid band-energy formalisation.
