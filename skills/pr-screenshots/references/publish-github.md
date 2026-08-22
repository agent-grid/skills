# Publish on GitHub

Use a dedicated asset branch or another repository-approved host. Do not add screenshot binaries to the feature branch.

## Asset branch

Use a temporary worktree so publishing never switches the feature worktree. Fetch an existing asset branch before updating it, or create a uniquely named branch for a new comparison. Refuse to overwrite an existing filename; choose a revision-qualified name instead.

Commit only intended artifacts, push the asset branch, and verify every final URL anonymously when the repository is public. For private repositories, verify in the same authentication context reviewers will use. Record the asset commit SHA.

Branch-backed URLs can change if the branch is force-pushed. Prefer immutable commit URLs when the hosting surface renders them correctly; otherwise record the branch and asset commit together.

## Bounded body update

Resolve the installed `pr-screenshots` skill directory from the active agent's skill metadata, then run the updater shipped inside it. For example:

```sh
PR_SCREENSHOTS_SKILL=/absolute/path/to/installed/pr-screenshots
python3 "$PR_SCREENSHOTS_SKILL/scripts/update_pr_body.py" \
  --body current-pr-body.md \
  --screenshots screenshot-content.md \
  --output proposed-pr-body.md
```

The result uses these markers:

```markdown
## Screenshots

<!-- pr-screenshots:begin -->
...
<!-- pr-screenshots:end -->
```

On the first run, the script replaces only the structurally bounded `## Screenshots` section, stopping before the next flush-left level-two heading or flush-left `<details>` block. Indented H2 and `<details>` lines are literal content, not structural boundaries. Screenshot content must not contain a flush-left H2; intentional leading whitespace keeps a line literal.

Later runs replace only the marker-bounded region. A valid legacy `agq-screenshots` pair is migrated once to the canonical markers while surrounding text stays byte-for-byte unchanged. The updater rejects malformed, duplicate, or mixed marker states instead of guessing.

Inspect the body diff before mutation:

```sh
diff -u current-pr-body.md proposed-pr-body.md
```

After authorization, update with the repository's normal GitHub CLI or API flow, then fetch the body again and confirm that unrelated sections are unchanged and hosted images render.
