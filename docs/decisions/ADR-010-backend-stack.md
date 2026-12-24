# ADR-010: Backend stack

- Date: 2026-12-24
- Status: Proposed
- Owner: both humans; relevant domain owner proposes
- Linear ID / PR: pending foundation upload and review

## Chosen option:
Python FastAPI and Pydantic, typed APIs aligned with Python intelligence.

## Alternatives:
Express: cross-language boundary for AI; Django: more framework surface than MVP; Flask: more manual schema work.

## Tradeoffs:
Async/sync boundaries need validation; no framework versions selected yet.

## Validation:
Validate schema, error handling and local API contract.

## Revisit
When evidence, constraints or team approval changes; supersede rather than rewrite.
