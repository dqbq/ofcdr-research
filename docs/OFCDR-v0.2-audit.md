# OFCDR v0.2 — Independent Audit

**Date:** 2027-01-01
**Audited document:** OFCDR Foundational Mathematical Specification v0.2 — Stage 1 Closure Draft (pasted by the owner in chat).
**Verdict in one line:** the mathematics is correct as stated; Q5 is genuinely closed at the deterministic level; Q2 is closed only for a degenerate special case, and the document is honest about that. No novelty, quality, or practicality claim survives — and none is made.

---

## 1. Theorem-by-theorem check

**Theorem 3 (existence/uniqueness) — PROVEN, proof correct.**
\(\mathcal C_{\sigma,\boldsymbol\tau,D}\) is an intersection of sublevel sets of continuous convex functions, hence closed and convex; \(0\) is feasible; \(\|z\|\le D\) makes it compact; a strictly convex objective (\(W\succ0\)) attains a unique minimum. One precision the draft leaves implicit: if \(D=0\) the set is \(\{0\}\) and uniqueness is trivial — still correct.

**Theorem 4 (relaxed consistency \(\|A_0\hat x-y\|\le\sigma\)) — PROVEN, proof correct.**
\(A_0\hat x-y=A_0z^*\) exactly, and the first constraint bounds it. Note the meaning: the reconstruction is allowed to *disagree* with the observation by up to the noise budget, instead of being forced to reproduce noise. This is the right relaxation.

**Theorem 5 (family response \(\le\tau_k\)) — PROVEN, proof correct.**
It is the constraint restated. The content is not the proof but the formulation: certificate = membership in \(\mathcal C\).

**Corollary 5.1 (\(B_k+\tau_k\)) — PROVEN.** Triangle inequality; \(B_k\) honestly retained.

**Corollary 5.2 (unseen operator \(\le\tau_k+\delta D\)) — PROVEN.** This is v0.1 Corollary 2.2 with the norm cap now applied to the actual correction \(z^*\), which is the correct object. Good repair.

**Decomposition \(z=R_0e+d\), \(e=A_0z\), \(d=P_0z\) — PROVEN.**
\(R_0A_0z+P_0z=z\) identically; at \(\sigma=0\) it collapses to the exact null-space case. The interpretation (\(e\) = allowed residual, \(d\) = invisible detail) is sound.

**True correction feasibility — stated honestly, and can be strengthened.**
The draft says \(z_{\rm true}=x-R_0y\) satisfies \(\|A_0z_{\rm true}\|=\|\eta\|\le\sigma\) but need not satisfy the family budgets or norm cap. Correct. Claim-registry row 6 ("true image belongs to certified set — NOT CLAIMED") should be relabelled: as a universal claim it is **DISPROVEN** (take \(\tau_k=0\) or \(D<\|z_{\rm true}\|\)). "NOT CLAIMED" is not one of the four labels; fix in v0.3.

