#!/usr/bin/env python3
"""Generates the catalogue from library/*/metadata.json.

Run from anywhere: python3 admin/build/gen_library.py

The workflow this exists for: drop a new infographic into its own
library/<slug>/ folder — an image file plus a metadata.json describing where it
came from — and run this. It rewrites:

  - library/data/catalogue.json   the full machine-readable index (used by
                                   assets/library.js for client-side tag
                                   filtering, and citable directly by an agent)
  - library/index.html            the gallery grid, between the GALLERY markers
  - llms.txt                      the "Catalogued so far" list, between markers

It does NOT write library/<slug>/index.html — each entry's detail page is
hand-written, like every other page on this site; the chrome (nav/footer) on it
is then filled in by chrome.py the same as anywhere else. What this script owns
is the cross-cutting registries that would otherwise drift as entries are added.

Entries are sorted by date_created, newest first. A metadata.json missing a
required field is skipped with a warning here — admin/build/validate.js is what
turns that into a hard failure at release time.
"""
import json
import sys
from pathlib import Path

ROOT    = Path(__file__).resolve().parents[2]
LIBRARY = ROOT / "library"
REQUIRED = ["slug", "title", "source_site", "source_brief", "generator",
            "date_created", "date_catalogued", "tags", "licence", "status"]


def load_entries():
    entries = []
    for d in sorted(LIBRARY.iterdir()):
        if not d.is_dir() or d.name == "data":
            continue
        meta_path = d / "metadata.json"
        if not meta_path.exists():
            print(f"  ! library/{d.name}/: no metadata.json, skipped", file=sys.stderr)
            continue
        meta = json.loads(meta_path.read_text())
        missing = [f for f in REQUIRED if f not in meta or meta[f] in ("", None)]
        if missing:
            print(f"  ! library/{d.name}/metadata.json: missing {missing}, skipped", file=sys.stderr)
            continue
        entries.append(meta)
    entries.sort(key=lambda m: m["date_created"], reverse=True)
    return entries


def write_catalogue_json(entries):
    out = LIBRARY / "data" / "catalogue.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps({"entries": entries}, indent=2) + "\n")
    return "library/data/catalogue.json"


def card_html(m):
    slug = m["slug"]
    tags = " ".join(f'<span class="pill p-argued">{t}</span>' for t in m["tags"])
    if m["status"] == "published" and m.get("image"):
        thumb = f'<img src="{slug}/{m["image"]}" alt="{m.get("image_alt", m["title"])}" loading="lazy">'
    else:
        thumb = '<div class="gph"><span>Asset pending upload</span></div>'
    return (
        f'  <a class="gcard" href="{slug}/index.html">\n'
        f'    {thumb}\n'
        f'    <div class="gbody">\n'
        f'      <div class="gtags">{tags}</div>\n'
        f'      <h3>{m["title"]}</h3>\n'
        f'      <p class="gmeta">{m["source_site"]} &middot; {m["date_created"]}</p>\n'
        f'    </div>\n'
        f'  </a>')


def inject(path, start, end, body):
    text = path.read_text()
    s, e = text.find(start), text.find(end)
    if s == -1 or e == -1:
        print(f"  ! {path.relative_to(ROOT)}: markers {start!r}/{end!r} not found", file=sys.stderr)
        return False
    new_text = text[:s] + start + "\n" + body + "\n" + end + text[e + len(end):]
    if new_text != text:
        path.write_text(new_text)
        return True
    return False


def main():
    entries = load_entries()
    changed = [write_catalogue_json(entries)]

    gallery_body = "\n".join(card_html(m) for m in entries) if entries else \
        "  <p class=\"dim\">Nothing catalogued yet.</p>"
    if inject(LIBRARY / "index.html",
              "<!-- GALLERY:START -->", "<!-- GALLERY:END -->", gallery_body):
        changed.append("library/index.html")

    llms_body = "\n".join(
        f"- /library/{m['slug']}/index.html — {m['title']} ({m['source_site']}, {m['date_created']})"
        for m in entries) if entries else "- (nothing catalogued yet)"
    llms_path = ROOT / "llms.txt"
    if llms_path.exists() and inject(
            llms_path, "<!-- CATALOGUE:START -->", "<!-- CATALOGUE:END -->", llms_body):
        changed.append("llms.txt")

    print(f"gen_library: {len(entries)} entrie(s) — {len(changed)} file(s) updated")
    for c in changed:
        print(f"  · {c}")


if __name__ == "__main__":
    main()
