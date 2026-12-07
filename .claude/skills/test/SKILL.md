---
name: test
description: Run unit tests (all, or a given class) and report counts and failures.
argument-hint: "[test class or all]"
---

# Run Tests

Run unit tests and report results. Optional: specify a test class.

## Arguments
$ARGUMENTS (optional: test class, or "all")

## Instructions

1. If no arguments provided, run all debug unit tests:
   ```bash
   ./gradlew testDebugUnitTest
   ```

2. If a test class is given, run `./gradlew testDebugUnitTest --tests "*<Class>"`

3. Parse the output and report:
   - Total tests run
   - Passed / Failed / Skipped counts
   - Any failure details with file:line references
   - Link to HTML report: `app/build/reports/tests/testDebugUnitTest/index.html`

4. If tests fail, suggest fixes based on the error messages
