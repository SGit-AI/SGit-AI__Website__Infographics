#!/usr/bin/env node
// infographics.sgit.ai pre-release gate. Run from anywhere: node admin/build/validate.js
// Checks, in order:
//   1. version agreement — admin/build/version.txt vs every page's version badge,
//      the versions table, llms.txt and index.md
//   2. internal links — every relative href/src in every .html file resolves to a
//      file in the tree (fragments stripped; external and mailto links skipped)
//   3. canonical host — every <link rel="canonical"> and og:url points at the host
//      in CNAME, and every page declares one
//   4. the agent surface — every section hub is named in llms.txt, and the sitemap
//      and the tree agree in both directions
//   5. key-leak tripwire — nothing in the tree may look like an sgit vault key
//   6. div balance — every page opens and closes the same number of <div>s
//   7. every page ends with an agent block — the house rule inherited from every
//      sibling *.sgit.ai site — except admin/ pages and about/participant.html
//   8. the catalogue contract — every library/*/metadata.json carries the required
//      fields, and a "published" entry's image file actually exists in its folder.
//      This site's whole reason to exist is that an infographic stays traceable to
//      its source brief; an entry that fails this check has broken that promise.
// Any failure exits 1: no tag, no publish.
'use strict';
const fs   = require('fs');
const path = require('path');

const ROOT   = path.resolve(__dirname, '..', '..');
const errors = [];

function walk(dir, out = []) {
  for (const name of fs.readdirSync(dir)) {
    if (name === '.git' || name === '.github' || name === 'node_modules' || name === '.sg_vault') continue;
    const p  = path.join(dir, name);
    const st = fs.statSync(p);
    if (st.isDirectory()) walk(p, out);
    else out.push(p);
  }
  return out;
}

const files     = walk(ROOT);
const htmlFiles = files.filter(f => f.endsWith('.html'));
const rel       = f => path.relative(ROOT, f).split(path.sep).join('/');

// --- 1. version agreement -------------------------------------------------
const VERSION = fs.readFileSync(path.join(ROOT, 'admin/build/version.txt'), 'utf8').trim();
if (!/^v\d+\.\d+\.\d+$/.test(VERSION)) {
  errors.push(`version.txt does not carry a vX.Y.Z version: "${VERSION}"`);
}
for (const f of htmlFiles) {
  const t = fs.readFileSync(f, 'utf8');
  const badges = [...t.matchAll(/class="ver"[^>]*>(v\d+\.\d+\.\d+)</g)].map(m => m[1]);
  for (const b of badges) if (b !== VERSION) {
    errors.push(`${rel(f)}: version badge ${b} != ${VERSION}`);
  }
}
for (const extra of ['llms.txt', 'index.md']) {
  const t = fs.readFileSync(path.join(ROOT, extra), 'utf8');
  if (!t.includes(VERSION)) errors.push(`${extra} does not mention ${VERSION}`);
}
const versTable = fs.readFileSync(path.join(ROOT, 'admin/versions.html'), 'utf8');
if (!versTable.includes(`class="vnum">${VERSION}<`)) {
  errors.push(`admin/versions.html has no row for ${VERSION}`);
}
const rows = [...versTable.matchAll(/class="vnum">(v\d+\.\d+\.\d+)</g)].map(m => m[1]);
for (const v of rows) if (rows.filter(x => x === v).length > 1) {
  errors.push(`admin/versions.html lists ${v} more than once`);
  break;
}

