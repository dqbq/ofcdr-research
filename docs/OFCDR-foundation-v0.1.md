# OFCDR — Operator-Family Certified Detail Reconstruction

## Foundational Mathematical Specification v0.1

**Status:** Research foundation. No model exists yet. No novelty is claimed.
**Working name only:** OFCDR is a label for this research direction, not the name of a proven invention.
**Rule of this research:** equation first, proof second, counterexample third, algorithm fourth, neural network last.
**Date:** 2027-01-01

Every claim in this document carries one of four labels:

- **PROVEN** — proved here from stated assumptions, or a standard result whose proof is reproduced.
- **DISPROVEN** — a counterexample in this document kills the claim as stated.
- **CONJECTURE** — believed plausible, not proved, must survive testing.
- **UNVERIFIED** — not yet checked against the literature or experiment; "not found" never means "novel".

---

## 1. The problem, stated exactly

An image upscaler receives a low-resolution (LR) image and must produce a
high-resolution (HR) image. Write the HR image as a vector \(x \in \mathbb{R}^n\)
(all pixels, all channels, flattened) and the LR image as \(y \in \mathbb{R}^m\),
with \(m < n\). For a \(256 \times 256\) image upscaled to \(1024 \times 1024\),
one channel gives \(m = 65{,}536\) and \(n = 1{,}048{,}576\): the output has
sixteen times as many numbers as the input.

The LR image was produced from the HR image by some degradation process —
blur, sampling, downscaling, compression. Model that process, as a first
approximation, as a linear operator \(A \in \mathbb{R}^{m \times n}\):

\[
y = A x
\]

The fundamental difficulty is visible directly from the dimensions. The map
\(A\) sends a higher-dimensional space to a lower-dimensional one, so it
cannot be injective: its null space (kernel)

\[
\ker A = \{ d \in \mathbb{R}^n : A d = 0 \}
\]

has dimension at least \(n - m > 0\). Every vector \(d \in \ker A\) is
*invisible detail*: adding it to \(x\) changes the HR image but does not
change the LR observation at all, because \(A(x + d) = Ax + Ad = y\).
Therefore \(y\) never determines \(x\) uniquely. The set of all HR images
consistent with one LR image is the affine space \(x_0 + \ker A\) for any
particular solution \(x_0\).

This is not an engineering limitation; it is linear algebra. **PROVEN**
(rank–nullity theorem). Super-resolution is therefore never "recovering the
lost detail" in the literal sense. It is *choosing* one element of
\(x_0 + \ker A\) — choosing what invisible detail to invent — and the whole
research question is: **by what mathematical rule should that choice be made,
and what guarantee can the rule certify?**

Existing upscalers (SRCNN, EDSR, Real-ESRGAN and their descendants) answer
this question with a learned network: the rule is whatever the training data
taught. This research refuses to copy those architectures. It asks for a rule
that is stated as mathematics first, proved where possible, and only later
implemented — with a network, if at all, as the last step.

---

## 2. The range–null decomposition (known mathematics, not our invention)

Fix a primary degradation operator \(A_0 \in \mathbb{R}^{m \times n}\) that we
*assume* describes how the LR image was made, and assume \(A_0\) has full row
rank \(m\). Define its right inverse

\[
R_0 = A_0^{T} (A_0 A_0^{T})^{-1} \in \mathbb{R}^{n \times m},
\qquad\text{so that}\qquad A_0 R_0 = I_m .
\]

\(R_0 y\) is the minimum-norm HR image consistent with \(y\): among all
\(x\) with \(A_0 x = y\), it is the one closest to zero. Intuitively it is a
smooth, detail-free upscale — everything the observation *forces*, and
nothing more.

Define the complementary operator

\[
P_0 = I_n - R_0 A_0 .
\]

\(P_0\) is the orthogonal projector onto \(\ker A_0\). Three facts, each
**PROVEN** by direct computation:

