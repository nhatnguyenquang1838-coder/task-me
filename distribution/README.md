# Task Me skills-only distribution

This directory defines the provider-owned Task Me package consumed by the DW Power distribution foundation.

## Included

- `.kiro/skills/implementation-task-architect/**`
- neutral consumer configuration defaults
- the consumer configuration schema
- repository license

## Excluded

The package never contains `.task-me`, `.ua`, generated plans, dashboard or Vercel assets, populated `.task-architect/config.json`, secrets, caches, issues, branches, or pull requests.

## Build

The publishing workflow pins the DW distribution foundation by immutable commit and derives both the release ZIP and `power-dist` branch from one validated staging tree.

Installation creates only the consumer-owned empty `.task-me` runtime root. It does not invoke Task Me or generate work items.
