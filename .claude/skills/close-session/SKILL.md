---
name: close-session
description: Close a session by rewriting the Current state handoff in CLAUDE.local.md so the next session can pick up.
disable-model-invocation: true
---

Update `CLAUDE.local.md` (gitignored, personal) and nothing else. Create it with a single `## Current state` section if it doesn't exist.

1. **Rewrite *Current state***: last shipped version and where it is in the Play Console, the current branch and whether it is pushed or merged, what this session changed, open follow-ups, and the single next step. Replace stale lines rather than appending: git log is the history.
2. **Test state**: take numbers from the JUnit XML in `app/build/test-results/` (sum `tests`, `failures`, `errors`, `skipped`) and give the report time. Never write a count from memory. Say which suites (unit tests, detekt, `bundleRelease`, `connectedAndroidTest`) did not run this session.
3. **No standing rules here.** If the user corrected you this session and it will matter again, propose a one-line addition to `CLAUDE.md` (project fact or rule) or to memory (personal preference), and let the user decide.
4. **Keep it small.** Leave out anything that duplicates `CLAUDE.md`, memory, `docs/specs/` or the code. Cut any line that no longer changes how the next session would act. Aim for under 30 lines.

Show the user the diff when done.
