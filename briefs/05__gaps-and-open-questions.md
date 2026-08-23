# 05 — Gaps and Open Questions

Stated in public, following house convention, and mirrored on `admin/comms.html` and
`network/index.html` so a reader does not need to find this file to see them.

## Gaps

- **G1 — The one entry has no stored image.** `library/what-the-graphs-found/`
  carries a complete, real source trail and a hand-written detail page, but
  `status: "awaiting-asset"` — the actual rendered PNG has not been supplied and
  dropped into the folder. This was a deliberate scope decision for v0.1.0 (see
  `01__catalogue-schema-and-storage.md`, "Why `awaiting-asset` exists"), not an
  oversight: the alternative was either fabricating a look-alike image and presenting
  it as the user's real artefact, or blocking the whole release on one file transfer.
  Neither was acceptable, so the metadata contract shipped and the image is tracked
  as `admin/comms.html` request N1.
- **G2 — No detail-page generator.** `library/<slug>/index.html` is hand-written for
  the one entry that exists. With a sample size of one, generalising the pattern into
  a template would be guessing at a shape from a single data point.
- **G3 — No tag filtering, no tag-index pages.** Deferred until there is enough
  content for either to do real work.

## Open questions

See `network/index.html#open` (Q1–Q3): whether this site should stay hand-curated or
eventually pull candidates from sibling `briefs/` folders automatically; how a
re-rendered infographic from an updated brief should be versioned; and whether
`library/data/catalogue.json` should eventually federate across sites or stay this
one repository's local index.

## What would resolve G1 fastest

The site's owner supplying the actual image file — by upload, by path, or by URL —
so it can be dropped into `library/what-the-graphs-found/`, `metadata.json` updated
to `status: "published"` with the real filename, and `gen_library.py` /
`chrome.py` / `validate.js` re-run before the next release.
