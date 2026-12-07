#!/usr/bin/env python3
"""PreToolUse (Bash): a `git commit` that changes Kotlin needs newer, passing JUnit reports.

A floor, not the full gate: it proves SOME unit-test task ran and passed after the last
Kotlin edit, not that every suite ran. Fix: `./gradlew testDebugUnitTest`
(add `--rerun` if Gradle reports it up to date).
Fails closed: any unexpected error blocks the commit (exit 2).
"""
import glob
import json
import os
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

SOURCE = re.compile(r"\.kts?$")
REPORTS = "*/build/test-results/*/TEST-*.xml"
GIT_COMMIT = re.compile(r"\bgit(?:\s+-[cC]\s+\S+|\s+--?\S+)*\s+commit\b")


def block(message):
    print(f"Commit blocked: {message}", file=sys.stderr)
    sys.exit(2)


def changed_kotlin_files():
    # Staged files plus tracked files modified in the working tree, so `git commit -a`
    # and `git add x && git commit` in one command are both covered.
    names = set()
    for args in (["git", "diff", "--cached", "--name-only"], ["git", "diff", "--name-only"]):
        out = subprocess.run(args, capture_output=True, text=True, check=True).stdout
        names.update(line for line in out.splitlines() if SOURCE.search(line))
    return [name for name in names if os.path.exists(name)]


def main():
    command = json.load(sys.stdin).get("tool_input", {}).get("command", "")
    if not GIT_COMMIT.search(command):
        return

    os.chdir(os.environ.get("CLAUDE_PROJECT_DIR", os.getcwd()))
    sources = changed_kotlin_files()
    if not sources:
        return

    reports = glob.glob(REPORTS)
    if not reports:
        block("no JUnit reports found. Run `./gradlew testDebugUnitTest` first.")

    newest_source = max(os.path.getmtime(path) for path in sources)
    newest_report = max(os.path.getmtime(path) for path in reports)
    if newest_report < newest_source:
        block("Kotlin changed after the last test run. Run `./gradlew testDebugUnitTest` "
              "(add `--rerun` if Gradle says up to date).")

    failed = []
    for path in reports:
        root = ET.parse(path).getroot()
        if int(root.get("failures", 0)) + int(root.get("errors", 0)) > 0:
            failed.append(root.get("name", os.path.basename(path)))
    if failed:
        block(f"{len(failed)} test class(es) failing in the latest reports, e.g. {failed[0]}.")


try:
    main()
except SystemExit:
    raise
except Exception as error:  # fail closed
    print(f"tests_fresh hook failed ({error!r}); blocking to be safe.", file=sys.stderr)
    sys.exit(2)
