# ADR-018: Deployment

- Date: 2026-12-24
- Status: Proposed
- Owner: both humans; relevant domain owner proposes
- Linear ID / PR: pending foundation upload and review

## Chosen option:
Vercel web and Railway API as candidates with Supabase; confirm costs and limits before actual deployment.

## Alternatives:
Single VPS: more operations; Kubernetes: excessive setup; local-only: poor remote demo access.

## Tradeoffs:
Provider quotas and cold starts; maintain reproducible local fallback.

## Validation:
Staging test and approved deployment gate; no deployment now.

## Revisit
When evidence, constraints or team approval changes; supersede rather than rewrite.
