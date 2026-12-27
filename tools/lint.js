#!/usr/bin/env node
// Usage: node tools/lint.js [paths...] [--loi]   (default: modules/ head/ global/; --loi: errors only)
// Exit 1 on errors. Warnings do not fail.
const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..');
const VN = /[ăâđêôơưáàảãạấầẩẫậắằẳẵặéèẻẽẹếềểễệíìỉĩịóòỏõọốồổỗộớờởỡợúùủũụứừửữựýỳỷỹỵ]/i;

function walk(p, out) {
  if (!fs.existsSync(p)) return out;
  const st = fs.statSync(p);
  if (st.isDirectory()) fs.readdirSync(p).forEach(f => walk(path.join(p, f), out));
  else if (/\.(html|js|css)$/.test(p)) out.push(p);
  return out;
}

function stripTags(s) {
  return s.replace(/<script[\s\S]*?<\/script>/gi, ' ')
    .replace(/<style[\s\S]*?<\/style>/gi, ' ')
    .replace(/<[^>]+>/g, ' ')
    .replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&')
    .replace(/\s+/g, ' ').trim().toLowerCase();
}

function attrs(tag) {
  const o = {};
  tag.replace(/([\w:-]+)\s*=\s*("([^"]*)"|'([^']*)')/g, (m, k, v, a, b) => { o[k.toLowerCase()] = a !== undefined ? a : b; });
  return o;
}

