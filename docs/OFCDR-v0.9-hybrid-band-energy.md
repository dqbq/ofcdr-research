# OFCDR v0.9 — Hybrid Q1: Band Energies from Spectral Continuation, Detail from Family Self-Consistency

**Date:** 2027-01-01
**Status:** formalisation only. No architecture adopted, no novelty claimed, no empirical result.

## 1. The hybrid rule

Partition HR frequencies into radial bands \(B_1,\dots,B_J\) (observed band \(B_0\) excluded). For each band, a target energy \(E_j\ge0\) is supplied by spectral continuation (§2). Detail is then

\[
z^\star=\arg\min_z\ \rho_\Phi(z)
\quad\text{s.t.}\quad
\|A_0z\|_2\le\sigma_\eta,\quad
\|P_{B_j}z\|_2=E_j\ \forall j,\quad
\|z\|_2\le D,
\]

\(P_{B_j}\) the Fourier band projector. Candidate 1 decides *how much* detail per band; candidate 2 decides *which* detail — the least family-visible one carrying those energies. Admissible only if \(\rho_\Phi(z^\star)\le\tau\); else scale all \(E_j\) down by \(\tau/\rho_\Phi(z^\star)\) (homogeneity, Proposition 11).

**Existence:** compact feasible set (band-energy spheres × consistency ball), continuous objective — minimiser exists when feasible; feasibility needs each \(E_j\) attainable under \(\|A_0z\|\le\sigma_\eta\), guaranteed if bands lie in \(\ker A_0\) directions (true for pure aliasing bands at factor 2, approximate otherwise — check per band, report infeasible bands rather than silently relaxing). PROVEN modulo the feasibility check.

## 2. Spectral continuation for \(E_j\) — stated, not trusted

Fit radial power law \(\hat S(\omega)=c\|\omega\|^{-\alpha}\) to observed-band spectrum of \(R_0y\) (least squares in log–log, robust variant to be specified), extrapolate into \(B_j\), set \(E_j^2=\sum_{\omega\in B_j}\hat S(\omega)\). Prior art: power-spectrum extrapolation and Papoulis–Gerchberg-type band extrapolation are established; **REJECT as novelty**, retain only as an energy estimator. Failure modes: non-power-law spectra (text, line art — the owner's own stickman domain is exactly this), anisotropic structure, spectrum of \(R_0y\) already distorted by \(A_0\)'s null-space removal. Each is a named rejection risk in the Stage 4 protocol: hybrid must beat M0/M1 under mismatch on both natural patches *and* line-art-like synthetic images, or the energy estimator is rejected even if candidate 2 survives with oracle \(E_j\) (oracle-energy ablation included in protocol to separate the two candidates' verdicts).

## 3. Phase rule — still missing, stated plainly

Band energies + least-visibility do not determine phase. Until a phase rule is stated mathematically (candidate: phase coherence with LR gradient field, audited against phase-congruency prior art before adoption), M3 in the experiment protocol runs with minimiser phase as-is and the phase-ambiguity failure mode is expected to show in ground-truth error. That is a designed-in falsification path, not an oversight.

## 4. Status

Hybrid formalised; existence proven modulo per-band feasibility; energy estimator classified prior art with named failure modes; phase rule absent. Next: Stage 4 experiment implementation in CI (synthetic ground truth, M0–M3, oracle-energy ablation), per v0.8 protocol rejection criteria.
