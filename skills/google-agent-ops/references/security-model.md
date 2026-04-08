# Security Model

## Identity assumption

The Google account `valeskadeste@gmail.com` is a dedicated operational identity for the agent.

## Why this matters

Because the account is dedicated, broader access is acceptable than it would be for a personal account. But broader access does not remove the need for guardrails.

## Guardrails

### Read/write allowed with normal care

- list
- inspect
- search
- create
- upload
- download
- export
- draft

### Confirmation required

- delete
- send externally
- share externally
- overwrite when ambiguous
- move/rename in bulk
- credentials or IAM changes
- billing-impacting changes
- destructive infrastructure changes

## Audit principle

Before acting, say:
1. which Google surface is involved
2. which identity is being used
3. whether the action is read-only, write, or destructive
4. what will be touched
5. what confirmation is still needed, if any

## Secret handling

- keep OAuth secrets and tokens out of markdown files
- prefer environment variables or a secret manager
- rotate credentials if exposed

## Governance principle

The account belongs to the agent, but the authority belongs to the operator.