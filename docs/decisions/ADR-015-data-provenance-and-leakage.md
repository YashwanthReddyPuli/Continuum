# ADR-015: Data provenance and leakage

- Date: 2026-12-24
- Status: Proposed
- Owner: both humans; relevant domain owner proposes
- Linear ID / PR: pending foundation upload and review

## Chosen option:
Use licensed real incident data plus separately labeled, seeded synthetic replay; keep event and availability timestamps; chronological holdout.

## Alternatives:
Synthetic-only: weak realism; public-only: sparse labeled scenarios; random split: possible leakage.

## Tradeoffs:
Licenses and dataset coverage may limit scope; document transforms and gaps.

## Validation:
Manifest checks, duplicate checks and cutoff tests.

## Revisit
When evidence, constraints or team approval changes; supersede rather than rewrite.