1. \(A_0 P_0 = A_0 - A_0 R_0 A_0 = A_0 - A_0 = 0\). Everything in the image
   of \(P_0\) is invisible to \(A_0\).
2. \(P_0^2 = P_0\) and \(P_0^{T} = P_0\). It is a genuine orthogonal
   projection: applying it twice changes nothing the second time.
3. Every HR image splits uniquely and orthogonally as
   \(x = R_0 A_0 x + P_0 x\): a *range part* \(R_0 A_0 x\), completely
   determined by the observation, plus a *null part* \(P_0 x\), completely
   invisible to it.

So any reconstruction whatsoever can be written as

\[
\hat{x} = R_0 y + d, \qquad d \in \ker A_0,
\]

and the entire freedom — the entire invention — lives in the choice of the
detail vector \(d\). The range part is not a design decision. The detail is.

**Prior-art warning, stated plainly:** this decomposition is classical
linear algebra and is already used in super-resolution research. Wang, Hu,
Yu and Zhang, "GAN Prior Based Null-Space Learning for Consistent
Super-Resolution" (AAAI 2023, arXiv:2211.13524), learn only the null-space
component while fixing the range-space part, exactly to guarantee
\(A\hat{x} = y\). Range–null decomposition also appears in diffusion-based
restoration (DDNM and relatives). **Therefore the decomposition, and
observation consistency by projection, are prior art. They are not, and must
never be presented as, our discovery. PROVEN as prior art** (the AAAI 2023
paper was checked directly for this document; the DDNM line is
**UNVERIFIED** here and must be read before any comparison is published).

---

## 3. The OFCDR hypothesis

The proposal under study adds one idea on top of the decomposition. A detail
vector \(d\) is invisible to the *assumed* operator \(A_0\), but the true
degradation that produced \(y\) is never known exactly. Perhaps the blur was
slightly wider, the sampling grid shifted by half a pixel, the downscale
kernel different. Under a slightly different operator \(A_k\), the same
detail \(d\) may stop being invisible: \(A_k d \neq 0\). Detail that is
invisible under \(A_0\) but loudly visible under every nearby \(A_k\) is
*unstable* detail — it exists only because of our exact assumption, and it is
precisely the kind of detail that turns into artefacts when the assumption is
wrong.

OFCDR's research hypothesis is:

> **Generated detail should be certified against a whole family of plausible
> degradation operators, and detail whose counterfactual response across that
> family is too large should be damped — with a mathematical bound on what
> remains.**

Formally: let \(A_1, \dots, A_K\) be alternative degradation operators, let
\(G_\theta(y)\) be some raw detail proposal (its source is an open question,
Section 7), and set \(d = P_0 G_\theta(y)\), so \(d \in \ker A_0\) by
construction. Measure the worst counterfactual response

\[
S(d) = \max_{1 \le k \le K} \| A_k d \|_2 ,
\]

choose a tolerance \(\tau > 0\), and damp the detail by

\[
\gamma(d) = \min\!\left(1,\; \frac{\tau}{S(d) + \epsilon}\right),
\qquad \epsilon > 0,
\]

giving the reconstruction

\[
\boxed{\;\hat{x} = R_0 y + \gamma(d)\, d\;}
\]

The meaning of each symbol: \(R_0 y\) is the forced, detail-free upscale;
\(d\) is the invented detail, already invisible to \(A_0\); \(S(d)\) is how
much that detail would disturb the observation if the degradation had been
any of the alternatives; \(\gamma(d) \in (0, 1]\) is a shrink factor that
leaves stable detail alone and pulls unstable detail back; \(\tau\) is the
budget of counterfactual disturbance we are willing to certify.

**Status of the hypothesis itself: CONJECTURE.** That damping by
counterfactual response improves real image quality, or generalises better to
unknown degradations than existing consistency methods, is not proved by
anything in this document. The theorems below prove only that the damping
rule delivers the bound it promises. Whether the bound is worth having is the
empirical and theoretical question the research must answer.

---

## 4. What is actually proved

