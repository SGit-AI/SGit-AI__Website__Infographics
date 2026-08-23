# infographics.sgit.ai — Brief Pack

**Pack version:** v1.0 · 23 August 2026
**Target site:** `infographics.sgit.ai` — a catalogue of rendered infographics
**Origin:** a live conversation between the site's owner (`athena@thecyberboardroom.com`)
and an agent session, not a pre-written founder brief. This pack documents the
decisions reached in that conversation, in the same form every sibling site's brief
pack takes, so the site can be built, extended and re-derived from it the same way.
**Siblings:** sgit.ai · graphs.sgit.ai · newsroom.sgit.ai (whose own `00__BRIEF.md` §5
already names a working title `/infographics/` for a site like this one) · pki.sgit.ai
· nhi.sgit.ai · sg-sentinel.sgit.ai

---

## 0. The problem this site solves

The owner creates infographics "all the time" from markdown briefs — a brief gets
written somewhere in the sgit.ai family, and at some point someone pastes it into an
image model (ChatGPT, or the documented `dev.tools.sgraph.ai/infographic-gen`
pipeline) and gets back one rendered picture. That picture then has nowhere durable
to live: a chat thread, a download folder, an attachment in a message. There was no
repository for it before this one — `README.md` in this repo said only "repo for
infographics.sgit.ai" and the tree was otherwise empty.

## 1. The three decisions this pack is built on

Made in conversation, each with a stated alternative that was rejected:

1. **Storage model: the image files live in this repository**, not just links to
   where they were made. Rejected alternative: a pure catalogue/index repo that only
   stores metadata and links out to images hosted on their origin sites. Chosen
   because "store, manage and catalogue" implies this repo is the canonical library,
   not a pointer table.
2. **Build rigor: the full house pipeline**, matching graphs.sgit.ai and
   newsroom.sgit.ai — a `briefs/` pack, `admin/build/chrome.py`, a `validate.js` gate,
   GitHub Actions auto-tag deploy from `dev`, `llms.txt`. Rejected alternative: a
   lighter static gallery without generator scripts or a CI gate. Chosen so this site
   is consistent with its family from the first release rather than retrofitted later.
3. **Seed content: one entry**, "What The Graphs Actually Found" (from
   graphs.sgit.ai's own retrospective brief), scaffolded now with the rest of the
   catalogue added over time. The site's owner did not have other infographics ready
   to catalogue in this session.

## 2. What this site is, in one paragraph

infographics.sgit.ai stores infographic images and the metadata that keeps each one
traceable to its source: which brief it was rendered from, which site that brief
lives on, what actually rendered it, and under what licence. It is a catalogue, not a
generator — see `03__house-style-and-generator-pipeline.md` for why that boundary is
stated explicitly rather than left implicit, and `network/index.html` for the sibling
sites whose ground this could otherwise duplicate.

## 3. What is in this pack

| File | Contents |
|---|---|
| `00__BRIEF.md` | This document |
| `01__catalogue-schema-and-storage.md` | The `metadata.json` schema every entry must carry, and why |
| `02__site-architecture.md` | Page-by-page IA |
| `03__house-style-and-generator-pipeline.md` | The chrome/validate/gen_library conventions, and this site's own scope boundary |
| `04__source-manifest.csv` | Every entry catalogued so far, machine-readable |
| `05__gaps-and-open-questions.md` | What is honestly missing, stated rather than hidden |

---

This document is released under the Creative Commons Attribution 4.0 International licence (CC BY 4.0).
