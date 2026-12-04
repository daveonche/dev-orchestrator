# Workflow Session State

Last updated: 2026-12-04

- Task: Fix the 18 CI test failures so `release auto` can run, then release.
- Last completed: Fixed all 18 failures in four test files: run filters now require --name so the launcher's unnamed uid-home probe run is excluded, and FOREIGN_UID yields 1002 when the suite itself runs as uid 1001; post-fix suite run completed with no failures.
- Next: Run `release auto` (log-redirect form per AGENTS.md).