// --- 2. internal links ----------------------------------------------------
for (const f of htmlFiles) {
  const t   = fs.readFileSync(f, 'utf8');
  const dir = path.dirname(f);
  for (const m of t.matchAll(/(?:href|src|data-src)="([^"#]+)(?:#[^"]*)?"/g)) {
    const target = m[1];
    if (/^(https?:|mailto:|data:|\/\/)/.test(target) || target === '') continue;
    if (!fs.existsSync(path.resolve(dir, target))) {
      errors.push(`${rel(f)}: broken link -> ${target}`);
    }
  }
}

// --- 3. canonical host ----------------------------------------------------
const HOST = fs.readFileSync(path.join(ROOT, 'CNAME'), 'utf8').trim();
if (!/^[a-z0-9.-]+$/.test(HOST)) errors.push(`CNAME does not carry a hostname: "${HOST}"`);
for (const f of htmlFiles) {
  const t = fs.readFileSync(f, 'utf8');
  const claimed = [
    ...[...t.matchAll(/<link[^>]+rel="canonical"[^>]+href="([^"]+)"/g)].map(m => m[1]),
    ...[...t.matchAll(/<meta[^>]+property="og:url"[^>]+content="([^"]+)"/g)].map(m => m[1]),
  ];
  for (const url of claimed) if (!url.startsWith(`https://${HOST}/`)) {
    errors.push(`${rel(f)}: canonical/og:url is not on ${HOST} -> ${url}`);
  }
  if (!/rel="canonical"/.test(t)) errors.push(`${rel(f)}: no canonical link`);
}

// --- 4. the agent surface -------------------------------------------------
const llms = fs.readFileSync(path.join(ROOT, 'llms.txt'), 'utf8');
const hubs = htmlFiles.map(rel).filter(p => p.endsWith('/index.html') && p.split('/').length === 2);
for (const h of hubs) if (!llms.includes(h)) {
  errors.push(`llms.txt does not name the section hub /${h} — for an agent that page does not exist`);
}
const sitemap = fs.readFileSync(path.join(ROOT, 'sitemap.xml'), 'utf8');
const listed  = [...sitemap.matchAll(new RegExp(`<loc>https://${HOST}/([^<]+)</loc>`, 'g'))].map(m => m[1]);
for (const p of listed) if (!fs.existsSync(path.join(ROOT, p))) {
  errors.push(`sitemap.xml lists a page that does not exist: /${p}`);
}
for (const f of htmlFiles) if (!listed.includes(rel(f))) {
  errors.push(`sitemap.xml is missing ${rel(f)}`);
}

// --- 5. key-leak tripwire --------------------------------------------------
const KEY_SHAPE = /[A-Za-z0-9_-]{20,}:[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/;
for (const f of files) {
  if (/\.(png|jpg|jpeg|gif|webp|ico|woff2?|zip|svg|pdf)$/.test(f)) continue;
  const t = fs.readFileSync(f, 'utf8');
  if (KEY_SHAPE.test(t)) errors.push(`${rel(f)}: contains a vault-key-shaped string`);
}

// --- 6. div balance ----------------------------------------------------
for (const f of htmlFiles) {
  const t     = fs.readFileSync(f, 'utf8');
  const open  = (t.match(/<div\b/g)   || []).length;
  const close = (t.match(/<\/div>/g)  || []).length;
  if (open !== close) {
    errors.push(`${rel(f)}: ${open} <div> vs ${close} </div> — a block is not closed`);
  }
}

// --- 7. every page ends with an agent block --------------------------------
for (const f of htmlFiles) {
  const r = rel(f);
  if (r.startsWith('admin/') || r === 'about/participant.html') continue;
  const t = fs.readFileSync(f, 'utf8');
  if (!/class="agent"/.test(t)) {
    errors.push(`${r}: no "for an agent" block — every page on this site owes one`);
  }
}

// --- 8. the catalogue contract ----------------------------------------------
// briefs/01__catalogue-schema-and-storage.md is the load-bearing file this check
// enforces: a catalogued infographic that cannot be traced back to its source brief
// and document, or whose declared image does not exist, has failed the one job this
// site does.
const REQUIRED_FIELDS = [
  'slug', 'title', 'source_site', 'source_brief', 'generator',
  'date_created', 'date_catalogued', 'tags', 'licence', 'status',
];
const libraryDir = path.join(ROOT, 'library');
if (fs.existsSync(libraryDir)) {
  for (const name of fs.readdirSync(libraryDir)) {
    const entryDir = path.join(libraryDir, name);
    if (!fs.statSync(entryDir).isDirectory() || name === 'data') continue;
    const metaPath = path.join(entryDir, 'metadata.json');
    if (!fs.existsSync(metaPath)) {
      errors.push(`library/${name}/: no metadata.json — every catalogue entry needs one`);
      continue;
    }
    let meta;
    try {
      meta = JSON.parse(fs.readFileSync(metaPath, 'utf8'));
    } catch (e) {
      errors.push(`library/${name}/metadata.json: invalid JSON — ${e.message}`);
      continue;
    }
    for (const field of REQUIRED_FIELDS) {
      if (!(field in meta) || meta[field] === '' || meta[field] === null) {
        errors.push(`library/${name}/metadata.json: missing required field "${field}"`);
      }
    }
    if (meta.slug && meta.slug !== name) {
      errors.push(`library/${name}/metadata.json: slug "${meta.slug}" does not match its folder name`);
    }
    if (!['published', 'awaiting-asset'].includes(meta.status)) {
      errors.push(`library/${name}/metadata.json: status "${meta.status}" is not "published" or "awaiting-asset"`);
    }
    if (meta.status === 'published') {
      if (!meta.image) {
        errors.push(`library/${name}/metadata.json: status is "published" but no image field is set`);
      } else if (!fs.existsSync(path.join(entryDir, meta.image))) {
        errors.push(`library/${name}/metadata.json: declared image "${meta.image}" does not exist in the folder`);
      }
    }
    if (!fs.existsSync(path.join(entryDir, 'index.html'))) {
      errors.push(`library/${name}/: no index.html — every catalogue entry needs a detail page`);
    }
  }
}

// --- report ---------------------------------------------------------------
if (errors.length) {
  console.error(`validate: ${errors.length} error(s)`);
  for (const e of errors) console.error('  ✗ ' + e);
  process.exit(1);
}
console.log(`validate: OK — ${VERSION} on ${HOST}, ${htmlFiles.length} pages, ` +
            `${hubs.length} hubs in llms.txt, sitemap agrees, links resolve, blocks balanced, ` +
            `every page carries an agent block, every catalogue entry sourced, no key-shaped strings`);
