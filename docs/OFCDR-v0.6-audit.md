# OFCDR v0.6 — Audit of Stage 2A Robust-Control / Set-Membership Audit

**Date:** 2027-01-01
**Material audited:** `OFCDR_v0.6_stage2A_robust_set_membership_audit.md` (249 lines), read as a file.

## Theorem 8 — PROVEN, and it is the most useful result in v0.6

\(\sup_{\|\Delta\|\le\rho}\|(A_0+\Delta)z\|=\|A_0z\|+\rho\|z\|\) for both spectral and Frobenius balls. The rank-one extremiser \(\Delta_*=\rho u z^T/\|z\|\) is correct, attains the bound, and has equal spectral and Frobenius norm \(\rho\), so one construction settles both balls. Edge cases \(z=0\), \(A_0z=0\) handled. Corollary 8.1 (collapse to norm cap under \(A_0z=0\)) and Corollary 8.2 (relaxed form \(\|A_0z\|+\rho\|z\|\le\tau\)) both follow correctly.

Research consequence correctly drawn: an unstructured matrix ball gives the adversary a rank-one perturbation aligned with \(z\), so the certificate carries no directional information. **Physically structured family or nothing.** This theorem permanently closes one tempting shortcut and should be cited whenever the family is specified.

One extension worth recording: the same collapse holds for any uncertainty set containing all rank-one matrices \(\rho u v^T\) with \(\|v\|=1\) — e.g. entrywise box uncertainty scaled appropriately does *not* contain them all, which is precisely why entrywise/kernel-support structure retains discrimination. The boundary between collapsing and non-collapsing uncertainty sets is itself a clean characterisation question for Stage 2A item 3.

## Classifications — correct

- Set-membership reading (z as parameter, zero-centred output balls, W-nearest selection): correct as classification, correctly not claimed as identity with classical identification. Walter & Piet-Lahanier citations are the right anchors.
- \(\mu\)-analysis: REJECT direct equivalence, ADAPT structured-uncertainty discipline. Correct — singularity predicate ≠ forward-response bound.
- Sharma–Trussell as closest predecessor, formula not identical: correct, and the displayed STLS characterisation \(\|Hx-g\|^2-\frac{\nu}{\tau}\|x\|^2-\nu\le0\) is consistent with the joint error-in-variables definition (minimising \(\tau\|E\|_F^2+\|\eta\|^2\) subject to \(Ex-\eta=g-Hx\) gives exactly that inequality).

## One flag: STLS convexity needs its hypothesis checked

The document says Sharma–Trussell "establish convexity" of these sets. The STLS defining function \(\|Hx-g\|^2-\frac{\nu}{\tau}\|x\|^2-\nu\) has Hessian \(2(H^TH-\frac{\nu}{\tau}I)\), which is indefinite whenever \(\nu/\tau\) exceeds the smallest eigenvalue of \(H^TH\) — the generic case for a blur operator, whose high-frequency eigenvalues approach zero. A sublevel set of an indefinite quadratic is not convex in general. So either the original paper proves convexity under an extra condition (e.g. restriction to a subspace/band, or \(\nu/\tau\) below a threshold), or convexity holds for a different one of their sets (the known-blur residual set \(S_v\) is convex trivially), or the claim needs correction. **Status: UNVERIFIED until the 1996/1997 text is checked line by line** — which is already Stage 2A item 1. This matters beyond pedantry: if STLS sets are nonconvex in the regime of interest, OFCDR's guaranteed-convex family intersection is a genuine *structural* difference from the closest predecessor, and that difference should be stated precisely rather than smoothed over.

## Status

Stage 2A narrowed, not closed — agreed. Novelty UNVERIFIED. Next gates as listed: Sharma–Trussell line-by-line (including the convexity hypothesis above), explicit structured family specification, robust counterpart / certified bound for that family, structured-literature search, Q1 kept separate. The defensible contribution shape is now clear: structured-family certificate + falsifiable measured advantage, or nothing.
