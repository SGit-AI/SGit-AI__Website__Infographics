# 03 — House Style and the Generator Pipeline

## Inherited verbatim from graphs.sgit.ai / newsroom.sgit.ai

- `assets/site.css` and `assets/nav.js` are copied byte-for-byte from
  newsroom.sgit.ai, with a small "infographics.sgit.ai additions" block appended to
  `site.css` for the gallery grid (`.gallery`, `.gcard`, `.gfull-pending`). The
  shared design language is deliberately not redrawn — see the file's own header
  comment.
- `admin/build/chrome.py` — same contract: the single definition of nav and footer,
  rewritten across every page on each run. Adapted for this site's own two-group nav
  (see `02__site-architecture.md`) and sibling link list.
- `admin/build/validate.js` — same core checks 1–7 (version agreement, links,
  canonical, agent surface, key-leak tripwire, block balance, the agent block). Checks
  8–9 on newsroom.sgit.ai (the provenance contract, the redaction watch-list) do not
  apply here — this site does not republish previously-published prose, so there is no
  provenance-block contract to enforce, and there is no redaction watch-list because
  no sensitive source material flows through this repository. In their place, a new
  **check 8: the catalogue contract**, specific to this site — see
  `01__catalogue-schema-and-storage.md`.
- `.github/workflows/deploy-pages.yml` — identical validate → tag-release → deploy
  pipeline, same triggers, same tag-agreement logic.

## New to this site: `admin/build/gen_library.py`

No sibling site has an equivalent generator, because no sibling site's content is
structured as "many independent folders, each with an image and metadata." It plays
the role graphs.sgit.ai's `gen_documents.py` plays for that site's `documents/`
section: the single place that turns per-entry source files into the pages and
indexes a reader (or an agent) actually sees, so those never have to be hand-kept in
sync as entries are added. See the file's own docstring for exactly what it owns and
what it deliberately leaves hand-written.

## The one boundary stated everywhere on this site

**This site catalogues; it does not generate, and it does not argue.** It appears on
the front page, in `llms.txt`, and as the first line of `network/index.html`,
because the failure mode this house style exists to prevent is a reader (or an
agent) concluding that a picture existing here means either (a) this site's own
tooling produced it, or (b) the argument the picture depicts originates here rather
than on the source site named in `source_site`. Every page that shows an entry
states its `generator` and links its `source_brief` for exactly this reason.
