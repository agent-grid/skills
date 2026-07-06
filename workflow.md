## Working in a worktree

`.env` and `website/.env` are gitignored, so a fresh `git worktree add` boots
empty (no DATABASE_URL, no auth secret, dev server explodes). Any agent or
human, after creating a worktree, runs the same one-liner from inside it:

```sh
bash scripts/worktree.sh   # or: pnpm worktree
```

Copies every `.env*` file from git's primary worktree — the root `agent-grid`
checkout — into the current one (works no matter which agent — Claude, Codex,
Antigravity, ... — or human created the worktree, or where it lives).
Idempotent — re-run to refresh after rotating a key.

## Implementer workflow

When you (a builder/implementer worker) finish a feature or fix:

1. **You open the PR yourself.** Don't wait for the orchestrator. `gh pr create --draft -R agent-grid/agent-grid --base main --head <your-branch> --title "..." --body "..."`. Always `--draft`.
2. **Follow the pr-flow skill template** (`~/.claude/skills/pr-flow/templates/pr-description.md`): `## Why` (1-3 sentences) → `## Screenshots` (see rule below) → `<details>Test plan</details>` → `<details>Implementation notes</details>`. NO `## What changed` section.
3. **Screenshots.** If your diff touches user-visible UI (component, page, style change), you MUST capture a real screenshot. Placeholders are only acceptable when the change is truly invisible (config, infra, docs-only, or a hidden behavioral fix like a keyboard shortcut). Steps:
   1. Spin up the dev server: `pnpm run dev` (desktop) or `pnpm exec next dev` (website).
   2. Navigate to the affected surface.
   3. Screenshot with `screencapture` (macOS) or an equivalent, or use the browser pane's screenshot MCP tool if driving via an orchestrator.
   4. Save the file locally and either drag-drop into the PR conversation (fastest) or `gh` upload.
   5. Reference in the `## Screenshots` section — not a description of what it would look like.

   If you cannot take a screenshot from your sandbox (no display, no dev server available), state so explicitly in the `## Screenshots` section AND ask the orchestrator/user to capture. Don't write "placeholder" and move on.
4. **Re-read your diff against [`guidelines/code-style.md`](guidelines/code-style.md) before opening.** Iterate until the comment count is near zero.
5. **Each feedback round is a NEW commit, not an amend.** Iteration history is signal, not noise. The squash-merge at the end gives main a clean single commit; the PR shows the journey.
6. **Run `pnpm run lint` and `pnpm run typecheck` before opening.** Semicolons are ESLint-enforced (rule 14); the lint must pass.

## Review loop (orchestrator)

When the orchestrator opens a draft PR for a feature, this is the standing flow until verdicts converge:

1. **Spawn reviewers.** Claude QA worker + Codex one-shot worker (+ Grok if available). Each posts its verdict as a PR comment.
2. **On NEEDS CHANGES:** forward the consolidated findings to the builder verbatim. Don't paraphrase — the citations and `file:line` references matter for fix accuracy.
3. **On a new builder commit:** re-spawn the same reviewers against the new HEAD. Don't trust "I fixed it" — the verdict is what matters.
4. **Loop** until both reviewers return SHIP IT (or the user explicitly overrides a finding).

The orchestrator's job is not to merge — it's to keep the loop moving until the PR converges.

## QA loop (orchestrator)

After reviewers green-light:

1. **Manual QA by the user** in the dev server running on the PR's worktree. The orchestrator launches the dev server and reports the URL.
2. **User reports issues** as PR comments OR as conversational instructions.
3. **PR comments are auto-forwarded.** Any PR comment left while a builder is alive gets forwarded to that builder within the next orchestrator turn. If the builder is busy, queue and send when it idles.
4. **Done = reviewers green + user-confirmed QA pass.** "PR opened" is a milestone, not done. Don't report a PR as ready to merge unless both boxes are checked.