### Theorem 1 — Primary observation preservation. PROVEN.

*Assumptions:* \(A_0\) full row rank; \(R_0, P_0\) as defined; \(d = P_0
G_\theta(y)\) for an arbitrary proposal \(G_\theta(y)\); \(\gamma(d)\) any
real number.

*Claim:* \(A_0 \hat{x} = y\).

*Proof:* \(A_0 \hat{x} = A_0 R_0 y + \gamma(d) A_0 P_0 G_\theta(y)
= I_m y + \gamma(d) \cdot 0 = y\). ∎

Note what this theorem does and does not say. It says the reconstruction,
degraded by the assumed operator, returns the input exactly — no drift in
structure or colour *as measured by \(A_0\)*. It says nothing about whether
\(\hat{x}\) looks like the true \(x\). And it is, as Section 2 warned, the
same guarantee null-space methods already provide. It is a floor, not a
contribution.

### Theorem 2 — Counterfactual detail bound. PROVEN.

*Assumptions:* as above, with \(\gamma(d) = \min(1, \tau/(S(d)+\epsilon))\).

*Claim:* for every alternative operator \(A_k\),

\[
\| A_k \hat{x} - A_k R_0 y \|_2 \le \tau .
\]

*Proof:* \(A_k \hat{x} - A_k R_0 y = \gamma(d) A_k d\), so its norm is
\(\gamma(d) \|A_k d\|_2 \le \gamma(d) S(d)\). If \(\gamma(d) = 1\) then
\(\tau/(S(d)+\epsilon) \ge 1\), so \(S(d) + \epsilon \le \tau\) and
\(\gamma(d) S(d) = S(d) < \tau\). If \(\gamma(d) < 1\) then
\(\gamma(d) S(d) = \tau S(d)/(S(d)+\epsilon) < \tau\). Either way the bound
holds. ∎

Read the claim carefully, because its exact wording is where honesty lives.
The bound controls the disturbance *caused by the detail*, measured against
the baseline \(A_k R_0 y\) — what alternative operator \(A_k\) would see in
the detail-free upscale. It does **not** claim \(\|A_k \hat{x} - y\| \le
\tau\). In general \(A_k R_0 y \neq y\): if the true degradation was \(A_k\)
rather than \(A_0\), even the detail-free baseline does not reproduce \(y\).
The honest total statement is the corollary below.

### Corollary 2.1 — Total counterfactual error. PROVEN.

Define the baseline mismatch \(B_k = \| A_k R_0 y - y \|_2\). Then by the
triangle inequality,

\[
\| A_k \hat{x} - y \|_2 \;\le\; B_k + \tau .
\]

The term \(B_k\) is not under our control — it is the price of having assumed
\(A_0\) — and no choice of detail rule can remove it, because it is present
even at \(d = 0\). OFCDR certifies only that the *invented* part adds at most
\(\tau\) on top of that unavoidable mismatch. Any presentation of Theorem 2
that omits \(B_k\) overstates the guarantee.

### Corollary 2.2 — Covering bound for an unseen operator. PROVEN.

Suppose the true operator \(A^{*}\) is not in the family, but some member
\(A_k\) approximates it: \(\| A^{*} - A_k \| \le \delta\) in operator norm.
Then

\[
\| A^{*} (\gamma(d) d) \|_2 \;\le\; \tau + \delta \, \gamma(d) \| d \|_2 .
\]

*Proof:* \(\|A^{*} \gamma d\| \le \|A_k \gamma d\| + \|(A^{*}-A_k)\gamma d\|
\le \tau + \delta \gamma \|d\|\). ∎

This corollary exposes a design requirement the original proposal missed:
the certificate degrades with \(\|d\|\). A huge detail vector can satisfy
the family bound while responding strongly to a slightly-off-family
operator. **A norm cap on the detail, \(\|d\| \le D_{\max}\), is therefore
part of the method, not an afterthought.** With the cap, the unseen-operator
response is at most \(\tau + \delta D_{\max}\), a real certificate over a
\(\delta\)-neighbourhood of the family.

