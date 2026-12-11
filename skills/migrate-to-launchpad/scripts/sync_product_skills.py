#!/usr/bin/env python3
"""Sync the Launchpad product skills that a Launchpad environment publishes.

Optional helper for the migrate-to-launchpad skill (references/11-product-skills-sync.md).
Python 3 standard library only. It never touches the source repository.

  receive  Wait for one HTTP POST on 127.0.0.1 and save its body as the skills archive.
           The body may be the raw ZIP or its base64 text (as MCP resource reads return it).
  inspect  Print the archive's fingerprint and skill list as JSON.
  install  Safely extract the archive to a staging folder, validate every skill, and copy the
           skills into a skills root, replacing older copies (backed up to the staging folder).
           Skills that exist locally but not in the archive are reported, never deleted.
"""
import argparse
import base64
import binascii
import hashlib
import http.server
import json
import os
import re
import shutil
import stat
import sys
import tempfile
import zipfile

PROTECTED = {"migrate-to-launchpad"}
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def emit(obj):
    print(json.dumps(obj, indent=2))


def to_zip_bytes(data):
    if data[:4] == b"PK\x03\x04":
        return data
    try:
        decoded = base64.b64decode(b"".join(data.split()), validate=True)
    except (binascii.Error, ValueError):
        sys.exit("The received body is neither a ZIP archive nor base64 text.")
    if decoded[:4] != b"PK\x03\x04":
        sys.exit("The decoded body is not a ZIP archive.")
    return decoded


def cmd_receive(args):
    out = os.path.abspath(args.out)

    class Handler(http.server.BaseHTTPRequestHandler):
        def do_POST(self):
            length = int(self.headers.get("Content-Length", 0))
            body = to_zip_bytes(self.rfile.read(length))
            with open(out, "wb") as fh:
                fh.write(body)
            self.send_response(200)
            self.end_headers()
            self.wfile.write(json.dumps({"saved": out, "bytes": len(body)}).encode())

        def log_message(self, *_):
            pass

    server = http.server.HTTPServer(("127.0.0.1", args.port), Handler)
    server.timeout = args.timeout
    print(json.dumps({"listening": f"http://127.0.0.1:{args.port}/", "out": out}), flush=True)
    server.handle_request()
    if not os.path.exists(out):
        sys.exit("Timed out: nothing was received.")
    emit({"saved": out, "bytes": os.path.getsize(out)})


def frontmatter_name(skill_md):
    with open(skill_md, encoding="utf-8", errors="replace") as fh:
        text = fh.read()
    match = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
    if not match:
        return None
    name = re.search(r"^name:\s*['\"]?([^'\"\n]+?)['\"]?\s*$", match.group(1), re.M)
    return name.group(1).strip() if name else None


def safe_members(zf):
    for info in zf.infolist():
        name = info.filename
        if name.startswith(("/", "\\")) or re.match(r"^[A-Za-z]:", name) or ".." in name.replace("\\", "/").split("/"):
            sys.exit(f"Unsafe path in archive: {name}")
        if stat.S_ISLNK(info.external_attr >> 16):
            sys.exit(f"Link in archive: {name}")
    return zf.infolist()


def fingerprint(path):
    with open(path, "rb") as fh:
        sha = hashlib.sha256(fh.read()).hexdigest()
    with zipfile.ZipFile(path) as zf:
        members = safe_members(zf)
        files = [m for m in members if not m.is_dir()]
        skills = sorted({m.filename.split("/")[0] for m in files if m.filename.endswith("/SKILL.md") and m.filename.count("/") == 1})
        newest = max((m.date_time for m in files), default=None)
    return {
        "sha256": sha,
        "short": sha[:16],
        "skills": len(skills),
        "files": len(files),
        "newest_file_date": "%04d-%02d-%02d" % newest[:3] if newest else None,
        "skill_names": skills,
    }


def cmd_inspect(args):
    emit(fingerprint(args.zip))


def tree_digest(folder):
    digest = hashlib.sha256()
    for root, dirs, files in os.walk(folder):
        dirs.sort()
        for name in sorted(files):
            full = os.path.join(root, name)
            digest.update(os.path.relpath(full, folder).encode())
            with open(full, "rb") as fh:
                digest.update(fh.read())
    return digest.hexdigest()


def cmd_install(args):
    fp = fingerprint(args.zip)
    root = os.path.abspath(os.path.expanduser(args.skills_root))
    if not os.path.isdir(root):
        sys.exit(f"Skills root does not exist: {root}")
    protected = PROTECTED | set(args.keep or [])
    staging = tempfile.mkdtemp(prefix="launchpad-skills-")
    extract = os.path.join(staging, "archive")
    backup = os.path.join(staging, "replaced")
    with zipfile.ZipFile(args.zip) as zf:
        safe_members(zf)
        zf.extractall(extract)

    report = {"fingerprint": {k: v for k, v in fp.items() if k != "skill_names"}, "skills_root": root,
              "added": [], "updated": [], "unchanged": [], "skipped": [], "invalid": [],
              "local_only": [], "backup_dir": backup, "dry_run": bool(args.dry_run)}
    for name in sorted(os.listdir(extract)):
        src = os.path.join(extract, name)
        skill_md = os.path.join(src, "SKILL.md")
        if not os.path.isdir(src) or not os.path.isfile(skill_md):
            continue
        if frontmatter_name(skill_md) != name or not NAME_RE.match(name):
            report["invalid"].append(name)
            continue
        if name in protected:
            report["skipped"].append(name)
            continue
        dest = os.path.join(root, name)
        if os.path.isdir(dest):
            if tree_digest(dest) == tree_digest(src):
                report["unchanged"].append(name)
                continue
            report["updated"].append(name)
            if not args.dry_run:
                os.makedirs(backup, exist_ok=True)
                shutil.move(dest, os.path.join(backup, name))
                shutil.copytree(src, dest)
        else:
            report["added"].append(name)
            if not args.dry_run:
                shutil.copytree(src, dest)

    archive = set(fp["skill_names"])
    report["local_only"] = sorted(
        d for d in os.listdir(root)
        if d.startswith("launchpad-") and d not in archive and d not in protected
        and os.path.isfile(os.path.join(root, d, "SKILL.md"))
    )
    emit(report)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("receive")
    p.add_argument("--out", required=True)
    p.add_argument("--port", type=int, default=47811)
    p.add_argument("--timeout", type=int, default=300)
    p.set_defaults(func=cmd_receive)
    p = sub.add_parser("inspect")
    p.add_argument("--zip", required=True)
    p.set_defaults(func=cmd_inspect)
    p = sub.add_parser("install")
    p.add_argument("--zip", required=True)
    p.add_argument("--skills-root", required=True)
    p.add_argument("--keep", nargs="*", help="extra skill names never to replace")
    p.add_argument("--dry-run", action="store_true")
    p.set_defaults(func=cmd_install)
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
