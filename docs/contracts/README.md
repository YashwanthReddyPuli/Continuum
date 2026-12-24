# Shared contract — proposed v0
Both humans must approve contract changes in a contract-only PR before
dependent work starts. This file is descriptive, not a frozen schema.
Backend publishes OpenAPI in the contract phase. Frontend consumes versioned
fixtures; intelligence consumes typed inputs and returns typed outputs.

| Boundary | Proposed data |
|---|---|
| Event | event_id, source, occurred_at, ingested_at, service, severity, summary, provenance, synthetic |
| Incident | incident_id, events, status, timeline, decisions, resolution |
| Memory query | tenant/project scope, query, as_of, filters |
| Memory evidence | source_id, event time, available time, excerpt, relevance, provenance |
| Risk result | service, as_of, horizon, risk level, evidence IDs, rationale, uncertainty, review suggestion |
| Review | risk/incident ID, decision, reviewer, timestamp, feedback |
| Error | stable error code, message, request ID; no secrets |

Tentative API: /api/v1/events, /api/v1/incidents, /api/v1/memory/search,
/api/v1/risks, /api/v1/reviews and /health. Methods/schema/auth/pagination
are decided in P1, not assumed here. ISO-8601 UTC, stable IDs, explicit nulls
where agreed, bounded pages; determine error envelopes in contract PR.
All evidence must have been available at prediction cutoff (both event time
and ingestion/availability time). Tenant/project isolation and no false
real-world attribution for synthetic records.
