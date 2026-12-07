---
name: release
description: Bump the version, write release notes, verify, and upload a draft to the Play internal track.
argument-hint: "<x.y.z>"
disable-model-invocation: true
---

Cut a Play Store release of MyBookshelf at version $ARGUMENTS. Background and constraints are in `docs/specs/operations/dependency-updates.md`.

1. **Version**: it must be semver. If none was given, show the current `versionName` from `app/build.gradle.kts` and ask.
2. **Release notes**: summarise the user-visible changes since the last release commit (`git log --grep "chore(release)" -1`) as a new top entry in `RELEASE_NOTES.md`. Leave out internal-only changes and don't present infrastructure as a feature. Also draft Play "What's new" text (500 chars max) for the owner to paste. Show both to the user for approval.
3. **Bump**: in `app/build.gradle.kts`, increment `versionCode` by 1 (it must exceed every code ever uploaded to any track) and set `versionName`. Update both version references in `docs/index.html` (badge and app-info).
4. **Verify**: `./gradlew test detekt bundleRelease`. All three must pass.
5. **Commit** on a branch: `chore(release): bump version to X.Y.Z (CODE)`. Merge to `main` only after the user agrees.
6. **Upload** (ask first): `gh workflow run release.yml --ref main -f track=internal`, then `gh run watch`. Don't push `v*` tags: old dev tags `v1.1.0`–`v1.2.1` already exist and would collide. Don't create GitHub Releases.
7. **Hand off**: the upload is a draft. Remind the user to add the release notes, roll out internal, and promote to production in the Play Console. A Play-signed build can't be installed over a locally signed one; uninstall first.
