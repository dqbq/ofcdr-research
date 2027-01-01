# OFCDR — Operator-Family Certified Detail Reconstruction

Experimental super-resolution research specification built from established
robust-convex and set-theoretic reconstruction machinery, with a proved
model-specific family-response analysis. Its exact application-level novelty
and practical benefit remain unverified.

Research rule: equation first, proof second, counterexample third, algorithm
fourth, neural network last. Every claim is labelled PROVEN, DISPROVEN,
CONJECTURE, or UNVERIFIED.

- `docs/` — foundation, audits, and formalisations (v0.1–v0.8)
- `scripts/` — Stage 3 numerical smoke checks (check, do not prove)
- CI (`.github/workflows/stage3.yml`) is the judge for numerical claims:
  exact files, pinned NumPy, no `python -O`, evidence artifact retained.
