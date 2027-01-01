# OFCDR v0.10 — Q1 Candidate 3: Family-Agreement Detail

**Date:** 2027-01-01
**Order:** owner "thamte baron korchi" (stopping is forbidden); research continues until novelty/invention. Candidate 2 (least-visible) rejected in Stage 4 Report 1. This document formalises candidate 3 before implementation, with pre-registered rejection criteria.

## 1. Idea

Least-visible detail failed because invisibility is anti-correlated with truth. Invert the principle: true detail, had the degradation been \(A_\phi\) instead of \(A_0\), would have produced a *specific pattern* of responses across the family — decaying with blur width at rates set by its spectrum (Theorem 6 mechanism). Candidate 3 chooses detail whose family-response pattern matches the pattern predicted from the observed spectrum, subject to the certificate cap.

## 2. Rule

Let \(E_j\) be band energies (spectral continuation, v0.9, or oracle in ablation). Predicted response at family member \(\phi=(s,\theta)\):
\[
\hat r(\phi)^2=\sum_j E_j^2\,\bar g_j(s)^2,
\]
\(\bar g_j(s)\) the mean Gaussian gain \(e^{-s^2\|\omega\|^2/2}\) over band \(B_j\) aliasing into the observed lattice (computable exactly per band). Choose
\[
z^\star=\arg\min_z\ \sum_{\phi\in\Phi_g}\bigl(\|A_\phi z\|_2-\hat r(\phi)\bigr)^2
+\lambda\,\mathcal P(z)
\quad\text{s.t.}\quad
\|A_0z\|\le\sigma_\eta,\ \|P_{B_j}z\|=E_j,\ \rho_\Phi(z)\le\tau,
\]
\(\Phi_g\) a family grid, \(\mathcal P\) a phase-coherence penalty anchoring detail phase to the LR gradient field (exact form to be audited against phase-congruency prior art before adoption; v1 experiment runs \(\lambda=0\) ablation first).

**Existence:** compact feasible set, continuous objective — minimiser exists when feasible. PROVEN modulo per-band feasibility (v0.9).
**Non-uniqueness / solver:** nonconvex (band-energy spheres, response matching). No solver guarantee claimed; projected-gradient implementation is approximate evidence only. UNVERIFIED as algorithm.
**Prior art to audit before any claim:** response-pattern matching resembles spectral-consistency / degradation-consistency losses in blind SR; exact equivalence UNVERIFIED until searched. No novelty claimed.

## 3. Pre-registered rejection criteria

Same Stage 4 protocol (natural + line-art, \(s_0=0.8\), \(s_{\text{true}}=1.2\), equal \(\tau\)):
- M4 (candidate 3, oracle \(E_j\), \(\lambda=0\)) must beat M0 on both classes, else candidate 3 rejected in this form.
- Beating M0 only with oracle sign/phase does not count; sign must come from the rule (phase anchor or response pattern), not ground truth.
- If M4 beats M0 but not M2-with-good-generator baselines added later, advantage is recorded as generator-only, certificate contribution unproven.
