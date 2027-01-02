# OFCDR Stage 4 — Report 43: M44 γ-Prior Fails Both Classes (Close); M45 s-Bias + Oracle-Ceiling Pre-Registered

**CI run:** 53264093062 (commit 0d5c549, **GREEN**, 1h7m8s). M44
judged on its 24 fresh cases per Report 42 (seeds 88–90,
$s_{\text{true}}\in\{0.8,1.0,1.3,1.5\}$, both classes,
$\sigma_{\text{true}}=0.05$), four bars per arm per class
(wins $\ge9/12$, centre $\ge9/12$, ratio $\le1.10$, beat both
globals on mean — all arms beat both globals on mean):

`M44 natural A_gamrange_trim5 mean=34.476 ratio_oracle=1.019 wins=8/12 centre=10/12`

`M44 natural B_gampen100_trim5 mean=34.678 ratio_oracle=1.025 wins=6/12 centre=10/12`

`M44 natural C_gampen400_trim5 mean=34.678 ratio_oracle=1.025 wins=6/12 centre=10/12`

`M44 lineart A_gamrange_trim5 mean=28.461 ratio_oracle=1.104 wins=6/12 centre=11/12`

`M44 lineart B_gampen100_trim5 mean=27.027 ratio_oracle=1.048 wins=7/12 centre=10/12`

`M44 lineart C_gampen400_trim5 mean=26.869 ratio_oracle=1.042 wins=8/12 centre=11/12`

- **No arm passes either class** (wins bar binds everywhere;
  A also fails lineart ratio 1.104). Per Report 42's
  pre-registered reading: γ prior at these strengths is
  insufficient; fixed-γ trim5 (M42-B) remains the only
  passing configuration so far.
- **Mechanism visible in per-case logs:** arm A's $\hat\gamma$
  sits at the 1.5 range floor in 22/24 cases; arms B/C pin
  $\hat\gamma=2.0$ in 23/24 (pen100 ≡ pen400 on natural) —
  the prior does not estimate γ, it clamps it. $\hat s$ bias
  is class-dependent: natural $\hat s\approx s_{\text{true}}-0.1$
  (B/C), lineart $\hat s\approx s_{\text{true}}+0.1$ to $+0.2$
  at low $s$. At low $s$ the under-global is already within
  ~1% of oracle, so per-case wins there may be near-impossible
  for *any* estimator — the wins ceiling is unmeasured.
- **Labels:** "γ prior rescues joint estimation" **DISPROVEN**
  at range [1.5,2.5] / pen 100 / pen 400; "wins bar is
  attainable at low $s$" **UNVERIFIED** (needs oracle ceiling);
  "universal $\hat s$ bias correction exists" **CONJECTURE**
  (bias signs differ by class, so a single shift may fail).
  Novelty: **UNVERIFIED**, not claimed.

## M45 (this push): fixed-γ replication, $\hat s$ correction, oracle ceiling

24 fresh cases (seeds 91–93, same grid), same fit/hedge/centre:

- **Arm A** fixed $\gamma=2$, trim5 (M42-B replication control
  on fresh seeds — is the only pass reproducible?).
- **Arm B** arm A's fit, $\hat s+0.1$ at reconstruction
  (natural-bias correction; may hurt lineart).
- **Arm C** arm A's fit, $\hat s$ shrunk toward 1.15 by
  factor 0.8 at reconstruction.
- **Diagnostic:** oracle wins vs best global per class
  (ceiling for the wins bar), printed in every summary line.

Pre-registered reading, same four bars: if A passes both
classes, fixed-γ trim5 is confirmed reproducible and becomes
the estimator; if B or C passes both where A fails, the
correction is adopted; if oracle wins $<9/12$ in a class, the
wins bar itself is mis-set for that class and must be
re-derived (not silently lowered); if A fails and oracle
ceiling is high, $\hat s$ estimation quality is the binding
constraint and class-conditional bias handling is next.
No threshold retuning.
