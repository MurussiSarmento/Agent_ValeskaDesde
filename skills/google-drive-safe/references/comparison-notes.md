# Comparison Notes from Inspected External Skills

This file records what was useful from the three inspected Google Drive skills and what should not be copied blindly.

## Skills inspected

- `google-drive`
- `google-drive-service-account`
- `google-drive-integration`

## Good parts worth borrowing

### From `google-drive`

Useful ideas:
- concise API capability overview
- concrete examples for listing, querying, metadata, download, create folder, update, move, delete, copy
- strong upload documentation

Not adopted directly:
- dependency on an external third-party gateway (`maton.ai`)
- reliance on external managed OAuth not controlled by this workspace
- broader drive-management posture than we want for a safe first version

### From `google-drive-service-account`

Useful ideas:
- practical CLI command surface (`whoami`, `ls`, `search`, `info`, `download`, `export`, `mkdir`, `upload`)
- direct Google API approach with standard library Python
- support for both OAuth refresh token and service account
- good note that service accounts only see what is shared to them
- good export/download distinction

Not adopted blindly:
- wide Drive scope by default
- immediate real execution without a folder-bound safety guard
- any implementation detail that expands beyond the approved folder boundary

### From `google-drive-integration`

Useful ideas:
- clear explanation of operational discovery flow
- emphasis on connection/auth lifecycle
- reminder to prefer prebuilt operations over custom raw calls when available

Not adopted directly:
- dependency on Membrane account and CLI
- permission/user management surface larger than needed
- delete and permission-management breadth in the first version

## Safe synthesis for `google-drive-safe`

The custom local skill should keep:

- minimal allowed operation set
- folder-bound scope
- confirmation boundaries
- clear auth diagnostics
- small auditable command surface
- explicit reporting after each action

The custom local skill should avoid:

- broad Drive admin capabilities
- hidden third-party dependencies when not strictly needed
- destructive operations by default
- claims of real execution before credentials and scope are verified