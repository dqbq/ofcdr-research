# OFCDR v0.5 — Audit of the Formula-Level Equivalence Audit

**Date:** 2027-01-01
**Material audited:** `OFCDR_v0.5_formula_equivalence_audit.md` (246 lines), read as a file.

## Verdict: correct, and the direction change is the right one

**Proposition A (robust convex / semi-infinite) — PROVEN.** \(\sup_\phi(\|A_\phi z\|-\tau(\phi))\le0\) is a pointwise supremum of convex functions, hence convex; requiring it for all \(\phi\) is the textbook robust-constraint pattern. The nonconstant-budget remark is also correct: with \(\tau(\phi)\) varying, the constraint stays convex but is no longer a seminorm ball. That subtlety is often missed; recording it is good.

**Proposition B (finite family = conic program) — PROVEN.** Each \(\|A_kz\|\le\tau_k\) is an SOC constraint; weighted quadratic objective via rotated-cone epigraph; uniqueness from \(W\succ0\) plus norm cap. Correct.

**Proposition C (semi-infinite; conservative finite counterpart) — PROVEN.** The sufficient constraints \(\|A(s_j)z\|\le\tau-\tfrac12L_IDh\) do certify \(\sup_{s\in I}\|A(s)z\|\le\tau\) under Theorem 7's assumptions, and are correctly labelled conservative, not equivalent. Cost \(N=O(|I|L_ID/\varepsilon)\) correct. This is the audit-requested coupling recorded properly.

**Prior-art table — fair.** Combettes 1996 (Advances in Imaging and Electron Physics 95, 155–270) is a real and apt citation for convex-feasibility image recovery; Podilchuk–Mammone, Sharma–Trussell, Elad–Feuer, Vella–Mota (now correctly 2021 journal), DDNM, robust-optimization and Lipschitz-global-optimization (Piyavskii–Shubert lineage) classifications all match independent checks. The four preserved distinctions (Vella–Mota formula difference, Elad–Feuer data-model difference, Sharma–Trussell closest predecessor, abstract robust equivalence decisive) are exactly right, including the sentence that a formula difference alone establishes neither novelty nor usefulness.

**Stop/re-scope rule — endorsed.** If an equivalent feasible set + objective is found in Stage 2A, withdraw "new formulation" language and re-scope as SR-specific analysis/implementation. Pre-committing to that rule before the search is what makes the search trustworthy.

**Direction change — endorsed.** "Not only a new formula; a mathematical property giving a measurable advantage over existing methods" is the correct research target. It converts novelty from a literature-search outcome into a falsifiable claim: a stated metric, a stated baseline (Vella–Mota TV-TV and plain null-space projection are the natural ones), a pre-registered margin. That is also the only framing under which Stage 3 experiments can kill the hypothesis cleanly, which the roadmap has required since v0.1.

## Remaining gaps, unchanged and correctly stated

Stage 2A (Sharma–Trussell full formula set + robust set-membership / TLS search), Stage 3 exact-file CI (no `python -O`, versions + hashes retained), Q1 detail generation (largest gap; no architecture adopted), Q3 parameter selection, Q4 scalable solver, natural-image experiments. Novelty **UNVERIFIED**; official wording in §7 is accurate and should be used verbatim until evidence changes it.

One addition for Stage 2A search terms, from the robust-control side: *norm-bounded uncertainty*, *structured uncertainty / \(\mu\)-analysis* constraint sets, and *set-membership identification* — the correction-only family bound resembles a set-membership feasible-parameter set with the roles of data and parameter swapped, and that literature should be checked explicitly before concluding no equivalent exists.
