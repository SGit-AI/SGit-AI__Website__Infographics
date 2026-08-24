#!/usr/bin/env python3
"""The single definition of this site's nav and footer, and the tool that applies it.

Run from anywhere: python3 admin/build/chrome.py

Every page is hand-written static HTML — that stays true, because a human should be
able to open any file and edit it. What is NOT hand-maintained is the chrome: the nav
row (including the version badge that validate.js requires to agree everywhere) and
the footer columns. Those are defined once here and rewritten in place across the
tree, which is what stops the site from drifting as it grows. Carried over from
newsroom.sgit.ai and graphs.sgit.ai — same tool, same contract.

Adding a page: add it to NAV or FOOTER if it belongs there, write the file with a
`<nav class="site">` / `<footer class="site">` block (empty is fine — the whole block
gets replaced), then run this. The `here` state is set from the page's own path.
"""
import re
import sys
from pathlib import Path

ROOT    = Path(__file__).resolve().parents[2]
VERSION = (ROOT / "admin/build/version.txt").read_text().strip()
GH      = "https://github.com/SGit-AI/SGit-AI__Website__Infographics"
PARENT  = "https://sgit.ai"
PARENT_TITLE = ("sgit.ai — the parent project: the vault layer and the shipped CLI. "
                "This site is the catalogue: every infographic rendered from a "
                "sgit.ai brief, stored, dated and traced back to its source")

# The nav, two levels. Each entry is (label, own page, [(sub-label, href), ...], (path prefixes)).
#
#   · A group label is always a link to a real page, never a menu-only stub.
#   · `prefixes` decides the "here" state, so a page not itself in the nav still
#     lights up the group it belongs to.
NAV = [
    ("The library", "library/index.html", [
        ("The catalogue", "library/index.html"),
    ], ("library/",)),
    ("Site", "network/index.html", [
        ("The network: sibling boundaries", "network/index.html"),
        ("Comms: tasks &amp; requests", "admin/comms.html"),
        ("Release history", "admin/versions.html"),
        ("Admin &amp; engineering", "admin/index.html"),
        ("Where we lose", "about/participant.html"),
    ], ("network/", "admin/", "about/")),
]

FOOTER = [
    ("The library", [
        ("&#8594; The catalogue", "library/index.html"),
    ]),
    ("Site", [
        ("The network: sibling boundaries", "network/index.html"),
        ("Comms: tasks &amp; requests", "admin/comms.html"),
        ("Release history", "admin/versions.html"),
        ("Admin &amp; engineering", "admin/index.html"),
        ("Where we lose", "about/participant.html"),
        ("llms.txt", "llms.txt"),
    ]),
]

BLURB = ("Every infographic here started as a markdown brief somewhere in the "
         "<b>sgit.ai</b> family — a site brief, a strategy note, a vault document — "
         "and was rendered into one visual artefact, usually by a person pasting the "
         "brief into an image model. This is where those artefacts are stored, "
         "catalogued, and kept traceable back to the brief that argued for them and "
         "the document that rendered it in prose. Part of the "
         "<a href=\"https://sgit.ai\" style=\"display:inline;padding:0\"><b>sgit.ai</b></a> "
         "network. All content CC BY 4.0; each catalogued infographic states its own "
         "licence.")
PARTNOTE = ('&#9888; Participant disclosure: published by the sgit project, which is '
            'also the source of most of the material catalogued here. '
            '<a href="{up}about/participant.html" style="display:inline;padding:0">'
            'Read the disclosure</a>.')
PARTNOTE_SELF = '&#9888; Participant disclosure: published by the sgit project. You are on the disclosure page.'
NETLINE = ('<a href="https://sgit.ai"><b>&#8593; sgit.ai</b></a> &middot; '
           '<a href="https://graphs.sgit.ai">&#8593; graphs.sgit.ai</a> &middot; '
           '<a href="https://newsroom.sgit.ai">&#8593; newsroom.sgit.ai</a> &middot; '
           '<a href="https://pki.sgit.ai">&#8593; pki.sgit.ai</a> &middot; '
           '<a href="https://nhi.sgit.ai">&#8593; nhi.sgit.ai</a> &middot; '
           '<a href="https://sg-sentinel.sgit.ai">&#8593; sg-sentinel.sgit.ai</a>')


