#!/usr/bin/env python3
from __future__ import annotations

import argparse
import base64
import json
import mimetypes
import os
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

APPROVED_FOLDER_ID = "1roAMj311DKb-CwapyLeGfN0Rz6BVaqLt"
DEFAULT_SCOPE = "https://www.googleapis.com/auth/drive"
DRIVE_API_BASE = "https://www.googleapis.com/drive/v3"
UPLOAD_API_BASE = "https://www.googleapis.com/upload/drive/v3/files"
FOLDER_MIME = "application/vnd.google-apps.folder"
GOOGLE_NATIVE_PREFIX = "application/vnd.google-apps."
ALLOWED_DEFAULT_ACTIONS = {"whoami", "ls", "search", "info", "download", "export", "upload", "mkdir"}
SHARE_CONFIRMATION_ACTIONS = {"share"}


def b64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def approved_folder_id() -> str:
    return os.getenv("GOOGLE_DRIVE_APPROVED_FOLDER_ID", APPROVED_FOLDER_ID)


def auth_mode_guess() -> str:
    if os.getenv("GOOGLE_OAUTH_REFRESH_TOKEN"):
        return "oauth-refresh-token"
    if os.getenv("GOOGLE_SERVICE_ACCOUNT_KEY"):
        return "service-account"
    return os.getenv("GOOGLE_DRIVE_AUTH_MODE") or "unconfigured"


def env_summary() -> dict[str, Any]:
    keys = [
        "GOOGLE_DRIVE_APPROVED_FOLDER_ID",
        "GOOGLE_DRIVE_AUTH_MODE",
        "GOOGLE_SERVICE_ACCOUNT_KEY",
        "GOOGLE_OAUTH_CLIENT_ID",
        "GOOGLE_OAUTH_CLIENT_SECRET",
        "GOOGLE_OAUTH_REFRESH_TOKEN",
        "GOOGLE_DRIVE_SUBJECT",
    ]
    data = {}
    for k in keys:
        v = os.getenv(k)
        data[k] = {"present": bool(v), "length": len(v) if v else 0}
    return data


def json_out(data: Any) -> None:
    print(json.dumps(data, indent=2, ensure_ascii=False, sort_keys=True))


def fail(msg: str, code: int = 2) -> None:
    raise SystemExit(msg if code == 2 else code)


def load_service_account(raw_value: str) -> dict[str, Any]:
    candidate = raw_value.strip()
    if candidate.startswith("{"):
        data = json.loads(candidate)
    else:
        data = json.loads(Path(candidate).read_text())
    required = ["client_email", "private_key"]
    missing = [k for k in required if not data.get(k)]
    if missing:
        raise SystemExit(f"GOOGLE_SERVICE_ACCOUNT_KEY missing field(s): {', '.join(missing)}")
    return data


