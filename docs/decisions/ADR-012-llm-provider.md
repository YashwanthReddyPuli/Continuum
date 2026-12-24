# ADR-012: LLM provider

- Date: 2026-12-24
- Status: Proposed
- Owner: both humans; relevant domain owner proposes
- Linear ID / PR: pending foundation upload and review

## Chosen option:
Groq initially behind a provider-neutral interface; choose actual model after measured spike.

## Alternatives:
Hard-coded provider: lock-in; local model: hardware/setup and performance constraints; multi-provider orchestration: premature complexity.

## Tradeoffs:
Rate limits, nondeterminism and privacy; fail visibly, record versions and usage.

## Validation:
Measure latency, evidence quality and failures on approved samples.

## Revisit
When evidence, constraints or team approval changes; supersede rather than rewrite.
