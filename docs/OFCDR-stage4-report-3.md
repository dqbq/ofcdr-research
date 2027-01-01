# OFCDR Stage 4 — Report 3: No-Oracle M5 + 24-Case Sweep

**CI runs:** 53170288964 (M5 single), 53170408620 (sweep). Owner rule: research does not stop until invention is confirmed.

## M5 — oracle removed

Response pattern and detail energy predicted from \(y\) only by spectral continuation (radial power-law fit on observed band, blur-gain corrected, extrapolated). Predicted energy badly underestimates truth (\(E_{\text{pred}}=7.16\) vs \(E_{\text{true}}=40.37\) natural; \(3.74\) vs \(33.07\) line-art) — estimator calibration is poor and must be fixed. Despite that:

| Method | Natural | Line-art |
|---|---:|---:|
| M0 | 40.37 | 33.07 |
| M4 oracle pattern | 39.63 | 31.81 |
| **M5 predicted, no oracle** | **39.65** | **32.23** |

M5 beats M0 on both classes with zero oracle input. Direction selection, not energy accuracy, is carrying the win so far.

## Sweep — 24/24

Natural + line-art × \(s_{\text{true}}\in\{0.6,1.0,1.2,1.4\}\) × 3 seeds: **M5 beats M0 in 24/24 cases**, margins 0.13–3.91 error units, largest at low mismatch / line-art. Consistent, not a seed fluke at this scale. Still synthetic, single scale factor, approximate solvers, no natural-image dataset, no comparison yet against a strong learned baseline — advantage over zero-detail is necessary, not sufficient.

## Prior-art note (scoped search)

Blind SR literature (SRMD/USRNet kernel conditioning, IKC/DAN kernel estimation loops, KernelGAN internal patch recurrence, BSRGAN/Real-ESRGAN implicit degradation) addresses kernel uncertainty by conditioning, estimating, or training over degradations. None of the surveyed families states OFCDR's exact rule: correction-only detail chosen by matching a predicted *family-response pattern* under a per-family-member certificate cap, with no learned generator. Degradation-consistency losses exist as training objectives; equivalence to the M5 rule is **UNVERIFIED** pending formula-level comparison. Novelty remains UNVERIFIED; "not found in scoped search" is not invention confirmed.

## Next

1. Fix energy estimator calibration (Parseval scaling audit; \(E_{\text{pred}}\) an order low).
2. Stronger baselines: Wiener/Tikhonov deconvolution correction, bicubic+sharpen, and M2 with M5 generator (certificate contribution isolation).
3. Larger images, factor 4, phase mismatch \(\theta_{\text{true}}\neq0\).
4. Formula-level prior-art comparison vs degradation-consistency losses.
