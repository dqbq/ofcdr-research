# OFCDR Stage 4 — Report 19: M20 Noise Robustness PASSED; M21 Sigma Mis-Estimation Pre-Registered

**CI run:** 53191187760 (commit eb6040d, GREEN). M20 judged only on
the 24 new cases (seeds 10–12, \(s_{\text{true}}\in\{0.8,1.0,1.2,1.4\}\),
\(\sigma_{\text{true}}=\sigma_{\text{assumed}}=0.01\)), per Report 18.

## Verdict (numbers from CI log)

| M20 class | gate hits | M19b | M17 | M6 | fixed | M19b<M6 | \(\hat s\) bias |
|---|---|---|---|---|---|---|---|
| natural | 0/12 | 32.111 | 32.111 | 36.460 | 36.076 | 12/12 | −0.042 |
| lineart | 6/12 | 23.533 | 26.312 | 25.636 | 25.155 | 9/12 | +0.189 |

- **Both pre-registered clauses PASSED at 10× noise.** Lineart:
  M19b 23.533 \(\le1.10\times\) M6 mean (28.200) and below M17
  (26.312) — also below M6 (25.636) and fixed GP (25.155) in mean.
  Natural: gate never fired (0/12), M19b = M17 exactly (32.111
  \(\le1.02\times\) M17), wins vs M6 12/12 \(\ge9/12\).
- Gate hit rate fell on lineart (6/12 vs 9/12 on fresh2 at
  \(\sigma=0.001\)) yet the guard still passed with margin: at
  higher noise the ungated M17 overshoot is partly damped by the
  (correctly told) larger \(\sigma\) in the posterior itself.
  M19a sanity (not judged): lineart 24.492, natural 32.111 —
  M19b still the better variant, consistent with Report 18.
- \(\hat s\) bias shrank slightly vs fresh2 (lineart +0.189 vs
  +0.225; natural −0.042 vs −0.050). Direction unchanged.

## Mechanism (labelled)

- **PROVEN** (pre-registered criteria, untouched cases): the
  adopted M19b base is not noise-fragile at \(\sigma=0.01\) when
  told the true \(\sigma\) — both classes pass the same clauses
  that \(\sigma=0.001\) passed, on this synthetic 64×64 family.
- **CONJECTURE**: part of the lineart recovery at high noise is
  the posterior's own noise damping, not the gate (gate hits
  halved while the margin grew). Separating gate contribution
  from \(\sigma\)-damping needs a gate-off ablation at
  \(\sigma=0.01\); not yet run.
- **UNVERIFIED / novelty**: unchanged from Report 18. Ingredients
  classical, combination unaudited at formula level, advantage
  shown only vs M6/fixed-GP on synthetic truth, now at two noise
  levels (\(\sigma\in\{0.001,0.01\}\), both correctly told). No
  novelty claimed.

## Next (this push): M21 \(\sigma\) mis-estimation

Report 18 deferred this: every case so far told the algorithm the
true \(\sigma\). Real use must estimate \(\sigma\) or guess it.
Pre-registered spec, fixed before seeing results:
\(\sigma_{\text{true}}=0.01\), \(\sigma_{\text{assumed}}=0.001\)
(10× underestimate — the algorithm believes the old low-noise
regime; this is the dangerous direction, since under-told noise
means over-trusting \(y\) in evidence, gate fit, and posterior).
24 new cases: seeds \(\{13,14,15\}\),
\(s_{\text{true}}\in\{0.85,1.05,1.25,1.45\}\), both classes.
Pass criteria (same shape as M19/M20): lineart M19b mean
\(\le1.10\times\) M6 mean **and** below M17 mean; natural M19b
mean \(\le1.02\times\) M17 mean **and** wins vs M6 \(\ge9/12\).
Note M6's Wiener regulariser is fixed (0.01) and does not consume
\(\sigma\), so the M6 comparison is against the same baseline as
M20. Fail on either class ⇒ M19b base is \(\sigma\)-fragile under
10× underestimate and \(\sigma\) estimation from \(y\) (e.g.
Whittle noise-floor fit) becomes the redesign target, recorded as
such — no threshold retuning on these cases. The reverse
direction (\(\sigma\) overestimated) is a later, separate test.
