# SGit-AI__Website__Infographics

A catalogue of infographics rendered from `*.sgit.ai` briefs — one image, one
`metadata.json` tracing it back to the brief and site it came from, per entry.

Live site: https://infographics.sgit.ai (GitHub Pages, deployed from `dev`).

## Structure

- `index.html` — the front page: the idea, how an entry gets here, an honest "what
  this is right now" strip
- `library/` — the catalogue. One folder per entry (`library/<slug>/`), each with an
  `index.html` detail page and a `metadata.json`; `library/data/catalogue.json` is
  the generated machine-readable index
- `network/` — sibling boundaries: what this site would duplicate if careless, and
  where the boundary against graphs.sgit.ai, newsroom.sgit.ai and the documented
  `dev.tools.sgraph.ai/infographic-gen` pipeline actually sits
- `about/participant.html` — the participant disclosure, the licence position, and
  where this site's own catalogue is thin
- `admin/` — engineering: comms (asks & tasks), versions, build tooling
- `admin/build/chrome.py` — the single definition of nav and footer, applied across
  every page
- `admin/build/gen_library.py` — generates the gallery grid and
  `library/data/catalogue.json` from each entry's `metadata.json`
- `admin/build/validate.js` — the pre-release gate, including this site's own
  **catalogue contract** check
- `assets/site.css` — shared stylesheet (sgit.ai design language, carried over
  byte-for-byte from newsroom.sgit.ai with a gallery-specific block appended)
- `briefs/` — the brief pack this site was built from, published in full

## Adding a catalogued infographic

```
mkdir library/<slug>
# drop the image file in, write library/<slug>/metadata.json
# write library/<slug>/index.html by hand, following an existing entry
python3 admin/build/gen_library.py
python3 admin/build/chrome.py
# add the new page to sitemap.xml
node admin/build/validate.js
```

See `briefs/01__catalogue-schema-and-storage.md` for the required `metadata.json`
fields, and `admin/index.html` for the full workflow including a release.

## Release process

1. Add or update entries in `library/` (see above), then `python3 admin/build/gen_library.py`.
2. Bump `admin/build/version.txt` (vX.Y.Z, exactly once per release), add a row to
   `admin/versions.html`, update `admin/comms.html`.
3. `python3 admin/build/chrome.py` — propagates the version badge and any nav/footer
   change to every page, and stamps the version into `llms.txt` and `index.md`.
4. `node admin/build/validate.js`
5. `git commit -am "site vX.Y.Z: ..." && git push origin dev`

Every push to `dev` runs `.github/workflows/deploy-pages.yml`: validate → auto-tag
(`vX.Y.Z`, verified against `version.txt` and the commit subject, next-minor
enforced) → deploy to GitHub Pages. Pull requests run validation only. Same pipeline
as [SGit-AI__Website](https://github.com/SGit-AI/SGit-AI__Website),
[SGit-AI__Website__Graphs](https://github.com/SGit-AI/SGit-AI__Website__Graphs) and
[SGit-AI__Website__Newsroom](https://github.com/SGit-AI/SGit-AI__Website__Newsroom).

### What the gate checks

1. **Version agreement** — `version.txt` against every page badge, the release
   table, `llms.txt` and `index.md`.
2. **Internal links** — every relative `href` and `src` resolves.
3. **Canonical host** — every page declares a canonical, and every canonical and
   `og:url` points at the host in `CNAME`.
4. **The agent surface** — every section hub is named in `llms.txt`, and the
   sitemap and the tree agree in both directions.
5. **Key-leak tripwire** — nothing in the tree may look like a vault key.
6. **Block balance** — every page closes every `<div>` it opens.
7. **The agent block** — every page except `admin/` pages and
   `about/participant.html` ends with a "for an agent" block.
8. **The catalogue contract** — every `library/<slug>/metadata.json` carries the
   required fields, and a `published` entry's declared image file actually exists.

## Licence

**Code** in this repository is licensed under the Apache License 2.0 (see
`LICENSE`). **This site's own documentation and written content** — the pages,
`index.md`, `llms.txt`, the brief pack in `briefs/` — is licensed under CC BY 4.0.
**Each catalogued infographic** carries whatever licence its own `metadata.json`
states. See `LICENSES.md`.