---

## 5. Counterexamples and limitations — where the proposal breaks

A research direction earns trust by publishing its own failure modes first.
Each item below is a concrete obstruction, not a vague worry.

### 5.1 The certificate cannot see common-null-space hallucination. DISPROVEN claim: "certified detail is trustworthy detail."

Suppose \(d \neq 0\) lies in the common null space
\(\ker A_0 \cap \ker A_1 \cap \dots \cap \ker A_K\). Then \(S(d) = 0\),
\(\gamma(d) = 1\), and the detail passes certification at full strength — yet
\(d\) could be arbitrary nonsense: a face in the clouds, text that was never
there. The certificate measures *stability across degradations*, never
*truth*. Any version of OFCDR that markets certification as correctness is
false, and this counterexample is the proof. The larger the family, the
smaller the common null space — but for any finite family of downscaling
operators it remains enormous, because each \(A_k\) only constrains \(m\) of
\(n\) dimensions.

### 5.2 The global scalar \(\gamma\) punishes innocent detail.

\(\gamma(d)\) is one number for the whole image. Construct \(d = d_1 + d_2\)
where \(d_1\) is detail in the left half of the image, stable under every
\(A_k\), and \(d_2\) is detail in the right half with a huge counterfactual
response. Then \(S(d)\) is huge, \(\gamma(d)\) is tiny, and the good detail
\(d_1\) is damped to near zero because of its neighbour. One unstable region
flattens the whole image. **The global-scalar form is therefore a first
draft, not the method.** Section 6 states the repair and its own difficulty.

### 5.3 The \(\epsilon\) in \(\gamma\) shrinks even certified detail.

If \(S(d) = \tau\) exactly — detail precisely at budget — then
\(\gamma(d) = \tau/(\tau + \epsilon) < 1\): detail that already satisfies
the bound is damped anyway, for no reason except numerical caution. The
cleaner rule

\[
\gamma^{*}(d) = \min\!\left(1,\; \frac{\tau}{S(d)}\right)
\quad (S(d) > 0), \qquad \gamma^{*}(d) = 1 \quad (S(d) = 0)
\]

satisfies \(\gamma^{*}(d) S(d) \le \tau\) with equality allowed, and leaves
in-budget detail untouched. **PROVEN** by the same case split as Theorem 2.
The \(\epsilon\)-form should be retired in favour of \(\gamma^{*}\), with
\(\epsilon\) used only as a floating-point guard in implementation.

### 5.4 Wrong \(A_0\) means consistency to the wrong model.

Theorem 1 guarantees \(A_0 \hat{x} = y\). If the true degradation was
\(A^{*} \neq A_0\), the reconstruction is exactly consistent with a fiction.
Corollary 2.1 quantifies the damage through \(B_k\), but nothing in the
method estimates \(A_0\) from \(y\) itself. Blind degradation estimation is a
separate research problem; OFCDR v0.1 assumes \(A_0\) given and says so.

### 5.5 Noise breaks exact consistency.

Real observations are \(y = A x + \eta\) with noise \(\eta \neq 0\). Forcing
\(A_0 \hat{x} = y\) then forces the reconstruction to *reproduce the noise*
in its range part. The repair is a relaxed constraint
\(\| A_0 \hat{x} - y \|_2 \le \sigma\) with \(\sigma\) tied to the noise
level — but the moment exact projection is relaxed, Theorems 1–2 must be
re-proved in the relaxed form, and the clean decomposition of Section 2
becomes an optimisation problem. **UNVERIFIED**: the relaxed theory is not
done in this document.

### 5.6 Pixel-range clipping voids the theorems.

Images live in \([0,1]^n\). If \(\hat{x}\) leaves that cube and is clipped
back, \(A_0 \hat{x} = y\) and the \(\tau\)-bound can both fail, silently, at
exactly the bright and dark regions where clipping bites. A complete method
must either constrain \(\hat{x}\) inside the optimisation (Section 6) or
prove the detail proposal keeps \(\hat{x}\) in range. v0.1 does neither and
flags it.

