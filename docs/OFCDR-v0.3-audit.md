# OFCDR v0.3 — Audit

**Date:** 2027-01-01
**Verdict:** v0.3 is correct. Every correction from the v0.2 audit is applied accurately, the one place where v0.3 pushes back against the audit is right, and the new material (conditioning budget, common-null-space degeneracy, true-correction counterexample) checks out. No mathematical error found. Status remains: Q5 closed at deterministic level, Q2 open for practical spatial downsampling, Q1 untouched, novelty UNVERIFIED.

---

## 1. The pushback against my audit is correct — accepted

My v0.2 audit said the spatial-decimation response is "non-monotone and the supremum is interior". That was wrong. The four-point response \(\|DH_sd\|=(1-e^{-s^2\pi^2/2})/\sqrt2\) is strictly *increasing*; its supremum on a closed interval is at the upper endpoint. It disproves "response must decrease with blur" and nothing more. v0.3 §0.7 and §3.3–3.5 state this exactly right, and correctly leave interior maxima as **UNVERIFIED**. Confessed and accepted: the audit over-inferred, v0.3 narrowed it properly.

## 2. New material, checked

**Conditioning budget (§1.2, Lemma 1, Corollary 1.1) — PROVEN, correct.**
\(\|R_0\|_{2\to2}=1/\sigma_{\min}(A_0)\le1/\mu\) is standard Moore–Penrose theory. \(R_0y=(I-P_0)x+R_0\eta\) follows from \(R_0A_0=I-P_0\); the bound \(\sigma/\mu\) follows. The warning that \(\mu\) is meaningless without operator normalisation is correct and important: rescaling \(A_0\) rescales \(\sigma_{\min}\), \(\sigma\), and \(\tau_k\) together, so budgets must always be reported with the normalisation convention.

**Endpoint collapse + common null space (§3.2) — PROVEN, correct, and stronger than my audit.**
I noted the supremum collapses to \(A_{s_{\min}}\). v0.3 adds the sharper point: \(\ker A_s\) is *identical* for all finite \(s\) in the fixed-\(\Omega\) Fourier model, so detail invisible under one family member is invisible under all — the model cannot exhibit counterfactual visibility at all. Correct: the Gaussian multipliers are strictly positive, so \(A_sd=0\) iff \((Fd)_\ell=0\) on \(\Omega\), independent of \(s\).

**True-correction counterexample (Proposition 1) — DISPROVEN universal membership, correct.**
\(A_0=[1\ 0]\), \(A_1=[0\ 1]\), \(x=(0,1)^T\), \(\eta=0\), \(\tau_1=0\): \(z_{\rm true}=(0,1)^T\), \(\|A_1z_{\rm true}\|=1>0\). Clean, minimal, decisive. The conditional membership statement is also correct.

**Sign correction (§0.6) — correct.** \(A_0z_{\rm true}=A_0x-y=-\eta\). (My audit repeated the v0.2 norm statement without catching the sign; the norm was unaffected.)

**Claim registry — consistent.** 21 claims, four labels only, no fifth status. Rows 11–14 correctly separate endpoint collapse, common null space, disproved monotonicity, and the proved increasing response. Row 15 (interior maximum) correctly UNVERIFIED.

## 3. Remaining observations (not errors)

1. **\(\sigma\) is overloaded**: noise bound \(\sigma\) and singular values \(\sigma_{\min},\sigma_{\max}\) share a letter. Harmless here because subscripts disambiguate, but v0.4 should rename one (e.g. noise bound \(\sigma_\eta\)) before the notation grows.
2. **Interior maximum is probably provable, not just possible.** For spatial decimation, \(\|DH_sd\|^2\) expands into aliasing cross-terms \(e^{-s^2(\omega_i^2+\omega_j^2)/2}\) with coefficients of both signs, unlike the Fourier-selection case where all coefficients are positive. A two-mode construction with a negative cross-term should give a response that rises then falls. This is a concrete, small theorem candidate for Stage 1 — labelled **CONJECTURE** until constructed. If proved, it settles that endpoint-only sampling of the blur interval is unjustified in general, which is exactly what Q2 needs to know before designing a certified maximisation.
3. **Conditioning vs family tension, unexamined:** the conditioning budget \(\sigma_{\min}(A_0)\ge\mu\) restricts which \(A_0\) are admissible, but the alternative operators \(A_k\) carry no conditioning requirement, and \(B_k(y)=\|A_kR_0y-y\|\) can still blow up through \(R_0\) when \(\mu\) is small. The theory makes this visible (Corollary 1.1) but no result yet bounds \(B_k\) in terms of \(\mu\) and family geometry. Worth one lemma in v0.4.
4. **Q1, Q3, Q4, Stage 2 audit** — unchanged, correctly listed as blocking. Nothing in v0.3 touches them, and v0.3 does not pretend otherwise.

## 4. Honest status

v0.3 is a clean reconciliation: audit corrections applied, audit over-inference correctly rejected, new bounds proved, scope honestly narrowed. The proved core is now: deterministic bounded-noise certified projection with conditioning budget; degenerate Fourier endpoint supremum with common-null-space explanation; spatial-decimation monotonicity disproved by explicit counterexample.

Still absent: detail source, practical Q2 certificate, budget-selection principle, solver practicality, experiments, novelty audit, quality guarantee. OFCDR remains a research specification with proved bounds — not an upscaler, not a proven invention.

**Recommended next step:** Stage 2 prior-art audit before more Stage 1 theory, because if family-bounded certified projection already exists in robust inverse-problems literature, further theorem-polishing is effort spent on someone else's result. The interior-maximum construction (observation 2) is the one Stage 1 item worth doing in parallel, since it is small and decides the shape of Q2.
