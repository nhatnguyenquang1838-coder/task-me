# SCRUM-20 Design — Task Me host mode

## Current evidence
GitHub connector readback shows `task-me@187586fb124a2687fef70c1c4a3a3b8b2cd02b09` still exposes sample Work Item Service and dashboard commands. The change must introduce a host-mode boundary without converting Task Me into a dashboard/task runner.

## Proposed design
Add a small host-mode configuration contract and CLI wrapper. The CLI resolves four roots: Task Me package root, external host root, UA graph root, and output root. All writes are constrained to the configured output root. The implementation should prefer existing validation primitives and add tests for path escape and fixture host execution.

## Non-goals
No dashboard, no production deployment, no migration, no secrets, no product source mutation.
