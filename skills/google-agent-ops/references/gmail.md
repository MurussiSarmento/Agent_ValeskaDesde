# Gmail Module

## Goal

Use the agent's dedicated Gmail account as an operational mailbox, not as an uncontrolled autonomous sender.

## Allowed by default

- inspect mailbox status
- search messages
- read message metadata
- draft replies or outbound emails
- label and organize mailbox items when safe

## Require explicit confirmation

- sending email to external recipients
- deleting email
- changing forwarding or mailbox security settings
- mass relabeling or cleanup

## Implemented operations

- whoami for Gmail identity
- list labels
- search messages
- get message
- create draft
- send email with explicit confirmation

## Executable helper

Use:
- `../scripts/gmail_safe.py`

## Safety posture

Email is higher risk than Drive because it can trigger external consequences. Draft-first behavior is recommended.