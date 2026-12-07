---
name: commit
description: Review the working tree and create one conventional commit.
disable-model-invocation: true
---

# Commit Changes

Commit the current changes as one conventional commit, `type(scope): description`, with the scope taken from the feature package touched (`bookclub`, `network`, `ui`…). Stage only files that belong to the change, never build output, secrets or `local.properties`/`keystore.properties`. Show the resulting `git log --oneline -3`.

No "Co-Authored-By" footers or "Generated with Claude Code" signatures (also enforced by `attribution` in `.claude/settings.json`).
