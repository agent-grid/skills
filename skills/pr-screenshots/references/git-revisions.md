# Git revision isolation

Fetch the selected base branch before resolving the comparison:

```sh
git fetch origin <base-branch>
BASE_SHA=$(git merge-base "origin/<base-branch>" HEAD)
HEAD_SHA=$(git rev-parse HEAD)
BASE_WORKTREE=$(mktemp -d -t pr-screenshots-base-XXXXXX)
git worktree add --detach "$BASE_WORKTREE" "$BASE_SHA"
```

Verify both identities inside the worktrees before launching either build. Register cleanup for processes, browser sessions, temporary files, and worktrees before a later step can fail.

A stash only hides uncommitted changes. It does not remove feature commits, so it cannot produce a truthful merge-base screenshot.

Run the repository's documented bootstrap in each worktree. Do not copy secrets into a throwaway worktree unless repository instructions authorize that exact flow. Use matched fixtures or a stable test backend so data does not drift between revisions.

When both revisions can run concurrently, allocate distinct ports and automation sessions. When they cannot, finish and inspect the base capture, stop the complete process tree, verify port release, then launch HEAD. Cleanup must also run on interruption and failure.
