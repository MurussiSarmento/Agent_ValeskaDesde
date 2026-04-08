---
name: google-drive-safe
description: Safe Google Drive access for a single approved shared folder. Use when the operator wants OpenClaw to list, download, upload, or create folders inside an explicitly approved Google Drive folder with minimal scope and clear confirmation boundaries. Especially useful for exchanging article drafts, zips, markdown files, and deliverables for agents like Platao or Valeska Deste.
---

# Google Drive Safe

Use this skill to operate on Google Drive with safe guardrails. It supports a strict single-folder mode and can also serve as the Drive module for a dedicated agent Google account under `google-agent-ops`.

## Core policy

- Treat Google Drive access as sensitive.
- In strict mode, stay inside the approved folder boundary.
- In dedicated-account mode, allow broader Drive access but keep guardrails for destructive actions.
- Do not delete anything unless the operator explicitly asks and confirms.
- Prefer creating new files/folders over overwriting existing ones.
- When credentials are missing, stop and ask for the missing setup.

## Current operating context

Current dedicated Google account:

- `valeskadeste@gmail.com`

Current approved folder ID for strict mode:

- `1roAMj311DKb-CwapyLeGfN0Rz6BVaqLt`

## Allowed operations by default

- list files and folders
- inspect file metadata
- download files
- export Google-native files when needed
- upload files
- create subfolders

## Operations that require explicit confirmation

- overwrite an existing file
- rename existing files or folders
- move files or folders
- change sharing permissions
- delete anything
- leave strict-mode folder boundaries when strict mode is enabled

## Execution model

1. Validate that credentials exist.
2. Detect whether Drive is running in `strict-folder` mode or `dedicated-account` mode.
3. If strict mode is enabled, validate the target folder against the approved folder.
4. Validate that the requested action is inside the allowed set.
5. Choose the smallest action needed.
6. Prefer dry clarity: say what will be uploaded/downloaded/listed.
7. Execute.
8. Report result clearly, including file/folder names and IDs when relevant.

## Useful command surface

The local helper should support a small, auditable command surface:

- `whoami` — inspect authenticated principal
- `ls` — list folder contents
- `search` — search within safe scope when implemented safely
- `info` — inspect file metadata
- `download` — download a file
- `export` — export Google-native files to standard formats
- `mkdir` — create a subfolder
- `upload` — upload a local file into the approved folder

Do not add delete/share/move/rename as default commands in the first safe version.

## Credentials

This skill should prefer a service account in the future, but may start with temporary OAuth if the operator chooses.

Do not store raw credentials in markdown files.

Read `references/setup.md` before first configuration or when credentials are missing.
Read `references/operations.md` when performing Drive actions or defining workflow boundaries.

## Scripts

- Use `scripts/gdrive_safe.py` for deterministic local validation and helper execution.
- Prefer JSON output for tool-driven workflows.
- If the script is still in stub mode, use it only for validation/reporting and stop before claiming real Drive execution.

## Output style

Always report:

- target folder
- intended action
- whether action was simulated or real
- resulting artifact names
- resulting file or folder IDs when available
- any missing credential or permission blocker