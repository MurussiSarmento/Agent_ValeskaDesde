# Drive Module

## Scope

Drive is currently the most concrete module under `google-agent-ops`.

Because the Google account is dedicated to the agent, Drive access may be broader than a single folder. Even so, operations should remain deliberate and traceable.

## Default posture

Allowed by default:
- list
- search
- info
- download
- export
- upload
- create folder

Require confirmation:
- delete
- broad move/rename operations
- sharing changes
- overwriting when ambiguity exists

## Current implementation

The current executable implementation lives in:

- `../google-drive-safe/scripts/gdrive_safe.py`

This module began with a single-folder safety model and is being evolved toward a dedicated-account model with guardrails.

## Practical use cases

- upload article drafts
- download review files
- organize briefings and zips
- export Docs/Sheets into local workspace artifacts
- keep operational deliverables structured

## Recommended folder conventions

Even with broad Drive access, keep structure clean:

- `OpenClaw/`
- `OpenClaw/Platao/`
- `OpenClaw/Platao/articles/`
- `OpenClaw/Platao/briefings/`
- `OpenClaw/Platao/zips/`
- `OpenClaw/ValeskaDeste/review/`

## Safety note

Broad access is acceptable only because the account is dedicated to the agent. That is not a reason to skip confirmation on destructive actions.