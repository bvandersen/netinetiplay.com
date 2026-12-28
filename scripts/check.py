#!/usr/bin/env python3
"""Before a deploy: nothing left to fill in, every local link leads somewhere, the privacy policy has what Google Play asks for."""
import pathlib
import re
import sys

root = pathlib.Path(__file__).resolve().parent.parent / "public"
bad = []
for page in root.rglob("*.html"):
    text = page.read_text()
    if "TODO" in text:
        bad.append(f"{page.name}: something is still to be filled in")
    for link in re.findall(r'(?:href|src)="([^"]+)"', text):
        if link.startswith("#"):
            if f'id="{link[1:]}"' not in text:
                bad.append(f"{page}: no {link}")
        elif link.startswith("/"):
            link = link.split("?")[0]
            target = root / link.lstrip("/")
            if not (target / "index.html" if link.endswith("/") else target).is_file():
                bad.append(f"{page}: {link} leads nowhere")
policy = (root / "privacy/index.html").read_text()
for need in ("<h1>Privacy policy</h1>", "Neti Neti", "Harmonini", "mailto:", "Your rights", "delete"):
    if need not in policy:
        bad.append(f"privacy policy: {need!r} is missing")
print("\n".join(bad) or "ok")
sys.exit(bool(bad))
