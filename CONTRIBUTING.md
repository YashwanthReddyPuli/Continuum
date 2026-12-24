# Progressive collaboration
## Before coding
Human creates/assigns an issue in Linear; record acceptance criteria, dependencies,
phase, owner, allowed paths and whether a contract change is needed. Linear is
the only task tracker. Never use this repo or Notion as a parallel backlog.

From a clean checkout:
```bash
git fetch origin
git worktree add ../continuum-ISSUE -b feat/ISSUE-short-name origin/main
```
Replace ISSUE with the real Linear identifier. Use chore/ or fix/ when appropriate.
Each agent uses its own checkout/worktree. No long-lived agent branches.
Shared contract changes merge first, then dependent branches start or update.
Do not rebase/push another person's branch. Merge origin/main into your own
feature branch if needed; coordinate conflicts and do not force-push.

## Review and merge
1. One issue, one small PR; link to Linear using approved public-safe identifier.
2. Self-check diff, tests, decision file, data provenance and secret safety.
3. Agent opens PR and pauses; human other than author reviews and approves.
4. Human checks required CI and resolves discussion; human squash-merges only.
5. Human confirms merge; issue owner marks Linear Done and mirrors ADRs in
   Notion. Delete merged branch and remove finished worktree.
6. Start the next unblocked issue only after phase gate is human-approved.

## GitHub settings for the repository owner
Once main exists and CI has run: Settings > Rules > Rulesets, target main,
require pull request with 1 approval; dismiss stale approvals, require
conversation resolution, require passing scaffold-check (and later app checks),
block force pushes/deletion, restrict bypass including agents/admin where feasible.
Enable squash merging, disable others if desired, auto-delete head branches;
disable auto-merge. Verify teammate has collaborator access. Keep public.
Settings are **not enforced by files alone**. Verify with a test PR; never
bypass protection for a feature. Empty-repo bootstrap is the one initial
non-merge commit; no application code in it. Do not claim rules are enabled
until independently verified.