def nav_html(rel, up):
    groups = []
    for label, own, subs, prefixes in NAV:
        active = rel == own or any(rel.startswith(pre) for pre in prefixes)
        links = "\n".join(
            f'      <a class="sl{" here" if href == rel else ""}" href="{up}{href}">{text}</a>'
            for text, href in subs)
        groups.append(
            f'    <div class="ni ni-has">\n'
            f'      <a class="nl{" here" if active else ""}" href="{up}{own}">{label}'
            f'<span class="caret">&#9662;</span></a>\n'
            f'      <div class="sub">\n{links}\n      </div>\n'
            f'    </div>')
    rows = "\n".join(groups)
    return (f'<nav class="site"><div class="row">\n'
            f'  <a class="brand" href="{up}index.html">infographics<span>.sgit.ai</span></a>\n'
            f'  <a class="parent" href="{PARENT}" title="{PARENT_TITLE}">&#8593; part of <b>sgit.ai</b></a>\n'
            f'  <span class="stage-pill">early catalogue</span>\n'
            f'  <a class="ver" href="{up}admin/versions.html" title="Site release history">{VERSION}</a>\n'
            f'  <button class="nav-toggle" type="button" aria-expanded="false" aria-label="Menu">Menu</button>\n'
            f'  <div class="nav-items">\n{rows}\n  </div>\n'
            f'  <a class="gh" href="{GH}">&#9733; GitHub</a>\n'
            f'  <script src="{up}assets/nav.js" defer></script>\n'
            f'</div></nav>')


def footer_html(rel, up):
    partnote = PARTNOTE_SELF if rel == "about/participant.html" else PARTNOTE.format(up=up)
    md_twin  = f' &middot; <a href="{up}index.md">this page as markdown</a>' if rel == "index.html" else ""
    cols = "\n".join(
        "  <div>\n"
        f"    <h4>{head}</h4>\n"
        + "\n".join(f'    <a href="{l if l.startswith("http") else up + l}">{t}</a>' for t, l in links)
        + "\n  </div>"
        for head, links in FOOTER)
    return (f'<footer class="site"><div class="cols">\n'
            f'  <div>\n'
            f'    <div class="brandline">infographics<span>.sgit.ai</span></div>\n'
            f'    <p>{BLURB}</p>\n'
            f'    <p class="netline">{NETLINE}</p>\n'
            f'    <p class="partnote">{partnote}</p>\n'
            f'    <p class="verline">site <a href="{up}admin/versions.html">{VERSION}</a> &middot; '
            f'<a href="{up}admin/index.html">engineering</a>{md_twin}</p>\n'
            f'  </div>\n{cols}\n</div></footer>')


def stamp_text_twins():
    """The version also appears in llms.txt and index.md, and validate.js enforces that
    it agrees. Own it here rather than hand-editing it every release."""
    out = []
    llms = ROOT / "llms.txt"
    if llms.exists():
        t = llms.read_text()
        t2, n = re.subn(r"Site version: v\d+\.\d+\.\d+", f"Site version: {VERSION}", t, count=1)
        if n and t2 != t:
            llms.write_text(t2)
            out.append("llms.txt")
    md = ROOT / "index.md"
    if md.exists():
        t = md.read_text()
        t2, n = re.subn(r"&middot; site v\d+\.\d+\.\d+ &middot;", f"&middot; site {VERSION} &middot;", t, count=1)
        if n and t2 != t:
            md.write_text(t2)
            out.append("index.md")
    return out


def main():
    changed = []
    for path in sorted(ROOT.rglob("*.html")):
        if ".git" in path.parts:
            continue
        rel  = path.relative_to(ROOT).as_posix()
        up   = "../" * (len(path.relative_to(ROOT).parts) - 1)
        text = path.read_text()
        before = text
        text, n_nav  = re.subn(r'<nav class="site">.*?</nav>', lambda _: nav_html(rel, up),
                               text, count=1, flags=re.S)
        text, n_foot = re.subn(r'<footer class="site">.*?</footer>', lambda _: footer_html(rel, up),
                               text, count=1, flags=re.S)
        if not n_nav or not n_foot:
            missing = " and ".join(x for x in (("nav" if not n_nav else ""),
                                               ("footer" if not n_foot else "")) if x)
            print(f"  ! {rel}: missing {missing} block", file=sys.stderr)
        if text != before:
            path.write_text(text)
            changed.append(rel)
    changed += stamp_text_twins()
    print(f"chrome: {VERSION} applied — {len(changed)} file(s) updated")
    for c in changed:
        print(f"  · {c}")


if __name__ == "__main__":
    try:
        main()
    except BrokenPipeError:
        sys.stdout = None
