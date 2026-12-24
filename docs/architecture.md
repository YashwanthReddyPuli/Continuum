# Proposed system boundaries
Not yet implemented. Verify against Linear-approved Phase 1 proof of concept.

```mermaid
flowchart LR
  D[Public or synthetic events] --> A[FastAPI ingestion]
  A --> P[(PostgreSQL / Supabase)]
  A --> M[Python intelligence package]
  M --> H[Hindsight memory]
  M --> L[LLM provider]
  M --> A
  A --> W[Next.js dashboard]
  W --> R[Human review]
  R --> A
  A --> P
```

Web never calls external memory/LLM with server secrets. Backend owns
authorization, persistence, API and integration. Intelligence owns memory
adapter interface, retrieval, evidence reasoning and evaluation. Backend
calls the package in process initially (not a separate microservice).
Supabase Auth is proposed; trust identity verified by backend, not frontend.
Hindsight is proposed for retain/recall/reflect; confirm SDK and behavior in
the P1 spike. No direct calls from browser. Predictions include evidence,
time cutoff, uncertainty and recommended review; no execution of remediation.

## Planned paths
- apps/web/src/{app,components,features,lib}: dashboard, timeline, memory and risk UI
- apps/api/app/{routes,schemas,services,db,auth}: API and integrations
- packages/intelligence/continuum_intelligence/{memory,foresight,evaluation}: AI logic
- data/{public,synthetic,manifests}: approved data and provenance
- tests/{contract,integration,evaluation}: cross-domain proofs
- docs/contracts: agreed interfaces. No runtime code in Phase 0.
