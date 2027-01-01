# OFCDR Stage 4 — Report 5: M6c/M7 Ablation (Cap vs Direction)

**CI run:** 53174117679 (commit 494e1c9, GREEN). Same 24 cases as
Reports 3–4 (natural + line-art × \(s_{\text{true}}\in\{0.6,1.0,1.2,1.4\}\)
× 3 seeds). M6c = Wiener correction certificate-capped to \(\tau\);
M7 = family-agreement predicted detail seeded from the Wiener
correction instead of TV, no oracle, capped.

## Verdict (numbers from CI log)

- **M7 < M6 in 8/24; M7 < M5 in 21/24; M7 < M0 in 24/24.**
- **M6c < M6 in 8/24.** The cap helps only where Wiener is badly wrong:
  \(s_{\text{true}}=0.6\) (6/6, e.g. natural seed 1: M6c 33.665 vs
  M6 37.182 vs M0 34.948) plus two line-art \(s_{\text{true}}=1.0\)
  cases. At \(s_{\text{true}}\in\{1.2,1.4\}\) the cap hurts in 12/12
  (e.g. natural seed 1, \(s_{\text{true}}=1.2\): M6 35.317,
  M6c 36.023, M7 35.737).
- M7 beats M6c in only 9/24 (counted from the per-case CI log), so
  family-agreement reshaping of a Wiener seed does **not** beat simply
  capping that same seed, overall. M7's wins over M6 (8/24) are the
  same regime as M6c's: extreme low mismatch plus two line-art
  \(s_{\text{true}}=1.0\) cases.

## Interpretation (labelled)

- **PROVEN** (at this scale/protocol, by the 24-case sweep): seeding
  family-agreement from Wiener instead of TV improves it (M7 < M5 in
  21/24), so direction source was part of M5's weakness.
- **DISPROVEN** (same scope): "family-agreement + cap beats the strong
  classical baseline." M7 loses to uncapped Wiener in 16/24, and loses
  to capped Wiener in 15/24.
- **CONJECTURE:** the fixed cap \(\tau = 0.05\|y\|\) is the binding
  constraint when \(s_{\text{true}} \ge 1.0\) and the protection when
  \(s_{\text{true}} = 0.6\); i.e. the cap should depend on an estimated
  mismatch sign/magnitude, not be constant. Before building an
  estimator, measure the headroom: how much error reduction would an
  oracle-chosen scalar \(\alpha\) on each direction give, and how does
  \(\alpha^*\) vary with \(s_{\text{true}}\)?
- Novelty: still **UNVERIFIED**. No measurable advantage over Wiener;
  no invention claim is possible on current evidence.

## Next (this push)

**M8o oracle-\(\alpha\) diagnostic** (diagnostic only, not a method):
for the Wiener direction \(z_6 = x_6 - x_0\) and the M7 detail
\(z_7\), report the closed-form oracle scale
\(\alpha^* = \langle x - x_0, z\rangle / \|z\|^2\), the cap scale
actually applied, and the error at \(\alpha^*\). This separates
"wrong scale/cap" from "wrong direction" exactly, per case. If
\(\alpha^*\) separates cleanly by \(s_{\text{true}}\) regime, the next
method step is a no-oracle mismatch estimator driving
\(\tau(\hat{s})\); if not, direction improvement is the bottleneck.
