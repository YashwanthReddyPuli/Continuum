# ADR-014: Integration topology

- Date: 2026-12-24
- Status: Proposed
- Owner: both humans; relevant domain owner proposes
- Linear ID / PR: pending foundation upload and review

## Chosen option:
Intelligence as in-process Python package called by backend, not standalone service; frontend calls API only.

## Alternatives:
Separate microservice: more network/deployment overhead; browser calls LLM: exposes keys and bypasses auth.

## Tradeoffs:
Coupled runtime initially; isolate typed interface and revisit independent scaling.

## Validation:
Contract tests and timeout/failure behavior.

## Revisit
When evidence, constraints or team approval changes; supersede rather than rewrite.
