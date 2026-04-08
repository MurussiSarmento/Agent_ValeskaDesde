# Operations Guide

## Scope

This skill is for a single approved folder only.

Approved folder ID:

- `1roAMj311DKb-CwapyLeGfN0Rz6BVaqLt`

## Default allowed actions

### 0. Whoami

Use for:
- checking which identity is authenticated
- confirming whether auth mode is OAuth or service account
- validating the principal before first real operation

Report at least:
- display identity when available
- email when available
- auth mode used

### 1. List

Use for:
- seeing what files already exist
- checking delivery status
- confirming folder structure

Report at least:
- name
- type
- file/folder id

### 2. Info

Use for:
- inspecting a file before download or export
- confirming mimeType
- confirming parents and metadata

Report at least:
- id
- name
- mimeType
- parents

### 3. Download

Use for:
- reviewing markdown files
- retrieving zips
- bringing article drafts into the workspace

Before download:
- confirm target file identity
- avoid ambiguous filenames when duplicates exist

### 4. Export

Use for:
- exporting Google Docs to text, PDF, or DOCX
- exporting Sheets to CSV or XLSX
- exporting Slides to PDF when needed

Before export:
- confirm source file identity
- confirm export mime type
- prefer writing to an explicit local path

### 5. Upload

Use for:
- sending zips
- sending markdowns
- delivering article drafts
- publishing generated assets for human review

Before upload:
- say the destination folder
- say whether a same-name file exists
- prefer creating a new versioned filename if unsure

### 6. Create folder

Use for:
- organizing deliverables
- separating articles, drafts, briefs, zips, or reviews

Suggested subfolders:
- `platao/`
- `platao/articles/`
- `platao/briefings/`
- `platao/zips/`
- `valeska-deste/review/`

## Implementation notes worth keeping

- Support `supportsAllDrives=true` for shared-drive compatibility when real API wiring is added.
- Prefer explicit output paths on download/export.
- Prefer multipart upload for small-to-medium files when metadata and content need to be sent together.
- Prefer JSON output in automation paths.

## Confirmation-required actions

### Overwrite

Require explicit confirmation if a same-name file will be replaced.

### Rename or move

Require explicit confirmation because these actions affect traceability.

### Delete

Require explicit confirmation every time.

### Permission changes

Require explicit confirmation every time.

## Reporting pattern

After each action, report:

1. action performed
2. target folder or file
3. real vs simulated execution
4. result
5. blocker or next step