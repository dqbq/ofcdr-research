# OFCDR Stage 4 — Report 17: M18 Fresh Validation — Natural Adopted, Lineart Guard Failed, Cap Is Class-Conditional

**CI run:** 53188944701 (commit bf94800, GREEN). M18 = identical
M17 pipeline on 24 fresh cases never used in any design decision
(seeds 4–6, off-grid \(s_{\text{true}}\in\{0.7,0.9,1.1,1.3\}\)).
M17c = certificate-capped M17 (\(\tau=0.05\|y\|\)), both case sets.

## Verdict (numbers from CI log)

| fresh class | mean err M17 | M6 | fixed GP | mean \(\rho_{17}\) | M17<M6 | max \(w>0.9\) | mean \(\hat s\) bias |
|---|---|---|---|---|---|---|---|
| natural | 31.381 | 35.082 | 34.318 | 0.468 | 12/12 | 12/12 | −0.033 |
| lineart | 31.140 | 27.780 | 27.676 | 0.482 | 2/12 | 12/12 | +0.242 |

- **Natural adoption bar (Report 16): PASSED, all three clauses.**
  Wins 12/12 \(\ge9/12\); mean err 31.381 < M6 35.082 (−10.5%)
  and < fixed GP 34.318; mean \(\rho_{17}=0.468\ge0.370\).
  \(\hat s\) tracks \(s_{\text{true}}\) within one grid step in
  12/12 (bias −0.033). Report 16's natural result was **not**
  grid/seed overfit. Per the pre-registered rule, \(s\)-MAP GP at
  fixed \(\gamma=2\) is **adopted as the Stage 4 base for the
  natural class**. Honest limit: fresh \(\rho_{17}=0.468\) is well
  below the design-case 0.554 — direction quality is
  \(s_{\text{true}}\)-dependent (0.33–0.38 at
  \(s_{\text{true}}\le0.9\), 0.63–0.65 at 1.3), and the bar was
  cleared on the mean, not per case.
- **Lineart guard: FAILED on fresh cases.** Mean err 31.140 >
  \(1.10\times\) M6 mean (30.558); wins vs M6 only 2/12 (both at
  \(s_{\text{true}}=1.3\), where \(\hat s\) saturates at grid edge
  1.5). \(\hat s\) bias +0.242, worse than the design-case +0.20:
  \(\hat s=s_{\text{true}}+0.3\) at \(s_{\text{true}}=0.7\),
  \(+0.2\)–\(0.3\) at 0.9–1.1. The spectral-shape confound is
  confirmed off-grid and is the binding lineart defect; direction
  (\(\rho_{17}=0.482\)) is not.
- **M17c certificate cap: adoption criterion FAILED, but the
  split is informative.** Fresh natural: mean err 34.431 vs M17
  31.381, wins 0/12 (design cases likewise 0/12) — capping a
  correct-\(\hat s\) reconstruction only shrinks true detail.
  Fresh lineart: mean err 28.710 vs M17 31.140 (−7.8%), wins
  9/12 (design: 29.495 vs 29.832, 7/12) — capping an
  overshoot-\(\hat s\) reconstruction partly cancels the excess
  deconvolution. Per Report 16's rule (improve **both** classes
  on fresh cases) the universal cap is **DISPROVEN at this
  \(\tau\)** and is not adopted. What the numbers actually show:
  the cap is a shrinkage whose sign of benefit tracks whether
  \(\hat s\) overshot — so the open question is whether overshoot
  is *detectable from \(y\) alone*, without class labels.
- **A candidate overshoot detector already in the log:**
  \(\gamma_{13}\) (Whittle fit with floor \(\gamma\ge1.0\)) hits
  its floor in 9/12 fresh lineart cases (all
  \(s_{\text{true}}\le1.1\)) vs 2/12 fresh natural cases; design
  cases 9/12 vs 0/12. The two fresh lineart cases where M17
  already beats M6 (\(s_{\text{true}}=1.3\)) have
  \(\gamma_{13}\in\{1.2,1.4\}\), no floor hit. Floor-hit is
  exactly the observable signature of "spectrum flatter than the
  \(\gamma=2\) model the evidence assumed" — the same mismatch
  that biases \(\hat s\) high. This is a measured correlation on
  48 cases, **not** yet a validated gate.

## Mechanism (labelled)

- **PROVEN** (pre-registered criteria, fresh cases): (i) natural
  \(s\)-MAP GP generalises off-grid/fresh-seed (bar above);
  (ii) lineart \(\hat s\) bias +0.242 breaks the 1.10× guard —
  fixed-\(\gamma\) evidence identification is class-conditional,
  not universal; (iii) universal certificate cap at
  \(\tau=0.05\|y\|\) harms natural (0/24 wins across both sets)
  and helps lineart (16/24) — benefit sign tracks \(\hat s\)
  overshoot, and cap scaling cannot change direction
  (\(\rho\) is invariant under positive rescaling of
  \(x_{17}-x_0\), algebraically).
- **DISPROVEN**: universal cap as an OFCDR advantage on a strong
  base at this \(\tau\); any claim that M17's natural gain was
  grid alignment.
- **CONJECTURE**: \(\gamma_{13}\) floor-hit gates the cap (or an
  \(\hat s\) shrink) to exactly the overshoot cases, recovering
  lineart guard compliance while leaving natural untouched in
  \(\ge10/12\) cases. If the gate works, the OFCDR-specific
  component is the *misfit-gated certificate*, not the cap alone
  — still classical ingredients, novelty **UNVERIFIED** until the
  formula-level prior-art audit (still owed) plus measurable
  advantage on untouched cases.
- Novelty remains **UNVERIFIED**. \(s\)-MAP empirical-Bayes GP is
  classical; no OFCDR-specific component has yet shown a
  measurable advantage that survives fresh cases on both classes.

## Next (this push): M19 misfit-gated cap vs misfit-gated \(\hat s\)-shrink

Pre-registered spec, fixed before seeing results. Gate
\(G=\mathbf 1[\gamma_{13}\le1.0]\) (floor hit), computed from
\(y\) alone, no class label. Two variants, both equal to M17 when
\(G=0\):

- **M19a (gated cap):** \(x_{19a}=x_{17c}\) if \(G=1\), else
  \(x_{17}\).
- **M19b (gated shrink):** \(x_{19b}=\) GP member at
  \(\max(0.5,\hat s-0.2)\) if \(G=1\), else \(x_{17}\). (0.2 =
  design-case lineart bias, fixed now; fresh bias was +0.242, so
  this if anything under-shrinks.)

Validation on **24 new untouched cases**: seeds \(\{7,8,9\}\),
\(s_{\text{true}}\in\{0.75,0.95,1.15,1.35\}\), both classes.
Existing 48 cases are reported as sanity only; adoption is judged
**only** on the new cases. Criteria, fixed now, per variant:

- **Lineart:** mean err \(\le1.10\times\) M6 mean **and** mean
  err below M17 mean. (Guard recovery + actual improvement.)
- **Natural:** mean err \(\le1.02\times\) M17 mean **and**
  wins vs M6 \(\ge9/12\). (Gate must not damage the adopted base.)
- A variant passing both is adopted as the Stage 4 base for both
  classes; if both pass, the lower lineart mean err wins; if
  neither passes, the \(\gamma_{13}\)-floor gate is recorded
  DISPROVEN as an overshoot detector at this threshold and the
  redesign moves to the evidence model itself (shape-nuisance
  Whittle), not another gate on the same statistic.
- Report per class: gate-hit count, mean err M19a/M19b vs
  M17/M6/fixed, wins vs M6 and vs M17, mean \(\hat s\) bias.
