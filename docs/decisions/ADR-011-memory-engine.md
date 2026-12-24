# ADR-011: Memory engine

- Date: 2026-12-24
- Status: Proposed
- Owner: both humans; relevant domain owner proposes
- Linear ID / PR: pending foundation upload and review

## Chosen option:
Validate Hindsight retain/recall/reflect through an adapter and chronology tests.

## Alternatives:
Vector RAG only: limited explicit temporal memory semantics; custom memory DB: high engineering overhead; LLM context alone: weak persistence.

## Tradeoffs:
External availability, cost and feature limits; adapter enables offline fixture tests without pretending live access.

## Validation:
P1 live proof of concept and temporal retrieval tests.

## Revisit
When evidence, constraints or team approval changes; supersede rather than rewrite.