### 5.7 Extreme \(\tau\) collapses the method.

\(\tau \to 0\) forces \(\gamma(d) \to 0\) whenever \(S(d) > 0\): the output
degenerates to the detail-free baseline \(R_0 y\) — certified, consistent,
and blurry. \(\tau \to \infty\) gives \(\gamma = 1\) always: no certification
at all. The method lives entirely in the choice of \(\tau\), and v0.1 offers
no principle for choosing it. A \(\tau\)-selection rule (per image? per
patch? from the noise level?) is an open question, Section 7.

---

## 6. The repair direction: from scalar damping to constrained projection

Section 5.2 showed the global scalar is too crude. The natural repair —
a separate \(\gamma_j\) per patch, via spatial masks \(M_j\) — contains a
trap worth stating as mathematics, because it is exactly where a careless
implementation would silently lose Theorem 1:

\[
d' = \sum_j \gamma_j M_j d
\]

is generally **not** in \(\ker A_0\), because masking does not preserve the
null space: \(A_0 M_j d \neq 0\) in general. Re-projecting,
\(d'' = P_0 d'\), restores Theorem 1 but mixes the patches back together, so
the per-patch bounds \(\|A_k (\gamma_j M_j d)\| \le \tau_j\) no longer imply
a bound on \(\|A_k d''\|\). Local damping and exact consistency fight each
other. **PROVEN** as an obstruction (the masking claim is a direct
computation); any local version must resolve it, not ignore it.

The principled formulation that resolves it is to stop damping and start
*projecting onto the certified set*. Define the certified detail set

\[
\mathcal{C} = \Bigl\{ d \in \ker A_0 \;:\;
\| A_k d \|_2 \le \tau_k \ \text{for all } k,\;
\| d \|_2 \le D_{\max} \Bigr\},
\]

and define the reconstruction detail as the closest certified detail to the
raw proposal:

\[
d^{*} = \arg\min_{d \in \mathcal{C}} \; \| d - d_{\text{raw}} \|_W^2 ,
\qquad \hat{x} = R_0 y + d^{*},
\]

where \(W\) is a positive-definite weighting (identity in the simplest
case; a perceptual or frequency weighting later, if justified).

What can be said already, **PROVEN**: \(\mathcal{C}\) is closed and convex
(an intersection of a subspace with ellipsoid-type sublevel sets and a
ball), it is non-empty (\(0 \in \mathcal{C}\)), and the objective is strictly
convex for \(W \succ 0\); therefore \(d^{*}\) exists and is unique. Theorems
1 and 2 hold for \(d^{*}\) by construction — membership in \(\mathcal{C}\)
*is* the certificate. Locality can enter through the weighting \(W\) and
through per-region constraints \(\| A_k M_j d \| \le \tau_{k,j}\) added to
\(\mathcal{C}\), without breaking consistency, because the constraint
\(d \in \ker A_0\) is never relaxed.

What is **CONJECTURE**: that this constrained projection preserves visibly
more good detail than scalar damping at the same certificate level, and that
it can be computed fast enough to matter. What is **UNVERIFIED**: whether
this formulation, or anything equivalent, already exists in the literature
under another name. Constrained reconstruction with operator-family bounds
smells like robust inverse-problems territory; the novelty audit (Section 8)
must search there before any claim is made. It would not be surprising —
and must be checked — if the honest verdict is "known formulation, new
application and analysis", which is still publishable research but is not an
invention claim.

---

## 7. Open questions, in the order they block progress

**Q1 — Where does detail come from?** \(G_\theta(y)\) is currently a symbol,
not a method. The certificate controls detail; it does not create it. Under
the no-copying rule, the detail source must itself be stated mathematically
before it is implemented: candidates include a variational energy whose
minimiser over \(\ker A_0\) defines the detail, a self-similarity rule
(patches recurring across scales within the same image — known prior art in
classical SR, to be audited), or a learned generator designed from our own
formula rather than borrowed architecture. Until Q1 has an answer, OFCDR is
a *control layer* in search of a *source*. This is the biggest gap in v0.1
and is labelled as such.

**Q2 — How is the operator family chosen?** \(\{A_k\}\) must cover the
plausible degradations (blur widths, kernel shapes, sub-pixel shifts,
downscale phases) densely enough that Corollary 2.2's \(\delta\) is small,
yet stay small enough to compute. This is a covering problem in operator
space and needs its own definition: family as samples from a parameterised
set \(\{A(\phi) : \phi \in \Phi\}\), with \(S(d)\) replaced in the limit by
\(\sup_{\phi \in \Phi} \|A(\phi) d\|\). Whether that supremum has a closed
form for standard parameterisations (e.g. Gaussian blur width in an
interval) is a concrete mathematical question with a possibly clean answer.

**Q3 — How is \(\tau\) chosen?** See Section 5.7. A principled rule might
tie \(\tau\) to the noise level \(\sigma\) and to \(B_k\): certifying detail
disturbance far below the baseline mismatch is pointless precision, and far
above it is no certificate at all. **CONJECTURE:** \(\tau \approx B_k\) scale
is the right regime. Unproved.

**Q4 — Locality without losing the certificate.** Section 6 gives the
constrained-projection route. The open part is computational: solving the
projection for megapixel \(n\) with \(K\) operator constraints, from scratch,
fast. Iterative projection methods exist in the literature (to be audited);
our implementation must be our own and CI-verified when code begins.

**Q5 — Relaxed consistency under noise.** Section 5.5. Re-prove the theory
with \(\|A_0 \hat{x} - y\| \le \sigma\), or prove exact consistency is
harmless at realistic \(\sigma\). One of the two must be done.

**Q6 — Does certification actually help images?** The empirical heart.
Hypothesis: at equal detail energy, certified detail degrades more gracefully
when the true degradation differs from \(A_0\). This is testable on synthetic
data with known ground truth and deliberately mismatched degradations, against
baselines (bicubic, and published methods used as *measurement references*,
not copied). Pre-registered rejection criterion in Section 8.

---

## 8. Roadmap with rejection criteria

Each stage states in advance what result would kill or shrink the direction.
A stage that cannot fail is not research.

**Stage 1 — Mathematical closure (this document, then v0.2).**
Close Q5 (relaxed theory) and the \(\gamma^{*}\) repair; attempt Q2's
closed-form supremum for one parameterisation. *Rejection:* if the relaxed
theory loses every bound, OFCDR is restricted to noiseless synthetic settings
and must be re-scoped honestly.

**Stage 2 — Prior-art and novelty audit.**
Systematic search: null-space SR (AAAI 2023 checked), DDNM line, robust /
worst-case inverse problems, operator-family and minimax reconstruction,
uncertainty-guided SR, self-supervised consistency. Each ingredient gets
ADOPT / ADAPT / REJECT with the difference stated in formulas, not adjectives.
*Rejection:* if family-bounded certified detail already exists in equivalent
form, OFCDR becomes an implementation-and-analysis project, and every
"new method" phrasing is withdrawn.

**Stage 3 — Small-matrix exhaustive testing.**
Tiny operators (\(n \le 64\)) where everything is computable exactly: verify
Theorems 1–2 numerically, exhibit the Section 5 counterexamples concretely,
compare scalar damping vs constrained projection at equal \(\tau\).
*Rejection:* if constrained projection never beats scalar damping on detail
retention at equal certificate, Section 6 is dropped.

**Stage 4 — Synthetic-image experiments.**
Known ground truth, known and mismatched degradations, detail source from
Q1's answer (even a crude one — the control layer is what is being tested).
Measure: consistency error, counterfactual response, and quality against
ground truth, certified vs uncertified at equal detail energy.
*Rejection (pre-registered):* if certification does not improve quality
under degradation mismatch at any \(\tau\) in a swept range, the central
hypothesis is **DISPROVEN** as stated and the direction stops or pivots to
whatever the data actually showed.

**Stage 5 — Algorithm from scratch, CI-verified.**
Only after Stages 1–4 survive: implement in our own code (language choice
then, not now), no borrowed architecture, no pretrained weights, GitHub
Actions CI as the only judge, per standing law. *Rejection:* if it cannot
run at usable speed on the owner's hardware class (Vega 7 iGPU, ~6.7 GiB
RAM), it is a paper result, not a tool, and is reported as such.