def sign_rs256(message: bytes, private_key: str) -> bytes:
    fd, key_path = tempfile.mkstemp(prefix="oc_gdrive_", text=True)
    try:
        os.write(fd, private_key.encode("utf-8"))
        os.close(fd)
        proc = subprocess.run(
            ["openssl", "dgst", "-sha256", "-sign", key_path],
            input=message,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        if proc.returncode != 0:
            raise SystemExit(proc.stderr.decode("utf-8", "replace").strip() or "openssl signing failed")
        return proc.stdout
    finally:
        try:
            os.unlink(key_path)
        except OSError:
            pass


def mint_access_token(sa: dict[str, Any], scope: str, subject: str | None) -> str:
    now = int(time.time())
    header = {"alg": "RS256", "typ": "JWT"}
    claim = {
        "iss": sa["client_email"],
        "scope": scope,
        "aud": sa.get("token_uri", "https://oauth2.googleapis.com/token"),
        "iat": now,
        "exp": now + 3600,
    }
    if subject:
        claim["sub"] = subject
    signing_input = (
        f"{b64url(json.dumps(header, separators=(',', ':')).encode())}."
        f"{b64url(json.dumps(claim, separators=(',', ':')).encode())}"
    )
    signature = sign_rs256(signing_input.encode("ascii"), sa["private_key"])
    assertion = f"{signing_input}.{b64url(signature)}"
    payload = urllib.parse.urlencode(
        {
            "grant_type": "urn:ietf:params:oauth:grant-type:jwt-bearer",
            "assertion": assertion,
        }
    ).encode("utf-8")
    req = urllib.request.Request(
        sa.get("token_uri", "https://oauth2.googleapis.com/token"),
        data=payload,
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")
        raise SystemExit(f"Token exchange failed: HTTP {exc.code}: {detail}")
    return data["access_token"]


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
        "https://oauth2.googleapis.com/token",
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


def get_access_token(scope: str, subject: str | None) -> tuple[str, str]:
    oauth_refresh_token = os.getenv("GOOGLE_OAUTH_REFRESH_TOKEN")
    service_account_key = os.getenv("GOOGLE_SERVICE_ACCOUNT_KEY")
    if oauth_refresh_token:
        return refresh_oauth_access_token(oauth_refresh_token), "oauth-refresh-token"
    if service_account_key:
        sa = load_service_account(service_account_key)
        return mint_access_token(sa, scope, subject), "service-account"
    raise SystemExit(
        "Configure GOOGLE_OAUTH_REFRESH_TOKEN or GOOGLE_SERVICE_ACCOUNT_KEY before real Drive operations"
    )


def drive_request_json(method: str, path: str, token: str, params: dict[str, Any] | None = None, body: dict[str, Any] | None = None) -> dict[str, Any]:
    url = f"{DRIVE_API_BASE}{path}"
    if params:
        url += "?" + urllib.parse.urlencode(params, doseq=True)
    data = None if body is None else json.dumps(body).encode("utf-8")
    headers = {"Authorization": f"Bearer {token}"}
    if body is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")
        raise SystemExit(f"Drive API failed: HTTP {exc.code}: {detail}")


def drive_request_bytes(method: str, url: str, token: str, data: bytes | None = None, content_type: str | None = None) -> bytes:
    headers = {"Authorization": f"Bearer {token}"}
    if content_type:
        headers["Content-Type"] = content_type
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req) as resp:
            return resp.read()
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")
        raise SystemExit(f"Drive request failed: HTTP {exc.code}: {detail}")


def common_file_params(limit: int) -> dict[str, Any]:
    return {
        "pageSize": limit,
        "includeItemsFromAllDrives": "true",
        "supportsAllDrives": "true",
        "fields": "files(id,name,mimeType,parents,driveId,webViewLink,createdTime,modifiedTime,size),nextPageToken",
    }


def info_file(file_id: str, token: str) -> dict[str, Any]:
    return drive_request_json(
        "GET",
        f"/files/{file_id}",
        token,
        {
            "fields": "id,name,mimeType,parents,driveId,owners(displayName,emailAddress),webViewLink,webContentLink,createdTime,modifiedTime,size,description,trashed,shared,capabilities",
            "supportsAllDrives": "true",
        },
    )


def ensure_safe_folder(target_folder_id: str) -> None:
    if target_folder_id != approved_folder_id():
        raise SystemExit(
            f"Refusing action outside approved folder. effective={approved_folder_id()} requested={target_folder_id}"
        )


def file_has_approved_ancestor(file_id: str, token: str) -> bool:
    approved = approved_folder_id()
    current = file_id
    seen: set[str] = set()
    while current and current not in seen:
        seen.add(current)
        if current == approved:
            return True
        meta = drive_request_json(
            "GET",
            f"/files/{current}",
            token,
            {"fields": "id,parents", "supportsAllDrives": "true"},
        )
        parents = meta.get("parents") or []
        if not parents:
            return False
        current = parents[0]
    return False


def ensure_parent_is_approved(parent_id: str, token: str) -> None:
    approved = approved_folder_id()
    if parent_id == approved:
        return
    if not file_has_approved_ancestor(parent_id, token):
        raise SystemExit(
            f"Refusing action outside approved folder tree. approved={approved} requested_parent={parent_id}"
        )


def ensure_file_inside_approved_folder(file_meta: dict[str, Any], token: str) -> None:
    parents = file_meta.get("parents") or []
    approved = approved_folder_id()
    if approved in parents:
        return
    for parent in parents:
        if file_has_approved_ancestor(parent, token):
            return
    raise SystemExit(
        f"Refusing action on file outside approved folder tree. approved={approved} parents={parents}"
    )


def write_output(data: bytes, out_path: str | None, text: bool = False) -> None:
    if out_path:
        path = Path(out_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        if text:
            path.write_text(data.decode("utf-8"))
        else:
            path.write_bytes(data)
        print(str(path))
        return
    if text:
        sys.stdout.write(data.decode("utf-8"))
        if not data.endswith(b"\n"):
            sys.stdout.write("\n")
    else:
        sys.stdout.buffer.write(data)


def cmd_validate(args):
    effective = approved_folder_id()
    payload = {
        "approved_folder_expected": APPROVED_FOLDER_ID,
        "approved_folder_effective": effective,
        "folder_match": effective == APPROVED_FOLDER_ID,
        "auth_mode_guess": auth_mode_guess(),
        "env": env_summary(),
        "real_api_ready": bool(os.getenv("GOOGLE_OAUTH_REFRESH_TOKEN") or os.getenv("GOOGLE_SERVICE_ACCOUNT_KEY")),
    }
    json_out(payload)
    return 0 if effective == APPROVED_FOLDER_ID else 2


def cmd_whoami(args):
    token, mode = get_access_token(args.scope, args.subject)
    data = drive_request_json(
        "GET",
        "/about",
        token,
        {
            "fields": "user(displayName,emailAddress,permissionId),storageQuota(limit,usage,usageInDrive,usageInDriveTrash)",
            "supportsAllDrives": "true",
        },
    )
    data["auth_mode"] = mode
    data["approved_folder"] = approved_folder_id()
    json_out(data)
    return 0


def cmd_ls(args):
    ensure_safe_folder(args.folder_id)
    token, mode = get_access_token(args.scope, args.subject)
    params = common_file_params(args.limit)
    params["q"] = f"'{args.folder_id}' in parents and trashed = false"
    params["corpora"] = "allDrives"
    params["orderBy"] = args.order_by
    data = drive_request_json("GET", "/files", token, params)
    payload = {
        "auth_mode": mode,
        "approved_folder": approved_folder_id(),
        "folder_id": args.folder_id,
        "files": data.get("files", []),
        "nextPageToken": data.get("nextPageToken"),
    }
    json_out(payload)
    return 0


def cmd_search(args):
    token, mode = get_access_token(args.scope, args.subject)
    approved = approved_folder_id()
    scoped_query = f"'{approved}' in parents and trashed = false and ({args.query})"
    params = common_file_params(args.limit)
    params["q"] = scoped_query
    params["corpora"] = "allDrives"
    params["orderBy"] = args.order_by
    data = drive_request_json("GET", "/files", token, params)
    payload = {
        "auth_mode": mode,
        "approved_folder": approved,
        "query": scoped_query,
        "files": data.get("files", []),
        "nextPageToken": data.get("nextPageToken"),
    }
    json_out(payload)
    return 0


def cmd_info(args):
    token, mode = get_access_token(args.scope, args.subject)
    data = info_file(args.file_id, token)
    ensure_file_inside_approved_folder(data, token)
    data["auth_mode"] = mode
    data["approved_folder"] = approved_folder_id()
    json_out(data)
    return 0


def cmd_download(args):
    token, _mode = get_access_token(args.scope, args.subject)
    meta = info_file(args.file_id, token)
    ensure_file_inside_approved_folder(meta, token)
    url = f"{DRIVE_API_BASE}/files/{args.file_id}?alt=media&supportsAllDrives=true"
    data = drive_request_bytes("GET", url, token)
    write_output(data, args.out)
    return 0


def cmd_export(args):
    token, _mode = get_access_token(args.scope, args.subject)
    meta = info_file(args.file_id, token)
    ensure_file_inside_approved_folder(meta, token)
    if not (meta.get("mimeType") or "").startswith(GOOGLE_NATIVE_PREFIX):
        raise SystemExit("Export is only for Google-native files. Use download for regular binaries.")
    params = urllib.parse.urlencode({"mimeType": args.mime})
    url = f"{DRIVE_API_BASE}/files/{args.file_id}/export?{params}"
    data = drive_request_bytes("GET", url, token)
    write_output(data, args.out, text=args.text)
    return 0


def cmd_mkdir(args):
    token, mode = get_access_token(args.scope, args.subject)
    ensure_parent_is_approved(args.parent, token)
    body = {"name": args.name, "mimeType": FOLDER_MIME, "parents": [args.parent]}
    data = drive_request_json(
        "POST",
        "/files",
        token,
        {"supportsAllDrives": "true", "fields": "id,name,mimeType,parents,webViewLink"},
        body,
    )
    data["auth_mode"] = mode
    data["approved_folder"] = approved_folder_id()
    json_out(data)
    return 0


def cmd_upload(args):
    local_path = Path(args.path)
    if not local_path.exists() or not local_path.is_file():
        raise SystemExit(f"Local file not found: {local_path}")
    token, mode = get_access_token(args.scope, args.subject)
    ensure_parent_is_approved(args.parent, token)
    file_bytes = local_path.read_bytes()
    mime_type = args.mime or mimetypes.guess_type(local_path.name)[0] or "application/octet-stream"
    metadata = {"name": args.name or local_path.name, "parents": [args.parent]}
    boundary = "openclaw-gdrive-upload"
    parts = [
        f"--{boundary}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n".encode("utf-8"),
        json.dumps(metadata).encode("utf-8"),
        f"\r\n--{boundary}\r\nContent-Type: {mime_type}\r\n\r\n".encode("utf-8"),
        file_bytes,
        f"\r\n--{boundary}--\r\n".encode("utf-8"),
    ]
    body = b"".join(parts)
    url = f"{UPLOAD_API_BASE}?uploadType=multipart&supportsAllDrives=true&fields=id,name,mimeType,parents,webViewLink"
    resp = drive_request_bytes("POST", url, token, data=body, content_type=f"multipart/related; boundary={boundary}")
    data = json.loads(resp.decode("utf-8"))
    data["auth_mode"] = mode
    data["approved_folder"] = approved_folder_id()
    json_out(data)
    return 0


def cmd_share(args):
    token, mode = get_access_token(args.scope, args.subject)
    meta = info_file(args.file_id, token)
    ensure_file_inside_approved_folder(meta, token)
    body = {
        "type": "user",
        "role": args.role,
        "emailAddress": args.email,
    }
    data = drive_request_json(
        "POST",
        f"/files/{args.file_id}/permissions",
        token,
        {
            "supportsAllDrives": "true",
            "sendNotificationEmail": "true" if args.notify else "false",
            "fields": "id,type,role,emailAddress",
        },
        body,
    )
    payload = {
        "auth_mode": mode,
        "approved_folder": approved_folder_id(),
        "target_file": {"id": meta.get("id"), "name": meta.get("name"), "mimeType": meta.get("mimeType")},
        "permission": data,
    }
    json_out(payload)
    return 0


def cmd_plan(args):
    payload = {
        "action": args.action,
        "approved_folder": approved_folder_id(),
        "allowed_without_extra_confirmation": args.action in ALLOWED_DEFAULT_ACTIONS,
        "auth_mode_guess": auth_mode_guess(),
        "real_execution": False,
        "note": "Planning mode. Use validate or a real command for execution.",
    }
    if args.target:
        payload["target"] = args.target
    if args.local_path:
        p = Path(args.local_path)
        payload["local_path"] = str(p)
        payload["local_exists"] = p.exists()
        if p.exists() and p.is_file():
            payload["local_size_bytes"] = p.stat().st_size
            payload["local_mime_guess"] = mimetypes.guess_type(p.name)[0] or "application/octet-stream"
    json_out(payload)
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Safe Google Drive helper with approved-folder boundary")
    parser.add_argument("--scope", default=DEFAULT_SCOPE, help="OAuth scope to request")
    parser.add_argument("--subject", default=os.environ.get("GOOGLE_DRIVE_SUBJECT"), help="Optional delegated user email")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_validate = sub.add_parser("validate", help="Validate env and approved folder scope")
    p_validate.set_defaults(func=cmd_validate)

    p_whoami = sub.add_parser("whoami", help="Show active Drive principal")
    p_whoami.set_defaults(func=cmd_whoami)

    p_ls = sub.add_parser("ls", help="List children of the approved folder")
    p_ls.add_argument("folder_id")
    p_ls.add_argument("--limit", type=int, default=100)
    p_ls.add_argument("--order-by", default="folder,name_natural")
    p_ls.set_defaults(func=cmd_ls)

    p_search = sub.add_parser("search", help="Search within the approved folder only")
    p_search.add_argument("query")
    p_search.add_argument("--limit", type=int, default=25)
    p_search.add_argument("--order-by", default="folder,name_natural")
    p_search.set_defaults(func=cmd_search)

    p_info = sub.add_parser("info", help="Inspect file metadata")
    p_info.add_argument("file_id")
    p_info.set_defaults(func=cmd_info)

    p_download = sub.add_parser("download", help="Download a file from the approved folder")
    p_download.add_argument("file_id")
    p_download.add_argument("--out", required=True)
    p_download.set_defaults(func=cmd_download)

    p_export = sub.add_parser("export", help="Export a Google-native file from the approved folder")
    p_export.add_argument("file_id")
    p_export.add_argument("--mime", required=True)
    p_export.add_argument("--out")
    p_export.add_argument("--text", action="store_true")
    p_export.set_defaults(func=cmd_export)

    p_mkdir = sub.add_parser("mkdir", help="Create a subfolder inside the approved folder")
    p_mkdir.add_argument("name")
    p_mkdir.add_argument("--parent", default=APPROVED_FOLDER_ID)
    p_mkdir.set_defaults(func=cmd_mkdir)

    p_upload = sub.add_parser("upload", help="Upload a local file into the approved folder")
    p_upload.add_argument("path")
    p_upload.add_argument("--name")
    p_upload.add_argument("--parent", default=APPROVED_FOLDER_ID)
    p_upload.add_argument("--mime")
    p_upload.set_defaults(func=cmd_upload)

    p_share = sub.add_parser("share", help="Share a file or folder with a user email")
    p_share.add_argument("file_id")
    p_share.add_argument("email")
    p_share.add_argument("--role", choices=["reader", "commenter", "writer"], required=True)
    p_share.add_argument("--notify", action="store_true")
    p_share.set_defaults(func=cmd_share)

    p_plan = sub.add_parser("plan", help="Emit a safety plan for an intended action")
    p_plan.add_argument("action", choices=["whoami", "ls", "search", "info", "download", "export", "upload", "mkdir", "rename", "move", "delete", "share"])
    p_plan.add_argument("--target")
    p_plan.add_argument("--local-path")
    p_plan.set_defaults(func=cmd_plan)

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    raise SystemExit(args.func(args))


if __name__ == "__main__":
    main()
