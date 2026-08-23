# 01 — Catalogue Schema and Storage

**The load-bearing file in this pack.** `admin/build/validate.js` check 8 enforces
this schema; `admin/build/gen_library.py` reads it to build the gallery and
`library/data/catalogue.json`. If this file and the code ever disagree, the code
wins for what is actually enforced — update this file to match, not the reverse.

## Storage layout

```
library/
  <slug>/
    metadata.json     ← required, schema below
    index.html         ← required, hand-written detail page
    <image file>        ← required only once status is "published"
  data/
    catalogue.json     ← generated, do not hand-edit
```

`<slug>` is the URL path segment (`library/<slug>/index.html`) and must match the
`slug` field inside that entry's own `metadata.json` — `validate.js` checks the two
agree.

## The `metadata.json` schema

| Field | Type | Required | Notes |
|---|---|---|---|
| `slug` | string | yes | Must equal the folder name |
| `title` | string | yes | |
| `subtitle` | string | no | A one-line elaboration, shown on the detail page |
| `source_site` | string | yes | The `*.sgit.ai` (or other) site the brief lives on |
| `source_brief` | string (URL) | yes | The markdown source of truth |
| `source_document` | string (URL) | no | A rendered-prose version of the same brief, if one exists |
| `generator` | string | yes | Plain text: what actually produced the image. State a person pasting into a tool by hand exactly as such — do not word it to imply an automated pipeline that was not used |
| `generator_notes` | string | no | Anything a future reader should know about how faithfully the image tracks the brief |
| `date_created` | string (`YYYY-MM-DD`) | yes | The brief's or the image's own date — when the *thing* was made, not when it was catalogued |
| `date_catalogued` | string (`YYYY-MM-DD`) | yes | When this entry was added here |
| `tags` | array of strings | yes | Free text, lower-kebab preferred, used for the gallery's tag pills |
| `licence` | string | yes | The licence governing this specific image — never assume the site's blanket CC BY 4.0 applies; see `LICENSES.md` |
| `image` | string or `null` | yes (key present) | Filename of the stored image, relative to the entry's own folder. `null` when `status` is `awaiting-asset` |
| `image_alt` | string | recommended | Accessible alt text; also usable as a fallback description when no image is stored yet |
| `dimensions` | string or `null` | no | e.g. `"1024x1536"`, once known |
| `status` | `"published"` \| `"awaiting-asset"` | yes | `published` requires `image` to be set and the file to exist; `awaiting-asset` is a legitimate, gate-passing state for an entry whose source trail is real but whose image has not been supplied yet |

## Why `awaiting-asset` exists as a first-class state

The alternative was to refuse to catalogue an entry until its image file was in
hand. That would have meant either fabricating a placeholder image presented as the
real thing, or blocking the whole first release on obtaining one binary file from
the site's owner. Neither was acceptable: the first misrepresents what is actually
stored; the second makes the catalogue's own metadata contract — which is real and
useful on its own — hostage to one file transfer. `awaiting-asset` says exactly what
is true: the trail is catalogued, the picture is not yet stored. `validate.js` still
requires every other field, and `gen_library.py` renders a clearly-labelled "asset
pending" placeholder rather than a broken image link.

## Why storage is local, not a link out

Per the decision in `00__BRIEF.md` §1: the alternative — storing only a link to
wherever the image already lives (a chat export, a source site) — was rejected
because those locations are not durable and are not this project's to keep stable.
Storing the file here means this repository is the one place an infographic is
guaranteed not to disappear if the place it was first shared does.
