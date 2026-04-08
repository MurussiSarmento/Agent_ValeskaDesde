---
name: google-agent-ops
description: Safe operational access to a dedicated Google account used by an agent. Use when the agent needs to work with Google Drive, Gmail, Google Docs/Sheets exports, and Google Cloud or Console-adjacent workflows under a single dedicated Google identity with strong confirmation boundaries for destructive or security-sensitive actions.
---

# Google Agent Ops

Use this skill when the Google account is a **dedicated operational identity for the agent**, not a personal human account.

Current dedicated account:

- `valeskadeste@gmail.com`

## Purpose

Provide one auditable operational layer for Google services used by the agent, including:

- Google Drive
- Gmail
- Google Docs / Sheets / Slides export workflows
- Google Cloud / Console-adjacent operational guidance

## Core policy

- Treat this account as an operational asset.
- Allow broad read/write capability where useful.
- Keep strong confirmation boundaries for destructive, external, or security-sensitive actions.
- Preserve auditability: say what will be touched before doing it.
- Prefer reversible actions over irreversible ones.

## Allowed by default

- list, search, inspect, download, upload, create, export
- organize files and folders with care
- read mailbox state when Gmail is implemented
- prepare drafts when Gmail is implemented
- inspect non-destructive console configuration when applicable

## Requires explicit confirmation

- deleting files or emails
- overwriting an existing artifact when ambiguity exists
- sending external email
- changing sharing permissions
- rotating or creating sensitive credentials
- billing-impacting console actions
- IAM or access-control changes
- destructive cloud actions

## Modules

### 1. Drive

Drive is the first implemented module.

Read:
- `references/drive.md`
- `references/migration-plan.md`
- `../google-drive-safe/references/setup.md`
- `../google-drive-safe/references/operations.md`

Use:
- `../google-drive-safe/scripts/gdrive_safe.py`

### 2. Gmail

Planned module for mailbox inspection, draft creation, message search, and guarded sending.

Read:
- `references/gmail.md`

### 3. Google Cloud / Console

Planned module for console-adjacent guidance, non-destructive inspection, and carefully gated changes.

Read:
- `references/cloud-console.md`

## Authentication strategy

Start with OAuth for fast activation if needed.
Migrate to service-account or more controlled auth where the Google product supports it and where that improves safety.

Do not store raw secrets in markdown files.

## Operating model

1. Identify which Google surface is involved.
2. Check whether the action is read/write/destructive/security-sensitive.
3. Choose the narrowest available operation.
4. If destructive or sensitive, ask for explicit confirmation.
5. Execute and report clearly.

## Reporting format

Always report:

- service being touched
- account identity in use
- intended action
- whether action is read-only, write, or destructive
- result or blocker
- next step