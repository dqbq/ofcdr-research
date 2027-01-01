# OFCDR v0.7 — Next Steps Executed: 1989 Audit, Structured Family, Certificate, Q1 Programme

**Date:** 2027-01-01
**Order executed:** owner instruction "next koro sob nije koro" — all four next steps advanced by brainGAS: (1) Combettes–Trussell 1989 audit, (2) structured operator family definition, (3) robust certificate derivation, (4) Q1 detail-generation programme. Claims labelled PROVEN / DISPROVEN / CONJECTURE / UNVERIFIED. No novelty claimed. No code run (CI law).

---

## 1. Combettes–Trussell 1989 — scoped audit

**Paper:** P. L. Combettes, H. J. Trussell, "Methods for digital restoration of signals degraded by a stochastic impulse response," IEEE Trans. Acoust., Speech, Signal Processing 37(3), 393–401, March 1989. DOI 10.1109/29.21706. Verified bibliographically (Crossref/OpenAlex).

**What it does (from abstract and from Sharma–Trussell 1996's own description of it):** extends digital restoration methods to stochastic blurring; in set-theoretic terms, the known-blur noise sets are *enlarged* to incorporate the additional uncertainty from inaccurate blur knowledge. Sharma–Trussell 1996, describing this predecessor [11]: "The modifications in [11] were primarily enlargements of the sets based on noise statistics, to incorporate the additional uncertainties introduced by inaccurate knowledge of the blur." Their 1996 paper then presents its error-in-variables sets as *new* sets replacing those enlargements.

**Classification:** the 1989 approach is an enlarged residual set of the form, schematically,
\[
S=\{x:\|g-\bar Hx\|_2\le\delta_{\text{enlarged}}\},
\]
with the radius inflated to absorb blur uncertainty statistically. It is **not** a per-operator family budget \(\sup_\phi\|A_\phi z\|\le\tau\) on a correction, and not an intersection over an explicit operator family. **Verdict: related predecessor, not equivalent — PROVEN at the level of the sources checked** (abstract + successor paper's description). Full-text line-by-line audit remains UNVERIFIED (paper not open-access in this check), but the successor authors' own characterisation is strong evidence for the classification.

**Lineage now closed at scoped level:** 1984 feasible solution → 1989 enlarged sets for stochastic blur → 1996/97 error-in-variables STLS sets (conditional convexity, not used in full in experiments) → OFCDR family-budget intersection (unconditional convexity, different formula). Broad concept prior art; exact OFCDR combination still not found; novelty UNVERIFIED.

## 2. Structured operator family — precise definition

Theorem 8 forbids unstructured balls. Define the family physically. On a periodic 2-D grid, factor-2 decimation \(D\) (even lattice), blur kernel \(k\) with finite support \(\Omega_r=\{-r,\dots,r\}^2\), subpixel phase \(\theta\in[0,2)^2\) (in HR samples), operator
\[
A_{k,\theta}=D\,S_\theta H_k,
\]
\(H_k\) periodic convolution with \(k\), \(S_\theta\) Fourier phase shift \(e^{-i\theta\cdot\omega}\).

Kernel class \(\mathcal K\): \(k\ge0\), \(\sum k=1\), support in \(\Omega_r\), **plus** second-moment bound \(\sum_j\|j-\bar\jmath\|^2k_j\le s_{\max}^2\) and centroid bound \(\|\bar\jmath\|\le c_{\max}\) (centroid absorbed into \(\theta\) if preferred). Primary operator \(A_0=A_{k_0,\theta_0}\) with \(k_0\) a discretised Gaussian.

## 3. Certificate — two exact reductions and one warning

### Theorem 9 (convex-hull reduction) — PROVEN
For fixed \(z\), \(A\mapsto\|Az\|_2\) is convex in \(A\). Hence for any set of operators \(\mathcal A\),
\[
\sup_{A\in\operatorname{conv}\mathcal A}\|Az\|_2=\sup_{A\in\mathcal A}\|Az\|_2.
\]
*Proof:* \(\|\sum_i\lambda_iA_iz\|\le\sum_i\lambda_i\|A_iz\|\le\sup_i\|A_iz\|\); reverse inclusion trivial. ∎

**Consequence A (warning):** nonnegativity + normalisation + finite support alone collapse. That kernel class is the simplex \(\operatorname{conv}\{\delta_j:j\in\Omega_r\}\), so
\[
\sup_{k\ge0,\sum k=1,\operatorname{supp}\subseteq\Omega_r}\|DH_kz\|=\max_{j\in\Omega_r}\|DS_jz\|,
\]
the worst case is a pure shift — no blur at all. A family that includes delta kernels certifies against *no blur*, which is far stronger than intended and would strangle detail. **DISPROVEN as a useful family** (same disease as Theorem 8, milder form). The moment/centroid constraints in §2 are therefore not decoration; they are what keeps the family honest. With a second-moment cap the feasible kernel set is a convex polytope whose vertices are sparse kernels (support \(\le\) number of active constraints + 1, by basic-feasible-solution theory) — the supremum is attained at such a vertex, but enumerating vertices is combinatorial. Tractable certificate needs the parametric route below.

**Consequence B (parametric family works):** take \(\mathcal A=\{A_{s,\theta}:s\in[s_{\min},s_{\max}],\ \theta\in[0,2)^2\}\) with Gaussian \(k_s\). By Theorem 9, certifying over \(\operatorname{conv}\mathcal A\) (all mixtures of such blurs/phases — a strictly larger, physically plausible class) costs exactly the same as certifying over \(\mathcal A\). The continuum supremum over \((s,\theta)\) is enclosed by the Theorem 7 method extended to two parameters: response \(f(s,\theta)=\|DS_\theta H_sz\|\) is Lipschitz in each argument,
\[
\Bigl|\frac{\partial f}{\partial s}\Bigr|\le L_I\|z\|,\qquad
\Bigl|\frac{\partial f}{\partial\theta_i}\Bigr|\le \omega_{\max}\|z\|,
\]
since \(\partial_{\theta_i}\) multiplies Fourier mode \(\omega\) by \(-i\omega_i\), operator norm \(\max_\ell|\omega_{\ell,i}|\le\pi\) on the HR grid. Grid enclosure slack \(\tfrac12(L_Ih_s+2\pi h_\theta)\|z\|\) (two phase coordinates), evaluation count \(O\!\bigl(\frac{|I|L_ID}{\varepsilon}\cdot\frac{2\pi D}{\varepsilon}\bigr)\)-type scaling with \(\|z\|\le D\). **PROVEN** (same proof pattern as Theorem 7; constants stated). Phase is the expensive direction: \(\omega_{\max}=\pi\) is large, so phase certification to tight \(\varepsilon\) is costly — a real, measurable design constraint, recorded honestly.

**Design rule extracted:** family = convex hull of a *parametric* physically-meaningful generator set (Gaussian widths × phases, optionally motion-blur segments, anisotropic Gaussians). Convex mixtures come free by Theorem 9; delta/shift extremes must be excluded by the generator choice, not by hoping.

## 4. Q1 — detail-generation programme (no architecture adopted)

Q1 remains open; nothing below is adopted or claimed new. Candidate mathematical rules, each requiring its own prior-art audit before use:

1. **Spectral continuation (candidate, CONJECTURE):** estimate the radial power spectrum of \(x\) from \(y\) on observed frequencies, extrapolate the decay law into the null-space band, and choose detail \(z\in\ker A_0\) whose spectrum matches the extrapolated law while maximising a phase-coherence functional tied to LR edges. Prior art to audit: spectral extrapolation / Papoulis–Gerchberg, power-spectrum priors in SR. Risk: spectrum determines energy, not phase; wrong phase = plausible texture, wrong detail.
2. **Self-consistency under the family (candidate, CONJECTURE):** choose \(z\) minimising \(\rho_\Phi(z)\) subject to a fixed detail-energy/spectral target — detail that is *least visible to every plausible degradation* while carrying prescribed energy. This uses OFCDR's own certificate as the generator's objective, which no audited predecessor does; but "least visible" may mean "least true" — needs the Stage 4 mismatch experiment to kill or keep it.
3. **Variational / patch-recurrence / sparse / learned:** known families, heavy prior art, adopt only after audit and only if 1–2 fail their rejection tests.

**Rejection criteria pre-registered:** a Q1 rule is rejected if, under operator mismatch, certified detail from that rule does not beat (a) zero detail and (b) Vella–Mota-style TV-TV post-processing on ground-truth error, at equal certificate budget \(\tau\). No rule, no network: a learned generator is admissible only as an implementation of a stated mathematical rule that passed this test in non-learned form first.

## 5. Status

Proved core grows: Theorems 6, 7, 8, 9; \(B_k\) lemma; conditional-convexity correction. Lineage audit scoped-closed. Structured family defined with collapse warnings. Certificate: parametric Gaussian×phase with convex mixtures free, phase cost quantified. Q1: two candidate rules stated as conjectures with rejection criteria, none adopted. Novelty UNVERIFIED. Next: Stage 3 exact-file CI; Q1 candidate 2 formalisation (it is the only candidate using OFCDR's own machinery); measurable-advantage experiment design against Vella–Mota baseline.
