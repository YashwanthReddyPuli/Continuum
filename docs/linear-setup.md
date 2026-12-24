# One-time Linear setup instructions
This is a seed recipe, NOT a live backlog. Delete or archive this recipe after
import if desired; do not track status here. Use actual issue IDs from Linear.
Find/create CONTINUUM project only once; check for duplicates. Confirm human
assignees, create dependencies, add acceptance criteria from roadmap gates.
No GitHub Issues or Notion task database. No confidential URLs in public PRs.

| Seed title | Owner | Depends on |
|---|---|---|
| P0 Review foundation and configure repository protection | both | none |
| P1 Memory/provider feasibility spike | lead / Codex | P0 |
| P1 Agree API and intelligence contracts | both | P0, spike |
| P2 Curate public data and license manifest | lead + teammate | contracts |
| P2 Seed synthetic replay and fix chronological holdout | lead | contracts |
| P3 Implement memory adapter and evidence retrieval | lead / Codex | P2, contracts |
| P3 Implement foresight and abstention | lead / Codex | memory adapter |
| P4 Implement storage and auth | teammate | contracts |
| P4 Implement ingestion, API and integration | teammate | storage, P3, P2 |
| P5 Implement frontend from approved fixtures | lead / Antigravity | contracts |
| P5 Wire backend and review flow | lead / Antigravity | fixture UI, P4 |
| P6 Integrate replay demo | both | P3, P4, P5 |
| P7 Run holdout evaluation and baselines | lead | P6, P2 |
| P8 Deploy staging and prepare demo | both | P7 |

Use Linear statuses already configured; map to Backlog, In Progress, In Review,
Done where available. Human approves phase gate; agent stops at PR.
