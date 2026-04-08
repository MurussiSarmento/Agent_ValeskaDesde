#!/usr/bin/env python3
from __future__ import annotations

import argparse
import base64
import json
import os
import urllib.error
import urllib.parse
import urllib.request
from email.message import EmailMessage
from typing import Any

TOKEN_URL = "https://oauth2.googleapis.com/token"
GMAIL_API_BASE = "https://gmail.googleapis.com/gmail/v1/users/me"
DEFAULT_SCOPE = "https://www.googleapis.com/auth/gmail.modify"


def json_out(data: Any) -> None:
    print(json.dumps(data, indent=2, ensure_ascii=False, sort_keys=True))


def refresh_oauth_access_token(refresh_token: str) -> str:
    client_id = os.getenv("GOOGLE_OAUTH_CLIENT_ID") or os.getenv("GOOGLE_CLIENT_ID")
    client_secret = os.getenv("GOOGLE_OAUTH_CLIENT_SECRET") or os.getenv("GOOGLE_CLIENT_SECRET")
    if not client_id or not client_secret:
        raise SystemExit(
            "GOOGLE_OAUTH_CLIENT_ID and GOOGLE_OAUTH_CLIENT_SECRET (or GOOGLE_CLIENT_ID / GOOGLE_CLIENT_SECRET) are required"
        )
    payload = urllib.parse.urlencode(
        {
            "client_id": client_id,
            "client_secret": client_secret,
            "grant_type": "refresh_token",
            "refresh_token": refresh_token,
        }
    ).encode("utf-8")
    req = urllib.request.Request(
        TOKEN_URL,
        data=payload,
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")
        raise SystemExit(f"OAuth token refresh failed: HTTP {exc.code}: {detail}")
    return data["access_token"]


def get_access_token() -> str:
    refresh_token = os.getenv("GOOGLE_OAUTH_REFRESH_TOKEN")
    if not refresh_token:
        raise SystemExit("GOOGLE_OAUTH_REFRESH_TOKEN is required for Gmail operations")
    return refresh_oauth_access_token(refresh_token)


def gmail_request_json(method: str, path: str, token: str, params: dict[str, Any] | None = None, body: dict[str, Any] | None = None) -> dict[str, Any]:
    url = f"{GMAIL_API_BASE}{path}"
    if params:
        url += "?" + urllib.parse.urlencode(params, doseq=True)
    data = None if body is None else json.dumps(body).encode("utf-8")
    headers = {"Authorization": f"Bearer {token}"}
    if body is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req) as resp:
            raw = resp.read().decode("utf-8")
            return json.loads(raw) if raw else {}
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")
        raise SystemExit(f"Gmail API failed: HTTP {exc.code}: {detail}")


def build_message(to: str, subject: str, body_text: str, cc: list[str] | None = None, bcc: list[str] | None = None) -> str:
    sender = os.getenv("GOOGLE_GMAIL_SENDER") or "me"
    msg = EmailMessage()
    msg["To"] = to
    msg["Subject"] = subject
    if sender != "me":
        msg["From"] = sender
    if cc:
        msg["Cc"] = ", ".join(cc)
    if bcc:
        msg["Bcc"] = ", ".join(bcc)
    msg.set_content(body_text)
    raw = base64.urlsafe_b64encode(msg.as_bytes()).decode("ascii").rstrip("=")
    return raw


def cmd_whoami(args):
    token = get_access_token()
    profile = gmail_request_json("GET", "/profile", token)
    labels = gmail_request_json("GET", "/labels", token)
    payload = {
        "profile": profile,
        "labels_count": len(labels.get("labels", [])),
        "sample_labels": labels.get("labels", [])[:10],
    }
    json_out(payload)
    return 0


def cmd_labels(args):
    token = get_access_token()
    data = gmail_request_json("GET", "/labels", token)
    json_out(data)
    return 0


def cmd_search(args):
    token = get_access_token()
    data = gmail_request_json("GET", "/messages", token, {"q": args.query, "maxResults": args.limit})
    json_out(data)
    return 0


def cmd_message(args):
    token = get_access_token()
    data = gmail_request_json("GET", f"/messages/{args.message_id}", token, {"format": args.format})
    json_out(data)
    return 0


def cmd_draft(args):
    token = get_access_token()
    raw = build_message(args.to, args.subject, args.body, args.cc, args.bcc)
    body = {"message": {"raw": raw}}
    data = gmail_request_json("POST", "/drafts", token, body=body)
    json_out(data)
    return 0


def cmd_send(args):
    if not args.confirm:
        raise SystemExit("Refusing to send email without --confirm")
    token = get_access_token()
    raw = build_message(args.to, args.subject, args.body, args.cc, args.bcc)
    body = {"raw": raw}
    data = gmail_request_json("POST", "/messages/send", token, body=body)
    json_out(data)
    return 0


def cmd_plan(args):
    payload = {
        "action": args.action,
        "requires_confirmation": args.action in {"send", "delete", "forward", "reply"},
        "has_refresh_token": bool(os.getenv("GOOGLE_OAUTH_REFRESH_TOKEN")),
        "has_client_id": bool(os.getenv("GOOGLE_OAUTH_CLIENT_ID") or os.getenv("GOOGLE_CLIENT_ID")),
        "has_client_secret": bool(os.getenv("GOOGLE_OAUTH_CLIENT_SECRET") or os.getenv("GOOGLE_CLIENT_SECRET")),
    }
    if getattr(args, "to", None):
        payload["to"] = args.to
    if getattr(args, "subject", None):
        payload["subject"] = args.subject
    json_out(payload)
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Safe Gmail helper for google-agent-ops")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_whoami = sub.add_parser("whoami", help="Show Gmail profile and sample labels")
    p_whoami.set_defaults(func=cmd_whoami)

    p_labels = sub.add_parser("labels", help="List labels")
    p_labels.set_defaults(func=cmd_labels)

    p_search = sub.add_parser("search", help="Search Gmail messages")
    p_search.add_argument("query")
    p_search.add_argument("--limit", type=int, default=10)
    p_search.set_defaults(func=cmd_search)

    p_message = sub.add_parser("message", help="Get a message by id")
    p_message.add_argument("message_id")
    p_message.add_argument("--format", default="metadata", choices=["minimal", "full", "raw", "metadata"])
    p_message.set_defaults(func=cmd_message)

    p_draft = sub.add_parser("draft", help="Create an email draft")
    p_draft.add_argument("to")
    p_draft.add_argument("subject")
    p_draft.add_argument("body")
    p_draft.add_argument("--cc", action="append")
    p_draft.add_argument("--bcc", action="append")
    p_draft.set_defaults(func=cmd_draft)

    p_send = sub.add_parser("send", help="Send an email immediately")
    p_send.add_argument("to")
    p_send.add_argument("subject")
    p_send.add_argument("body")
    p_send.add_argument("--cc", action="append")
    p_send.add_argument("--bcc", action="append")
    p_send.add_argument("--confirm", action="store_true")
    p_send.set_defaults(func=cmd_send)

    p_plan = sub.add_parser("plan", help="Plan a Gmail action")
    p_plan.add_argument("action", choices=["whoami", "labels", "search", "message", "draft", "send", "delete", "forward", "reply"])
    p_plan.add_argument("--to")
    p_plan.add_argument("--subject")
    p_plan.set_defaults(func=cmd_plan)

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    raise SystemExit(args.func(args))


if __name__ == "__main__":
    main()