**Theorem 6 (Gaussian/Fourier supremum at \(s_{\min}\)) — PROVEN, proof correct.**
\(q'(s)\le0\) computation is right; the supremum is attained at the least blur. See §2 for why this correct result is weaker than it looks.

**Spatial-decimation counterexample — PROVEN, computation correct.**
\(d=\tfrac12(\mathbf1-v)\), \(H_td=\tfrac12(\mathbf1-e^{-4t}v)\), even samples give \(\|DH_td\|=(1-e^{-4t})/\sqrt2\), increasing in \(t\). One strengthening the draft does not note: although \(H_t=e^{-tL}\) is the heat semigroup rather than the §2.1 Gaussian \(H_s\), on this four-point example \(d\) contains only the constant mode and the alternating mode (\(\omega=\pi\)), and the two blurs agree on those modes after reparameterising \(t=s^2\pi^2/8\). So the counterexample also kills monotonicity for the §2.1 Gaussian followed by spatial decimation, not only for heat flow. The conclusion stands, slightly stronger than stated.

---

## 2. The weakness inside the correct Q2 result

Theorem 6's closed form is **degenerate**: the worst case is always the endpoint \(s_{\min}\). That means the whole interval family \([s_{\min},s_{\max}]\) certifies exactly what the single operator \(A_{s_{\min}}\) certifies — the family adds no constraint beyond its least-blurred member. This is not an error; it is a sign that Fourier-coefficient observation is too tame a model to exhibit the phenomenon OFCDR exists for (detail invisible under one degradation, visible under a neighbour). In the Fourier model, more blur only ever attenuates what is observed, so instability across the family cannot arise in the interesting direction.

Consequence: Q2 is **not** closed for any practically relevant degradation. The draft says this plainly ("scope deliberately narrow", "Q2 remains open"), which is honest. But Stage 1 must not be recorded as "Q2 solved". The real Q2 — spatial blur + decimation, where the counterexample shows response is non-monotone and the supremum is interior — is untouched. A certified 1-D maximisation with a discretisation error bound is the likely route; that is analysis work, not a closed form.

A second unaddressed point in the Fourier model: conditioning. For large blur \(s_0\), \(A_{s_0}\) is full row rank but its smallest singular value \(e^{-s_0^2\omega_{\max}^2/2}\) is astronomically small, so \(R_0\) amplifies the highest observed frequencies enormously. "Full row rank" is doing heavy lifting in both v0.1 and v0.2. A condition-number budget belongs in the assumptions before any algorithm stage.

---

## 3. What Q5 closure does and does not buy

Closed: deterministic bounded-noise consistency with proved residual, family, and unseen-operator bounds, in one convex projection. This is real progress over v0.1 §5.5.

Not closed, correctly flagged in the draft and repeated here so it is not lost:
- \(\sigma,\tau_k,D\) have no selection principle. A certificate with hand-tuned budgets is a restatement of the tuning.
- Deterministic \(\|\eta\|\le\sigma\) with known \(\sigma\) is a strong assumption; real noise is stochastic and \(\sigma\) must be estimated, which reintroduces error the theorems do not cover.
- The projection is a second-order cone program. Existence is proved; computing it from scratch at megapixel scale, fast, on the owner's hardware, is **UNVERIFIED** and is a serious engineering-research problem, not a footnote.
- \(z_{\rm raw}\) (the proposal being projected) is still undefined — Q1, the detail source, remains the biggest gap, exactly as in v0.1.

---

## 4. Corrections to apply in v0.3

1. Claim-registry row 6: relabel **DISPROVEN** as a universal claim, with the \(\tau_k=0\) / small-\(D\) counterexample stated.
2. Record Q2 as: closed for Fourier-coefficient observation (degenerate endpoint supremum); **open** for spatial decimation. Do not record Stage 1 Q2 as solved.
3. Add the reparameterisation note strengthening the decimation counterexample to the §2.1 Gaussian.
4. Add a conditioning assumption/budget for \(A_0\) (smallest singular value), since \(R_0\)'s amplification is currently unbounded in the theory.
5. State explicitly that Theorem 6's family collapses to its endpoint member, so the Fourier case cannot validate the OFCDR hypothesis — it can only sanity-check the formalism.

---

## 5. Honest status after v0.2

Proved: bounded-noise certified projection (existence, uniqueness, residual/family/unseen-operator bounds); one degenerate closed-form family supremum; one genuine counterexample killing naive monotonicity for spatial decimation.

Not proved, not claimed, still blocking: detail source Q1; practical operator-family certificate Q2; parameter selection \(\sigma,\tau_k,D\); computational practicality; image-quality benefit (CONJECTURE); novelty (UNVERIFIED — Stage 2 audit not performed).

v0.2 is a correct and honest Stage 1 draft. It moves Q5 from open to closed-at-deterministic-level, and it correctly refuses to pretend Q2 is closed. The research is exactly where the draft says it is: a specification with proved bounds, not an upscaler and not a proven invention.
