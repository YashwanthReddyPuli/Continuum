# ADR-019: Foundation checks and credentials

- Date: 2026-12-24
- Status: Proposed
- Owner: both humans; relevant domain owner proposes
- Linear ID / PR: pending foundation upload and review

## Chosen option:
Python stdlib scaffold validator, basic CI and env template with empty credential values; protected secrets server-side.

## Alternatives:
Full test matrix now: no app yet; checked-in keys: public exposure; no CI: weak gate.

## Tradeoffs:
Structural checks do not prove app correctness or comprehensive secret scanning; expand checks and pin dependencies in later issues.

## Validation:
Run checker locally and on GitHub; test .gitignore, inspect tracked files.

## Revisit
When evidence, constraints or team approval changes; supersede rather than rewrite.
