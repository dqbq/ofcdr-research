# OFCDR Stage 4 — Report 2 (CI run 53165095802)

M4 family-agreement detail (v0.10), oracle response pattern + oracle energy ablation, direction initialised from M1 correction (no oracle sign), equal \(\tau\) cap:

| Method | Natural error | Line-art error |
|---|---:|---:|
| M0 zero detail | 40.37 | 33.07 |
| M2 OFCDR projection | 40.93 | 33.74 |
| M3 least-visible (rejected) | 48.00 | 46.61 |
| **M4 family-agreement** | **39.63** | **31.81** |

**Verdict:** M4 beats M0 on both classes under mismatch — first Q1 candidate to pass its pre-registered criterion. Caveats, stated plainly: response pattern \(\hat r(\phi)\) and energy were oracle (from ground truth); solver approximate; single seed, synthetic classes only. This is evidence the *direction-selection principle* (match predicted family-response pattern) carries truth signal, unlike invisibility. It is not yet a usable generator and not novelty.

**Next, in order:** (1) replace oracle pattern/energy with spectral-continuation prediction from \(y\) only (v0.9 estimator) — the decisive ablation; (2) multi-seed + mismatch sweep \(s_{\text{true}}\in\{0.6,1.0,1.2,1.4\}\); (3) prior-art audit of response-pattern matching vs blind-SR degradation-consistency losses; (4) phase-anchor term if (1) survives.
