# Roadmap and stop gates
This is an architectural sequence, not a task tracker. Actual issue state lives in Linear.
No phase is complete until the human reviewers accept its gate.

| Phase | Deliverable | Gate |
|---|---|---|
| P0 Foundation | scaffold, agent rules, ADRs, CI, Linear setup | human-approved PR; branch protection verified |
| P1 Proof of concept & contracts | Hindsight SDK spike, provider feasibility, data/API/interface contract | real retain/recall evidence; agreed typed contracts, cutoff and error rules |
| P2 Data | licensed public incident corpus + reproducible synthetic scenarios | manifest, provenance, labels, temporal split, quality checks |
| P3 Intelligence | retain/recall/reflect baseline, foresight scoring and evidence | deterministic fixture tests, cutoff/isolation tests, abstention |
| P4 Backend | API, PostgreSQL, auth, ingestion, intelligence integration | tested routes, migrations, isolation, offline fallback |
| P5 Frontend | dashboard, timeline, evidence/risk panels and review flow | fixture UI, empty/loading/error states, accessible review |
| P6 Integration | end-to-end incident replay and evidence-backed risk | both humans run reproducible demo; no fake live predictions |
| P7 Evaluation | chronological tests, LLM-only and retrieval baseline comparison | measured metrics and limitations, no invented results |
| P8 Deployment | staging, demo seed, operational and demo docs | deploy only with human approval, secrets server-side, fallback demo |

After P1, P2 / fixture-only P5 can run alongside backend setup and intelligence
spikes only as their actual Linear dependencies allow. P6 waits for P3-P5.
P7 design and holdout must begin in P2 before tuning; final evaluation follows integration.
