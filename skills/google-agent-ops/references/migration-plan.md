# Migration Plan

## Goal

Evolve from a narrow Google Drive integration to a full Google operational identity for the agent.

## Current state

- `google-drive-safe` exists and has a real Drive API client
- initial assumptions were based on a single approved folder
- the operator clarified that the Google account is dedicated to the agent

## New direction

Adopt `google-agent-ops` as the umbrella skill.

Keep `google-drive-safe` as the Drive execution module, but relax its architecture so it can support:

1. `strict-folder` mode
2. `dedicated-account` mode

## Why not discard the Drive module

The Drive module already contains useful work:
- auth handling
- upload/download/export/list primitives
- safe confirmation boundaries
- real Python integration points

## Next implementation priorities

1. add configurable Drive scope mode
2. activate OAuth for the dedicated account
3. test whoami, ls, mkdir, upload
4. add Gmail module implementation
5. add Console/Cloud read-only inspection paths

## Principle

Broader access because of a dedicated account should increase usefulness, not decrease discipline.