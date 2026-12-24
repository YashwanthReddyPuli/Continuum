# Mandatory instructions for every coding agent

Read this file, your nearest AGENTS.md, CONTRIBUTING.md, docs/roadmap.md,
docs/contracts/README.md and docs/decisions/README.md before changing files.

- Work only on ONE human-assigned, unblocked Linear issue. Verify actual ID,
  acceptance criteria, phase and scope; stop if unavailable. Never invent IDs.
- Phase 0 is configuration only. No product features until the human releases
  the next phase. Never implement all phases in a single run.
- State plan, owned paths, dependencies, test strategy and proposed decisions
  before edits. Ask human only when changing contracts, scope, security or dependencies.
- Fetch main, use a distinct feature branch/worktree; never share a working
  directory between simultaneous agents. Do not reset or overwrite another agent's edits.
- Respect ownership. Shared contracts/config/CI need agreement by both humans
  and a separate contract/foundation issue. No cross-domain refactor.
- Use real evidence or visibly labeled synthetic examples; never fabricate
  source claims, evaluation scores or access. No future leakage in predictions.
- Never commit secrets, raw private incidents, personal identifiers or private
  Notion/Linear links. No autonomous production remediation.
- Record every meaningful technical choice, including small implementation
  defaults, in a per-issue micro decision file; cross-cutting choices need ADRs.
- Run applicable tests, check diff, commit only intended paths, open draft/ready
  PR, link actual Linear issue privately if needed, and report risks.
- Do NOT approve, merge, bypass checks, force-push or mark issues done before
  human merge. Pause after PR and hand off using docs/agents/handoff.md.
- If a connector is missing, report that; do not simulate a successful update.
