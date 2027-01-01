# OFCDR Stage 4 — Report 25: M26 Do-No-Harm FAILED Marginally (Natural); M27 Gated $\hat\sigma$ Pre-Registered

**CI run:** 53198857727 (commit bec7600, GREEN, 16m25s). M26 judged
only on the 24 new cases (seeds 28–30,
\(s_{\text{true}}\in\{0.8,1.0,1.3,1.5\}\),
\(\sigma_{\text{true}}=\sigma_{\text{claimed}}=0.05\), joint-Whittle
\(\hat\sigma\) replacing the correct claimed value), per Report 24.

## Verdict (numbers from CI log)

| M26 class | gate hits | M19b | M17 | M6 | fixed | M19b<M6 | \(\hat s\) bias |
|---|---|---|---|---|---|---|---|
| natural | 4/12 | 34.190 | 33.495 | 37.075 | 36.726 | 11/12 | −0.058 |
| lineart | 1/12 | 26.941 | 27.278 | 29.444 | 28.930 | 8/12 | +0.092 |

\(\hat\sigma\) within factor 2 of 0.05: **19/24** (four hats at the
0.001 grid floor, one 0.01778, five 0.03162, fourteen 0.05623) —
clause \(\ge18/24\) PASSED.

- Lineart clauses PASSED: M19b 26.941 \(\le1.10\times\) M6 (32.388)
  and below M17 (27.278).
- Natural wins clause PASSED (11/12 \(\ge9/12\)), but the mean clause
  **FAILED by 0.025**: M19b 34.190 \(>1.02\times\) M17 \(=34.165\)
  (+2.07% over M17, limit +2.00%). M19b beat M17 in 0/12 natural
  cases — the damage is systematic, not one outlier, even though
  most natural hats (0.05623) sit close to the correct 0.05.
- **DISPROVEN** (pre-registered criteria, untouched cases):
  always-estimate \(\hat\sigma\) is not do-no-harm. When the claimed
  \(\sigma\) is already correct, replacing it costs ~2% mean error
  in the natural class. Combined with M25 (estimation repairs a
  10×-wrong claimed \(\sigma\): 23/24 wins vs M6), the estimator is
  a repair tool, not a default: it should fire only when the claimed
  value is plausibly wrong.
- **CONJECTURE**: a disagreement gate separates the regimes —
  in M25 every hat (≤0.05623) was ≥8.9× below the claimed 0.5,
  while in M26 20/24 hats were within 1.6× of the claimed 0.05
  (only the four floor hats disagreed strongly). A 4× gate would
  have kept the claimed value in exactly the cases where replacing
  it did the natural-class damage, and still fired in every M25
  repair case. This is post-hoc on M25/M26, so it must be tested
  on fresh cases (M27) before it counts as evidence.
- **UNVERIFIED / novelty**: unchanged. Whittle likelihood, GP
  posterior and misfit gate are classical; the combination is
  unaudited at formula level; advantage shown only vs M6/fixed-GP
  on synthetic truth. No novelty claimed. Formula-level prior-art
  equivalence audit remains queued after the \(\sigma\) question
  closes.

## Next (this push): M27 gated \(\hat\sigma\), both regimes

Pre-registered spec, fixed before seeing results: identical
joint-Whittle estimator and M19b pipeline, but \(\hat\sigma\)
overrides the claimed \(\sigma\) **only on ≥4× disagreement**
(\(\hat\sigma<\sigma_{\text{claimed}}/4\) or
\(\hat\sigma>4\sigma_{\text{claimed}}\)); otherwise the claimed
value is kept. Two fresh blocks, \(\sigma_{\text{true}}=0.05\),
both classes, 24 cases each:

- **M27a claimed correct** (\(\sigma_{\text{claimed}}=0.05\)):
  seeds \(\{31,32,33\}\), \(s_{\text{true}}\in\{0.75,0.95,1.25,1.45\}\).
- **M27b claimed wrong** (\(\sigma_{\text{claimed}}=0.5\)):
  seeds \(\{34,35,36\}\), \(s_{\text{true}}\in\{0.85,1.05,1.35,1.5\}\).

Pass criteria (fixed now): in **both** blocks — lineart M19b mean
\(\le1.10\times\) M6 mean **and** below M17 mean; natural M19b mean
\(\le1.02\times\) M17 mean **and** wins vs M6 \(\ge9/12\); and
\(\hat\sigma\) within a factor 2 of \(\sigma_{\text{true}}\) in
\(\ge18/24\) per block. Pass in both ⇒ the gated estimator is the
adopted \(\sigma\) policy and the \(\sigma\) question closes,
moving to the formula-level prior-art audit. Fail M27a ⇒ the gate
factor or floor-hat handling is wrong; fail M27b ⇒ gating breaks
the M25 repair. No gate-factor retuning on these cases either way.
