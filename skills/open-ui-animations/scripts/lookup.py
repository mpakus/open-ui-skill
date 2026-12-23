"""Find Open UI guides without downloading recordings or third-party packages."""

import argparse
import csv
import io
import json
import os
import ssl
import sys
from pathlib import Path
from urllib.parse import quote
from urllib.request import urlopen

REPO = "https://github.com/21ar/open-ui/blob/main/"
RAW = "https://raw.githubusercontent.com/21ar/open-ui/main/"
INDEX = "guides/index.json"
INVENTORY = "library/index/inventory.csv"


def read_metadata(path, root):
    if root is not None:
        return (root / path).read_text(encoding="utf-8-sig")
    context = ssl.create_default_context()
    # Some macOS Python installers leave the default CA symlink unset.
    if (sys.platform == "darwin" and not context.get_ca_certs()
            and "SSL_CERT_FILE" not in os.environ and "SSL_CERT_DIR" not in os.environ
            and Path("/etc/ssl/cert.pem").is_file()):
        context.load_verify_locations(cafile="/etc/ssl/cert.pem")
    with urlopen(RAW + path, timeout=20, context=context) as response:
        return response.read().decode("utf-8-sig")


def search(args):
    index = json.loads(read_metadata(INDEX, args.root))
    entries, apps = index["entries"], index["apps"]
    if not isinstance(entries, dict) or not isinstance(apps, dict):
        raise ValueError("Expected entries and apps mappings in the guide index")

    rows = csv.DictReader(io.StringIO(read_metadata(INVENTORY, args.root)))
    required = {"section", "ID", "app", "title", "interaction", "description", "video"}
    missing = required.difference(rows.fieldnames or [])
    if missing:
        raise ValueError("Missing inventory columns: " + ", ".join(sorted(missing)))

    tags = {tag.casefold() for tag in args.tags}
    matches = []
    for row in rows:
        key = f"{row['section']}/{row['ID']}"
        if not row["video"] or key not in entries:
            continue
        if args.id and args.id != key:
            continue
        if args.app and args.app.casefold() != row["app"].casefold():
            continue
        labels = [t.strip() for t in row["interaction"].split(",") if t.strip()]
        if not tags.issubset(t.casefold() for t in labels):
            continue
        if args.text and not any(
            args.text.casefold() in row[field].casefold() for field in ("title", "description")
        ):
            continue

        app_guide = apps.get(row["app"])
        matches.append({
            "id": key,
            "title": row["title"],
            "app": row["app"],
            "tags": labels,
            "guide": REPO + quote(entries[key]),
            "app_guide": REPO + quote(app_guide) if app_guide else None,
            "recording": RAW + "library/" + quote(row["video"]),
        })
        if len(matches) == args.limit:
            break
    return matches


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tags", nargs="*", help="Require every tag, e.g. carousel swipe")
    parser.add_argument("--app", help="Exact app name, ignoring case")
    parser.add_argument("--text", help="Phrase in the title or description, ignoring case")
    parser.add_argument("--id", help="Exact section and ID, e.g. shots/2202 or motion/097")
    parser.add_argument("--limit", type=int, default=5, help="Maximum results (default 5)")
    parser.add_argument("--root", type=Path, help="Read a local 21ar/open-ui checkout offline")
    args = parser.parse_args()
    if not (args.tags or args.app or args.text or args.id):
        parser.error("Provide a tag, --app, --text, or --id")
    if args.limit < 1:
        parser.error("--limit must be positive")
    try:
        matches = search(args)
    except (OSError, ValueError, KeyError, TypeError, csv.Error) as error:
        parser.error(f"Cannot read Open UI metadata ({error}). Check the source or use --root.")
    print(json.dumps(matches, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