**Stage 6 — Independent review.**
The full package — definitions, proofs, counterexamples, audit, experiments —
given to a fresh reviewer (human or AI) with instructions to attack it.
Novelty language, if any ever appears, appears only after this stage.

---

## 9. Claim registry

| # | Claim | Label |
|---|-------|-------|
| 1 | \(y = Ax\) with \(m<n\) never determines \(x\); freedom = \(\ker A\) | PROVEN |
| 2 | Range–null decomposition \(x = R_0A_0x + P_0x\), \(P_0\) orthogonal projector onto \(\ker A_0\) | PROVEN, prior art |
| 3 | Null-space consistency (\(A\hat{x}=y\) by construction) already in SR literature (AAAI 2023) | PROVEN as prior art |
| 4 | Theorem 1: OFCDR reconstruction satisfies \(A_0\hat{x}=y\) | PROVEN |
| 5 | Theorem 2: detail's counterfactual response \(\le \tau\) for every family member | PROVEN |
| 6 | Corollary 2.1: total counterfactual error \(\le B_k + \tau\); \(B_k\) unavoidable | PROVEN |
| 7 | Corollary 2.2: unseen-operator response \(\le \tau + \delta\gamma\|d\|\); norm cap required | PROVEN |
| 8 | "Certified detail is trustworthy/true detail" | DISPROVEN (§5.1) |
| 9 | Global scalar \(\gamma\) is an adequate final form | DISPROVEN as final form (§5.2) |
| 10 | \(\gamma^{*}\) repair removes needless shrinkage, keeps the bound | PROVEN (§5.3) |
| 11 | Per-patch masking preserves \(\ker A_0\) | DISPROVEN (§6) |
| 12 | Certified set \(\mathcal{C}\) closed convex non-empty; projection \(d^{*}\) exists, unique | PROVEN (§6) |
| 13 | Counterfactual damping improves real image quality / mismatch robustness | CONJECTURE (Q6) |
| 14 | Constrained projection beats scalar damping at equal certificate | CONJECTURE (§6) |
| 15 | \(\tau\) at \(B_k\) scale is the right regime | CONJECTURE (Q3) |
| 16 | Family-bounded certified detail is new | UNVERIFIED — audit is Stage 2 |
| 17 | DDNM-line relationship to OFCDR | UNVERIFIED — must be read |
| 18 | Relaxed (noisy) theory keeps useful bounds | UNVERIFIED (Q5) |
| 19 | A detail source \(G\) of our own mathematical design exists and works | UNVERIFIED (Q1) |

---

## 10. Honest summary

What exists today: a precisely stated problem, a classical decomposition
that is not ours, one hypothesis (certify detail against an operator family
and damp what fails), two proved theorems about the damping rule's own
bound, two corollaries that expose what the bound does not cover, six
counterexamples/limitations found by attacking our own proposal, and a
repair direction (constrained projection) whose existence theory is proved
and whose value is not.

What does not exist: a detail source, a family-selection rule, a
\(\tau\)-selection rule, a noisy-observation theory, any experiment, any
code, any novelty. The distance from this document to an image upscaler is
the whole research programme of Section 8, and Stage 4 is explicitly allowed
to kill it.

That is the correct starting point. First the equation, then the proof,
then the counterexample — the algorithm, if it earns existence, comes after.
