"""Verify every relative link and image in the repository's Markdown files resolves to a file."""
import re
import sys
from pathlib import Path
from urllib.parse import unquote

root = Path(__file__).resolve().parents[1]
link = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
bad = []
count = 0
for md in root.rglob("*.md"):
    if ".git" in md.parts:
        continue
    text = re.sub(r"```.*?```", "", md.read_text(encoding="utf-8"), flags=re.S)
    for target in link.findall(text):
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        path = unquote(target.split("#")[0])
        if not path:
            continue
        count += 1
        if not (md.parent / path).exists():
            bad.append(f"{md.relative_to(root)} -> {target}")
print(f"Checked {count} relative links in Markdown files")
if bad:
    print("BROKEN:\n  " + "\n  ".join(bad))
    sys.exit(1)
print("All links resolve")
