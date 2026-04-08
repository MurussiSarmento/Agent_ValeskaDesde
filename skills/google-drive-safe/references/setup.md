# Setup Guide

## Goal

Configure safe Google Drive access for a single approved folder.

## Current approved folder

- Folder ID: `1roAMj311DKb-CwapyLeGfN0Rz6BVaqLt`
- Human account: `valeskadeste@gmail.com`

## Recommended long-term auth

Use a Google service account and share only the approved folder with that service account.

## Temporary auth path

If the operator wants to start faster, temporary OAuth can be used, but it should still be scoped operationally to the approved folder.

## Security rules

- Never paste raw credentials into markdown files.
- Keep secrets in environment variables or a secret manager.
- Avoid granting full-drive destructive automation before the workflow is proven.
- Start with list/download/upload/create-folder only.

## Minimum configuration data needed

At least one auth method must be configured:

### Option A — Service account

- service account JSON available securely
- folder shared with service account email

### Option B — OAuth

- client credentials configured securely
- refresh token or login flow completed

## Recommended environment variables

These names are suggestions for local implementation:

- `GOOGLE_DRIVE_APPROVED_FOLDER_ID`
- `GOOGLE_DRIVE_AUTH_MODE`
- `GOOGLE_SERVICE_ACCOUNT_KEY`
- `GOOGLE_OAUTH_CLIENT_ID`
- `GOOGLE_OAUTH_CLIENT_SECRET`
- `GOOGLE_OAUTH_REFRESH_TOKEN`

## Validation checklist

- approved folder ID set correctly
- auth material available securely
- folder access tested
- list action works
- upload test works
- download test works
- create-folder test works

## Warning

Until real API wiring is completed, any local helper script is only a safety/control layer and not proof of full Drive integration.