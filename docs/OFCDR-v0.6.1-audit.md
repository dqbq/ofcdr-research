# OFCDR v0.6.1 — Audit of Convexity Correction

**Date:** 2027-01-01
**Material audited:** `OFCDR_v0.6.1_convexity_patch.md` (74 lines), read as a file. The full reconciled document was supplied alongside; the patch carries the correction.

## Verdict: correction accepted, counterexample verified

**Condition:** \(\sqrt{\nu/\tau}\le\sigma_{\min}(\bar H)\) is exactly the condition for Hessian \(2(\bar H^T\bar H-\frac{\nu}{\tau}I)\succeq0\), i.e. for the defining function to be convex. Sufficient for closed convex sublevel set; converse under \(\|g\|^2>\nu\) as reported from Corollary 1. Consistent with the mathematics; source attribution (1996 ICIP + 1997 TIP both state it) accepted as reported from the original texts.

**Counterexample arithmetic — verified independently:**
\(\bar H=\operatorname{diag}(1,0.1)\), \(\nu=0.5\), \(\tau=25\), \(g=(0,1)^T\).
\(f(x)=x_1^2+(0.1x_2-1)^2-0.02\|x\|^2-0.5=0.98x_1^2-0.01x_2^2-0.2x_2+0.5\). ✓
\(f(0,-30)=-9+6+0.5=-2.5<0\); \(f(0,10)=-1-2+0.5=-2.5<0\); midpoint \(f(0,-10)=-1+2+0.5=1.5>0\). ✓
Two feasible points, infeasible midpoint: **nonconvex, PROVEN.** Note the example also satisfies \(\|g\|^2=1>\nu=0.5\), so it sits inside the converse's regime — well chosen.

**Historical qualification — the important finding.** The 1997 paper itself reports the full STLS set was not used in its 1D/2D experiments (mean blur with zeros/near-zero DFT values); only frequency-selective sets \(S_t^{(k)}\) at frequencies meeting the per-frequency condition. So the closest predecessor is a *conditional* convex construction whose condition fails exactly in the ill-conditioned blur regime, plus a frequency-selective fallback. OFCDR's family intersection is convex unconditionally (intersection of norm-ball inverse images) — that structural difference is now documented precisely, without overstating it into a novelty claim. Exact equivalence remains UNVERIFIED, correctly.

## Next order endorsed

1. Combettes–Trussell 1989 audit (stochastic impulse response) — closes the uncertain-blur lineage.
2. Structured family: finite-support, nonnegative, normalised kernel + subpixel phase, precisely defined.
3. Nontrivial tractable robust certificate for that family (Theorem 8 forbids the unstructured shortcut).
4. Q1 independent detail-generation rule, mathematically specified and prior-art audited before any implementation.

Principle unchanged and agreed: no known framework claimed as own discovery; contribution must be new, provable, and experimentally measurable.
