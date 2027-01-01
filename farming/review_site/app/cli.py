"""Command-line admin tasks. Run from the review_site folder:

  python -m app.cli create-admin "المشرف"
  python -m app.cli invite "د. أحمد" --specialty "طبيب بيطري"
  python -m app.cli import ../v2/*.jsonl
  python -m app.cli import-cards ../../crop_cards/syrian_crop_cards_v1.jsonl
  python -m app.cli agent-key "research-agent-1"
  python -m app.cli export --status approved --out approved.jsonl

Uses DATABASE_URL like the web app. Codes and keys are printed once; only hashes are stored.
"""
import argparse
import glob
import json
import os
import sys

from .auth import hash_secret, new_code
from .db import SessionLocal, init_engine
from .importer import import_lines
from .models import AgentKey, Reviewer


def _link(code: str) -> str:
    base = os.environ.get("PUBLIC_BASE_URL", "http://localhost:8000").rstrip("/")
    return f"{base}/login?code={code}"


def cmd_invite(args, admin=False):
    code = new_code()
    with SessionLocal() as db:
        r = Reviewer(name=args.name, specialty=getattr(args, "specialty", "") or "",
                     contact=getattr(args, "contact", "") or "", code_hash=hash_secret(code), is_admin=admin)
        db.add(r)
        db.commit()
        print(f"{'Admin' if admin else 'Reviewer'} #{r.id} {r.name}")
    print(f"Sign-in link (shown once): {_link(code)}")


def cmd_import(args):
    files = []
    for pattern in args.files:
        files.extend(sorted(glob.glob(pattern)) or [pattern])
    total_errors = 0
    with SessionLocal() as db:
        for path in files:
            with open(path, encoding="utf-8-sig") as fh:
                result = import_lines(db, fh, source_file=os.path.basename(path))
            print(f"{path}: {result.summary()}")
            for err in result.errors[:10]:
                print(f"  {err}")
            total_errors += len(result.errors)
    return 1 if total_errors and args.strict else 0


def cmd_import_cards(args):
    from .cards import import_cards

    with SessionLocal() as db:
        for path in args.files:
            with open(path, encoding="utf-8-sig") as fh:
                print(f"{path}: {import_cards(db, fh, source_file=os.path.basename(path)).summary()}")
    return 0


def cmd_agent_key(args):
    key = "agk_" + new_code()
    with SessionLocal() as db:
        db.add(AgentKey(name=args.name, key_hash=hash_secret(key)))
        db.commit()
    print(f"Agent key for {args.name} (shown once): {key}")


def cmd_export(args):
    from .main import export_rows

    with SessionLocal() as db:
        rows = export_rows(db, args.status)
    out = open(args.out, "w", encoding="utf-8") if args.out else sys.stdout
    for row in rows:
        out.write(json.dumps(row, ensure_ascii=False) + "\n")
    if args.out:
        out.close()
        print(f"Wrote {len(rows)} rows to {args.out}")


def main(argv=None):
    p = argparse.ArgumentParser(prog="python -m app.cli")
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("create-admin")
    a.add_argument("name")
    i = sub.add_parser("invite")
    i.add_argument("name")
    i.add_argument("--specialty", default="")
    i.add_argument("--contact", default="")
    im = sub.add_parser("import")
    im.add_argument("files", nargs="+")
    im.add_argument("--strict", action="store_true", help="exit non-zero if any line failed")
    ic = sub.add_parser("import-cards")
    ic.add_argument("files", nargs="+")
    k = sub.add_parser("agent-key")
    k.add_argument("name")
    e = sub.add_parser("export")
    e.add_argument("--status", default="", help="e.g. approved; empty for all")
    e.add_argument("--out", default="")
    args = p.parse_args(argv)

    init_engine()
    if args.cmd == "create-admin":
        cmd_invite(args, admin=True)
    elif args.cmd == "invite":
        cmd_invite(args)
    elif args.cmd == "import":
        return cmd_import(args)
    elif args.cmd == "import-cards":
        return cmd_import_cards(args)
    elif args.cmd == "agent-key":
        cmd_agent_key(args)
    elif args.cmd == "export":
        cmd_export(args)
    return 0


if __name__ == "__main__":
    os.environ.setdefault("APP_NO_AUTOCREATE", "1")
    sys.exit(main())
