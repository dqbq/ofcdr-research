# OFCDR v0.4 + v0.4.1 — Full Audit

**Date:** 2027-01-01
**Materials audited as files:** `OFCDR_v0.4_stage2_q2_extension.md` (444 lines), `OFCDR_v0.4.1_audit_patch.md` (105 lines), `ofcdr_v04_stage3_smoke.py` (137 lines), `ofcdr_v04_stage3_smoke_vectorized.py` (146 lines).
**Execution:** no code was run locally (standing law: GitHub Actions CI is the judge). Script audit is static/analytic. Numerical PASS claims in the document remain **UNVERIFIED** until a CI run on the exact files.

---

## 1. Theorem 7 — now audited: PROVEN

The full statement was supplied this time, and it is correct.

**Lemma 2 (Lipschitz bound).** \(f_d(s)=\|DH_sd\|_2\), \(H_s\) the periodic Gaussian with multipliers \(e^{-s^2\|\omega_\ell\|^2/2}\). Then \(\|H'_u\|_{2\to2}=\max_\ell u\|\omega_\ell\|^2 e^{-u^2\|\omega_\ell\|^2/2}\) — correct, since \(F\) is unitary and the multiplier derivative is \(-u\|\omega_\ell\|^2 e^{-u^2\|\omega_\ell\|^2/2}\). The FTC step \(\|H_s-H_t\|\le|s-t|\sup_{u\in I}\|H'_u\|\) and the reverse-triangle step are both valid. Hence \(|f_d(s)-f_d(t)|\le L_I\|d\|\,|s-t|\) with \(L_I\) as defined. **PROVEN.**

**Theorem 7 (grid enclosure).** Grid includes endpoints, spacing \(\le h\), every \(s\in I\) within \(h/2\) of a grid point, so \(m_h\le M_d\le m_h+\tfrac12L_I\|d\|h\). **PROVEN.** The computation of \(L_I\) by clamping \(1/r\) to \(I\) is correct: \(g_r(s)=sr^2e^{-s^2r^2/2}\) increases to \(s=1/r\), decreases after.

**Scope honesty:** the document itself states the exact-arithmetic limitation, the floating-point warning, and the list of what is not covered (kernel shape, phase, spatially varying blur, nonperiodic boundaries, megapixel cost, \(\tau\) selection). All correct. One sharpening: the enclosure slack \(\tfrac12L_I\|d\|h\) is *absolute*, so for large \(\|d\|\) the grid must refine proportionally; the certificate's cost scales with detail norm, which interacts with the norm cap \(D\) — with \(\|d\|\le D\) the worst-case grid size for tolerance \(\varepsilon\) is \(O(L_I D/\varepsilon)\) evaluations. Worth stating in v0.5 because it ties Q2 cost to the Q3 budget choice.

**Lemma 1 (family response is a seminorm) — PROVEN**, proof correct, kernel = common null space correct. The document correctly refuses to claim seminorms are new.

**Theorem 6 — PROVEN** (already independently derived in the partial audit; the document's proof matches).

## 2. Script audit (static, no execution)

Both scripts implement the same checks; the vectorized version batches FFTs over widths and is mathematically identical in what it computes. Findings:

1. **Formulas correct.** Frequencies \(2\pi\cdot\text{fftfreq}(8)\), multipliers \(e^{-(sw)^2/2}\), even-index selection, detail construction, exact response, exact peak \(\sqrt{s_0^2+\ln(b/a)/(b-a)}\), derivative bound with \(1/w\) clamping and \(\|D\|=1\) — all match the document.
2. **Assertions are meaningful but loose by design.** Null residual \(<2\times10^{-12}\), peak-location error \(<2\times10^{-5}\) (grid spacing there is \(\approx1.5\times10^{-5}\), so this is essentially "argmax within ~1 grid cell"), dense-vs-upper slack asserted with \(2\times10^{-10}\) fudge. These check implementation sanity, not the theorems — the document says exactly this. Correct framing.
3. **The dense grid is a comparator, not a proof** — labelled as such in output. Correct.
4. **Seed fixed** (`default_rng(20270101)`), so the 25-vector check is reproducible. Good.
5. **Minor:** `response_batch` materialises a \(60001\times8\) complex array — fine at this size, would not scale; irrelevant for a smoke test, but Stage 3 exhaustive work should stream or chunk. Also `assert` statements vanish under `python -O`; CI should run without `-O` or convert to explicit checks. Record both for the CI workflow.
6. **Execution verdict: UNVERIFIED.** The document's reported numbers (residuals \(\sim10^{-16}\), \(L_I=1.9054\ldots\), min slack \(0.0512\ldots\)) are consistent with the formulas — e.g. slack scale \(\tfrac12\cdot1.905\cdot\|d\|\cdot0.025\) with \(\|d\|\approx2.8\) gives \(\approx0.067\), compatible with the reported minimum \(0.0512\) — but consistency is not reproduction. CI run on the exact files is the verdict, per standing law and the owner's own statement.

## 3. v0.4.1 patch — correct

Notation \(\sigma\to\sigma_\eta\): applied cleanly, singular-value notation preserved. Lemma 3 (\(B_k\) bound): proof correct, sharper intermediate bound \(\|A_k-A_0\|\|R_0y\|\) retained, tightness correctly labelled DISPROVEN as universal, quality/novelty inference correctly labelled DISPROVEN. No claim added beyond what is proved.

## 4. Prior-art section — fair, with two notes

The table and REJECT classifications are honest and match my independent spot-checks (Vella–Mota, Sharma–Trussell, Blanke et al. verified directly in the partial audit). Notes:

- Vella & Mota is cited as 2020 (arXiv) in v0.4; journal version is IEEE TIP 2021. Either is defensible; cite both to avoid confusion.
- The candidate remainder is stated correctly: correction-only family certificate \(\sup_\phi\|A_\phi z\|\le\tau\) with baseline-relative measurement and continuous-parameter supremum enclosure. The document itself notes this is "expressible as a standard robust seminorm constraint" — that sentence is the most important one in the prior-art section. Semi-infinite programming and robust set-membership estimation are exactly where an equivalent formulation would live if it exists. Stage 2 is not complete until those are compared formula by formula, as the document's own §6 orders.

**Novelty: UNVERIFIED.** Agreed, unchanged.

## 5. Status and next order

Proved core after v0.4.1: bounded-noise certified projection with conditioning budget; \(B_k\) mismatch lemma; interior-maximum aliasing theorem; Lipschitz grid enclosure for scalar Gaussian blur on finite periodic grids; family response as seminorm with common-null-space kernel.

Still blocking, in the owner's order: (1) this audit — done; (2) formula-level prior-art equivalence (semi-infinite / robust set-membership first); (3) Stage 3 exhaustive verification via CI, not local runs; (4) Q1 detail-generation principle — the largest gap, untouched by all of v0.1–v0.4.1, which only *control* a proposed correction.

On Q1, the honest framing for the next research step: every candidate detail source must be stated as mathematics before implementation, and each known family (variational energies, self-similarity/patch recurrence, sparsity dictionaries, learned generators) carries its own prior art that Stage 2 must audit *before* adoption, under the no-copying rule. The question "can a rule generate correct detail, not only control wrong detail" is the right question; nothing in the current specification answers it, and the specification correctly does not pretend otherwise.