function comments(src) {
  const out = [];
  src.replace(/<!--([\s\S]*?)-->/g, (m, c) => out.push(c));
  src.replace(/<(script|style)\b[^>]*>([\s\S]*?)<\/\1>/gi, (m, t, body) => {
    body.replace(/\/\*([\s\S]*?)\*\//g, (x, c) => out.push(c));
    if (t.toLowerCase() === 'script') body.replace(/(^|[^:"'\\])\/\/([^\n]*)/g, (x, p, c) => out.push(c));
  });
  return out;
}

function ids(src) {
  const s = new Set();
  src.replace(/\sid\s*=\s*["']([^"']+)["']/g, (m, v) => s.add(v));
  return s;
}

function balance(src, tag) {
  const clean = src.replace(/<!--[\s\S]*?-->/g, '').replace(/<script[\s\S]*?<\/script>/gi, '');
  const o = (clean.match(new RegExp('<' + tag + '\\b', 'gi')) || []).length;
  const c = (clean.match(new RegExp('</' + tag + '>', 'gi')) || []).length;
  return o - c;
}

function lintModule(file, src, folderIds, E, W) {
  const rel = path.relative(ROOT, file);
  const manh = /_cop\d+\.html$/.test(rel);  // fragment glued into one fixed module (__kmPut), not a whole module
  if (!manh && !/copN/.test(src)) E.push(rel + ': no copN (needed by __ghPut)');
  const hard = src.replace(/href="\/?#[^"]*"/g, '').match(/w1-freecustom-cop\d+/g);
  if (hard) E.push(rel + ': hardcoded ' + [...new Set(hard)].join(', ') + ' (use copN)');
  // Light joins every script into one line when it saves: a "//" comment kills all code after it
  for (const [, thuoc, ma] of src.matchAll(/<script\b([^>]*)>([\s\S]*?)<\/script>/gi)) {
    if (/json|\bsrc=/i.test(thuoc)) continue;
    if (/^\s*\/\//m.test(ma)) { E.push(rel + ': "//" comment in <script>, Light joins lines so the code after it is lost -> use /* */'); continue; }
    try { new Function(ma.replace(/\s+/g, ' ')); } catch (e) { E.push(rel + ': script does not run once its lines are joined (Light does that): ' + e.message); }
  }

  src.replace(/<img\b[^>]*>/gi, tag => {
    const a = attrs(tag);
    const s = a['data-src'] || a.src || '';
    if (a.alt === undefined || !a.alt.trim()) E.push(rel + ': img no alt: ' + (s.split('/').pop() || tag.slice(0, 60)));
    if (!s || /\/\/Files\/?$/.test(s) || /^\/?Files\/?$/.test(s)) E.push(rel + ': img empty src');
  });

  src.replace(/<a\b[^>]*>/gi, tag => {
    const a = attrs(tag);
    const h = a.href;
    if (h === undefined) return;
    if (h === '' || h === '#') W.push(rel + ': empty link href="' + h + '"');
    else if (h[0] === '#' && !/[=\/]/.test(h) && !folderIds.has(decodeURIComponent(h.slice(1)))) W.push(rel + ': anchor ' + h + ' not found in this page folder (ok only if another module/Light has it)');
    if (/^http:\/\//i.test(h)) W.push(rel + ': http link ' + h);
  });

  comments(src).forEach(c => { if (VN.test(c)) E.push(rel + ': Vietnamese comment: ' + c.trim().slice(0, 50)); });
  const nc = comments(src).length;
  if (nc > 5) W.push(rel + ': ' + nc + ' comments (keep minimal)');

  ['div', 'section', 'a', 'ul', 'table', 'span', 'button'].forEach(t => {
    const d = balance(src, t);
    if (d) E.push(rel + ': <' + t + '> unbalanced (' + (d > 0 ? '+' : '') + d + ')');
  });

  if (/data-name\s*=\s*["']img["']/.test(src) && !/background-size\s*:\s*(contain|cover)/.test(src))
    E.push(rel + ': ws1Img frame (data-name="img") without background-size:contain/cover');
  if (/<table\b/i.test(src) && /display\s*:\s*block/.test(src) && !/height\s*:\s*auto/.test(src))
    W.push(rel + ': table goes display:block on mobile but no height:auto on td/th');
}

function lintHead(file, src, E, W) {
  const rel = path.relative(ROOT, file);
  const slug = path.basename(file, '.html');
  if (!/<script|<meta|<link|<style/i.test(src)) E.push(rel + ': does not look like head code');
  const faq = [];
  const lj = [...src.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g)];
  lj.forEach((m, i) => {
    let j;
    try { j = JSON.parse(m[1]); } catch (e) { E.push(rel + ': ld+json #' + (i + 1) + ' invalid: ' + e.message); return; }
    [].concat(j).forEach(x => [].concat(x['@graph'] || x).forEach(y => {
      if (y['@type'] === 'FAQPage') (y.mainEntity || []).forEach(q => faq.push(q.name));
      if (y['@type'] === 'Product') {
        if (!y.image || (Array.isArray(y.image) && !y.image.length)) E.push(rel + ': Product without image');
        const off = [].concat(y.offers || []);
        off.forEach(o => { if (o.price === undefined || o.price === '') E.push(rel + ': Product offer without price'); });
      }
    }));
  });
  const og = (src.match(/property=["']og:image["'][^>]*content=["']([^"']*)["']/) || [])[1];
  if (og !== undefined && (!og || /\/\/Files\/?$|\.vn\/?$/.test(og))) E.push(rel + ': og:image bad: "' + og + '"');
  const dir = path.join(ROOT, 'modules', slug);
  if (faq.length && fs.existsSync(dir)) {
    const body = walk(dir, []).map(f => stripTags(fs.readFileSync(f, 'utf8'))).join(' ');
    const miss = faq.filter(q => !body.includes(stripTags(q)));
    if (miss.length) W.push(rel + ': FAQ schema not in modules/' + slug + ' (' + miss.length + '/' + faq.length + ', ok if FAQ module lives elsewhere): ' + miss.map(q => q.slice(0, 40)).join(' | '));
  }
}

const args = process.argv.slice(2).filter(a => !a.startsWith('--'));
const targets = (args.length ? args : ['modules', 'head', 'global']).map(a => path.resolve(ROOT, a));
const files = targets.reduce((acc, t) => walk(t, acc), []).filter(f => /\.html$/.test(f));
const E = [], W = [];
const folderIdCache = {};
files.forEach(f => {
  const src = fs.readFileSync(f, 'utf8');
  const rel = path.relative(ROOT, f);
  if (rel.startsWith('head' + path.sep)) return lintHead(f, src, E, W);
  if (rel.startsWith('modules' + path.sep)) {
    const dir = path.dirname(f);
    if (!folderIdCache[dir]) folderIdCache[dir] = walk(dir, []).reduce((s, x) => { ids(fs.readFileSync(x, 'utf8')).forEach(i => s.add(i)); return s; }, new Set());
    return lintModule(f, src, folderIdCache[dir], E, W);
  }
});
const gop = a => [...a.reduce((m, x) => m.set(x, (m.get(x) || 0) + 1), new Map())].map(([x, n]) => x + (n > 1 ? '  (x' + n + ')' : ''));
if (!process.argv.includes('--loi')) gop(W).forEach(w => console.log('WARN  ' + w));
gop(E).forEach(e => console.log('ERROR ' + e));
console.log(files.length + ' files, ' + E.length + ' errors, ' + W.length + ' warnings');
process.exit(E.length ? 1 : 0);
