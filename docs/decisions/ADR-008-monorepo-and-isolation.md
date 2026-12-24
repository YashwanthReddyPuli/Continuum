# ADR-008: Monorepo and isolation

- Date: 2026-12-24
- Status: Proposed
- Owner: both humans; relevant domain owner proposes
- Linear ID / PR: pending foundation upload and review

## Chosen option:
Single monorepo, separate worktrees, web/API/intelligence directories; shared contracts version together.

## Alternatives:
Multi-repo: extra coordination and version drift; one undifferentiated app: collisions.

## Tradeoffs:
Shared root changes need both humans; use scoped CI later.

## Validation:
Demonstrate independent worktrees and contract PR.

## Revisit
When evidence, constraints or team approval changes; supersede rather than rewrite.
