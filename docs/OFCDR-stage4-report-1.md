# OFCDR Stage 4 — Report 1 (CI run 53163999992)

**Setup:** 64×64 synthetic truth (natural-spectrum + line-art), \(s_0=0.8\), \(s_{\text{true}}=1.2\), family \(s\in[0.5,1.5]\), \(\tau=0.05\|y\|\). Approximate solvers; M1 TV-TV gradient sign bug found and fixed across runs 53163614818–53163884415 (diverged M1, confessed in commit messages); verdicts below are from the fixed run only.

| Method | Natural error | Line-art error | Family response |
|---|---:|---:|---:|
| M0 zero detail | 40.37 | 33.07 | 0 |
| M1 TV-TV | 46.37 | 35.89 | 7.01 / 4.25 |
| M2 OFCDR projection | 40.93 | 33.74 | \(\tau\) (capped) |
| M3 Q1 least-visible (oracle energy+sign) | 48.00 | 46.61 | \(\tau\) (capped) |

**Verdicts per v0.8 pre-registered criteria:**
- **M3 REJECTED as implemented.** Even with oracle energy and oracle sign, least-visible detail is worse than zero detail on both image classes. "Least visible ≠ most true" confirmed in the strongest form: the rule concentrates energy where the family is blind, which is where truth is not. Candidate 2 in pure form is dead; hybrid survives only if band energies + phase rule change the direction selection fundamentally, not as a tweak.
- **M2 beats M1 under mismatch** (40.93 < 46.37; 33.74 < 35.89) at capped family response — but **does not beat M0**. Certificate control prevents harm from a bad correction; it does not create benefit. Advantage claim: harm-reduction only, so far.
- M1 itself is worse than M0 here — TV-TV around a min-norm baseline under strong mismatch, with approximate solver; baseline quality caveat recorded, Vella–Mota's CNN-output setting differs.

**Next research direction (owner order: continue until novelty/invention):** Q1 needs a direction-selection principle tied to truth structure, not invisibility. Candidates to formalise next: (a) phase-coherent detail anchored to LR gradient field; (b) detail maximising family-*agreement* (response pattern across \(\Phi\) matching the pattern predicted by spectral continuation) instead of minimising response; (c) certificate as constraint only, generator from audited variational rule. Each stated mathematically, prior-art audited, rejection criteria pre-registered before implementation.
