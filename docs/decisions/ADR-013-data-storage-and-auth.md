# ADR-013: Data storage and auth

- Date: 2026-12-24
- Status: Proposed
- Owner: both humans; relevant domain owner proposes
- Linear ID / PR: pending foundation upload and review

## Chosen option:
PostgreSQL via Supabase and proposed Supabase Auth; structured incidents, references and reviews.

## Alternatives:
SQLite: easy local but weaker concurrent deployment path; document DB: less natural relational integrity; custom auth: extra security work.

## Tradeoffs:
Migrations, tenancy and secrets need explicit controls; local fallback can be evaluated.

## Validation:
Verify migrations, identity checks and cross-tenant isolation.

## Revisit
When evidence, constraints or team approval changes; supersede rather than rewrite.
