# SCRUM-20 Requirements — Task Me host-root CLI

## Objective
Implement host-root configuration and a reusable Task Me CLI that operates on an external superproject instead of assuming Task Me is the project root.

## Acceptance criteria
1. CLI accepts external host root, config root, UA root and output root without path escape.
2. CLI preserves output-only planning and does not mutate product source.
3. CLI can validate against a fixture external host.
4. Existing sample-app/dashboard assumptions are isolated from skills-only usage.
5. Package and docs describe plug-and-play usage for DW SUPER skill source.
