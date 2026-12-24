# CONTINUUM + FORESIGHT

Hack with Hyderabad 4.0 | Incident memory and evidence-based early risk detection.

CONTINUUM preserves incident history and decisions; FORESIGHT uses historical evidence and current signals to identify potential recurrence and explain why. It is decision support, not an autonomous incident responder.

**Current scope: Phase 0 — repository foundation only.** No application, model, dataset or deployment is implemented. Do not install libraries or generate feature code until a human assigns the corresponding Linear issue.

## Start here
1. Read [AGENTS.md](AGENTS.md), [workflow](CONTRIBUTING.md) and [roadmap](docs/roadmap.md).
2. Read [architecture](docs/architecture.md), [contracts](docs/contracts/README.md) and [decision log](docs/decisions/README.md).
3. Select one assigned, unblocked Linear issue; use the appropriate [Codex](docs/agents/codex.md) or [Antigravity](docs/agents/antigravity.md) briefing.
4. Create an isolated feature branch and worktree. Stop at a reviewable PR.
5. Run `python scripts/check_scaffold.py` for foundation validation.

## Ownership
| Human | Area | Default agent |
|---|---|---|
| Project lead | Frontend, AI memory, foresight and evaluation | Antigravity for web; Codex for intelligence |
| Backend teammate | API, database, auth, ingestion and integration | Codex in a separate checkout, or agent of choice |
| Both | Contracts, architecture, merge review | Human approval |

GitHub stores code and technical decisions; Linear alone stores task status; Notion mirrors decisions and provides the handbook. No secrets, private incident data, or private workspace URLs belong in this public repository.
