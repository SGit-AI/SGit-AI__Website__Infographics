# Licences

This repository carries two licences for its own material, and a third position for
the images it catalogues.

> **Code** in this repository is licensed under the Apache License 2.0 (see `LICENSE`).
>
> **This site's own documentation and written content** — every `.html` page,
> `index.md`, `llms.txt`, and the brief pack in `briefs/` — is licensed under the
> Creative Commons Attribution 4.0 International licence (CC BY 4.0), unless a
> specific page states otherwise.
>
> **Each catalogued infographic and its metadata** carries whatever licence its own
> `metadata.json` `licence` field states. Do not assume CC BY 4.0 applies to a stored
> image without checking that field.

## What that means here

| Path | Licence |
|---|---|
| `admin/build/*.py`, `admin/build/*.js`, `assets/*.js`, `assets/*.css`, `.github/workflows/*` | Apache License 2.0 |
| `briefs/*.md`, `briefs/*.csv`, `index.md`, `llms.txt`, every `*.html` page | CC BY 4.0 |
| `library/*/metadata.json`, `library/*/*.png` (and other stored images) | Per entry — see the entry's own `licence` field |

## Why images are handled differently

This site's own content — the pages, the brief pack, the generators — is original
work published here for the first time, so a single house licence (CC BY 4.0) fits
it cleanly. A catalogued infographic is not: it is a *rendering* of a brief published
elsewhere, made by a third-party image model, and its licensing depends on that
brief's own terms and, in principle, on the terms attached to the model that rendered
it. Stating one blanket licence for every image here would overstate what this site
actually controls. See `about/participant.html` for the fuller statement, and
`briefs/01__catalogue-schema-and-storage.md` for why the schema makes `licence` a
required field on every entry rather than an optional one.

## The decision behind it

Per the decision applied across the `*.sgit.ai` estate: unless a document explicitly
says otherwise, content on a `*.sgit.ai` website is released under CC BY 4.0. This
site's own scope note is that the blanket rule covers this site's *own* writing, and
stops at the boundary of a third party's rendered image.
