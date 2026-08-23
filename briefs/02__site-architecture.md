# 02 — Site Architecture

## Pages, v0.1.0

| Path | Purpose |
|---|---|
| `/index.html` (+ `index.md` twin) | Front page: the idea in three steps, an honest "what this is right now" stat strip, what the site is not |
| `/library/index.html` | The gallery: every entry, newest first. Generated card grid, hand-written surrounding copy |
| `/library/<slug>/index.html` | One detail page per entry: the image (or an "asset pending" placeholder), the full source trail, licence, tags |
| `/library/data/catalogue.json` | Generated machine-readable index of every entry |
| `/network/index.html` | Sibling boundaries — where this site stops and graphs.sgit.ai / newsroom.sgit.ai / the infographic-gen pipeline start |
| `/about/participant.html` | Participant disclosure — who publishes this, and where the catalogue is thin |
| `/admin/index.html` | How this site is built: the pipeline, the gate, the generators, the repo tree |
| `/admin/comms.html` | Open requests and standing tasks, in public |
| `/admin/versions.html` | Release history |
| `/llms.txt`, `/sitemap.xml`, `/robots.txt`, `/CNAME` | Site mechanics |

## What v0.1.0 deliberately does not have

- **No tag-index pages** (`/tags/<tag>/`) — with one entry, a filterable tag index has
  nothing to filter. `admin/comms.html` T2 tracks adding client-side filtering to
  `/library/index.html` once there are enough entries.
- **No `documents/` section mirroring `briefs/` as rendered HTML** — unlike
  graphs.sgit.ai's `gen_documents.py`, this pack's briefs are linked directly as raw
  markdown from `admin/index.html` rather than rendered into their own HTML reader
  pages. Revisit if the pack grows large enough that raw markdown stops being a
  comfortable read.
- **No generator that produces `library/<slug>/index.html` itself** — each entry's
  detail page is hand-written, following the pattern of the first one. `admin/comms.html`
  T1 tracks generalising this once a second entry exists to generalise from.

## Why the nav has only two top-level groups

"The library" and "Site" — thinner than every sibling site's four-or-five-group nav.
This is a stated choice, not an oversight: a nav group implies a section with real
depth, and at one entry, a "Tags," "About the pipeline," or "Getting started" group
would each have been one link deep. The nav is expected to grow groups as the
catalogue and its supporting pages grow, not to be padded to look mature before it
is.
