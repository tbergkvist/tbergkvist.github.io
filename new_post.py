#!/usr/bin/env python3
"""Create a post: python3 new_post.py "My post title"."""

import argparse
from datetime import date
from pathlib import Path
import re
import shlex
import unicodedata

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("title", help="Post title (in quotes)")
args = parser.parse_args()
title = args.title.strip()
if not title or "\n" in title or "\r" in title:
    parser.error("Give the post a nonempty, single-line title.")
ascii_title = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode()
slug = re.sub(r"[^a-z0-9]+", "-", ascii_title.lower()).strip("-")
if not slug:
    parser.error("The title needs at least one letter A–Z or digit for the filename.")

root = Path(__file__).resolve().parent
path = root / "posts" / f"{slug}.md"
try:
    with path.open("x", encoding="utf-8") as post:
        post.write(f"---\ntitle: {title}\ndate: {date.today().isoformat()}\n---\n\n"
                   "Write your opening paragraph here.\n\n"
                   "## A section\n\nWrite the rest of your post here.\n")
except FileExistsError:
    parser.error(f"Post already exists: {path}")

print(f"Created {path}")
print(f"When done writing, run:\npython3 {shlex.quote(str(root / 'build.py'))}")
