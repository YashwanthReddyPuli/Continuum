# Architectural and technical decision log
GitHub is the version-controlled canonical technical record. Notion is a
team-readable mirror, updated after human merge. Linear is for work, not ADRs.
Initial records: accepted = user-approved working rules; proposed = technical
direction awaiting evidence/approval in the relevant issue.

Every nontrivial choice, including a small default, dependency version,
schema name, timeout, retry, error, layout, test or data transform, must have
a short microdecision entry per issue. Trivial spelling corrections need no ADR.
Cross-cutting, costly-to-reverse, security, contract or major dependency choices
get an ADR. Name new ADRs YYYY-MM-DD-LINEARID-slug.md; micro file
micro/LINEARID.md (real ID, no shared index edits). Record changes by adding a
superseding ADR, never rewriting accepted historical reasoning. Use template.
Keep sensitive context out of public logs. Ask human to approve consequential
choices. After merge, mirror the record in Notion, include PR/commit and
status; if mirror fails tell the human and leave Linear follow-up if needed.
