---
name: pr-screenshots
description: Create truthful before-and-after screenshots for a pull request using the real merge base and HEAD, matched capture contracts, responsive coverage, off-branch asset hosting, and bounded PR-body updates. Requires ui-screenshot for every individual capture.
---

# PR Screenshots

Orchestrate comparison evidence for a pull request. This skill depends on `ui-screenshot`: install and read it, then route every before and after artifact through its capture and visual-verification workflow.

Repository policy overrides generic examples. Read local contribution, screenshot, responsive, environment, and pull-request instructions before starting.

## Plan the matrix

Identify the PR base branch, affected surfaces, risky breakpoints, supported themes, and states reviewers need to judge. Give every row a stable state ID and record its shared capture contract:

| State ID | Route or renderer | Viewport | Theme | Data and auth | Scroll target | Readiness signal |
|---|---|---|---|---|---|---|

Read [references/responsive-matrix.md](references/responsive-matrix.md) when layout or breakpoint behavior changed. A matched pair uses the same viewport, application state, fixtures, theme, locale, zoom, and scroll position. If a state cannot exist on one revision, explain the mismatch rather than manufacturing a false pair.

## Capture the real revisions

Read [references/git-revisions.md](references/git-revisions.md), fetch the base ref, and resolve the merge base. Create an isolated detached worktree at that exact commit for `before`; never use a stash to represent the base. Capture `after` from the exact PR HEAD and record both SHAs.

Prepare and launch each worktree according to repository instructions. Use separate ports and sessions when safe. For exclusive desktop ports or single-instance applications, run base and HEAD sequentially with failure-path cleanup.

For each matrix row:

1. Give the identical capture contract to `ui-screenshot` for the merge-base artifact.
2. Give the identical contract to `ui-screenshot` for the HEAD artifact.
3. Open and inspect both images individually and side by side.
4. Reject stale builds, unmatched content, different scroll positions, accidental loading states, or unexplained dimension changes.

Do not continue to publication merely because every expected file exists.

## Publish and update

Read [references/publish-github.md](references/publish-github.md) when GitHub is the selected host. Keep binary assets off the feature branch. Use an asset branch or another host explicitly chosen for the repository, with collision-resistant names that include the state, viewport, and revision.

Pushing an asset branch and editing a pull request are external mutations. Perform them only when the user or repository workflow authorizes them. Before writing the body back, inspect a diff of the current and proposed body.

Use [scripts/update_pr_body.py](scripts/update_pr_body.py) to replace only the marked screenshot region while preserving the rest of the PR description. The script transforms local files; it does not call GitHub.

## Handoff

Report:

- base ref, merge-base SHA, and HEAD SHA
- matrix rows completed and skipped, with reasons
- local artifact paths and hosted URLs
- visual findings from inspecting every image
- asset commit or immutable host reference
- PR-body update result and any manual QA still required
