# ADR-017: Evaluation baselines

- Date: 2026-12-24
- Status: Proposed
- Owner: both humans; relevant domain owner proposes
- Linear ID / PR: pending foundation upload and review

## Chosen option:
Compare LLM-only, retrieval baseline and Hindsight-enhanced approach on same chronological splits and questions.

## Alternatives:
Only polished demo: no measurement; compare different splits: unfair; tune holdout: leakage.

## Tradeoffs:
Small data may yield uncertain estimates; report counts and limitations.

## Validation:
Record task-level evidence correctness, risk precision/recall where labels exist, latency and failures.

## Revisit
When evidence, constraints or team approval changes; supersede rather than rewrite.
