# ADR-003: Human merge and protection

- Date: 2026-12-24
- Status: Accepted
- Owner: both humans; relevant domain owner proposes
- Linear ID / PR: pending foundation upload and review

## Chosen option:
Require one independent human review and passing CI; human squash-merges.

## Alternatives:
Agent auto-merge: violates human approval; two approvals: impossible when only two humans and author cannot approve.

## Tradeoffs:
Reviewer availability may block work; no bypass; settings must be configured on GitHub.

## Validation:
Verify ruleset after main and CI exist.

## Revisit
When evidence, constraints or team approval changes; supersede rather than rewrite.
