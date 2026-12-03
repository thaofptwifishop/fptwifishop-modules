#!/usr/bin/env node
// Usage: node tools/lighthouse.js <report1.html|json> [report2 ...]
// Prints scores, metrics, LCP element, failing audits (bài = inside article body, khung = Light template).
const fs = require('fs');
const path = require('path');

function load(f) {
  const s = fs.readFileSync(f, 'utf8');
  if (f.endsWith('.json')) return JSON.parse(s);
  const m = s.match(/window\.__LIGHTHOUSE_JSON__\s*=\s*(\{[\s\S]*?\});\s*<\/script>/);
  if (!m) throw new Error('Không thấy dữ liệu Lighthouse trong ' + f);
  return JSON.parse(m[1]);
}
function nodes(o, out = []) {
  if (Array.isArray(o)) o.forEach(v => nodes(v, out));
  else if (o && typeof o === 'object') { if (o.type === 'node') out.push(o); Object.values(o).forEach(v => nodes(v, out)); }
  return out;
}
const ART = /blogdetail__first__text|blogdetail__first__content/;
const METRICS = [['FCP', 'first-contentful-paint'], ['LCP', 'largest-contentful-paint'], ['TBT', 'total-blocking-time'],
  ['CLS', 'cumulative-layout-shift'], ['SI', 'speed-index']];
const CAT = { performance: 'Tốc độ', accessibility: 'Trợ năng', 'best-practices': 'Thực hành', seo: 'SEO' };

const reps = process.argv.slice(2).map(f => ({ f: path.basename(f), d: load(f) }));
if (!reps.length) { console.log('Usage: node tools/lighthouse.js <report.html> [...]'); process.exit(1); }

const rows = [['', ...reps.map((r, i) => `Lần ${i + 1}`)]];
rows.push(['URL', ...reps.map(r => (r.d.finalDisplayedUrl || r.d.finalUrl).replace(/^https?:\/\/[^/]+/, '').replace(/#.*$/, ''))]);
rows.push(['Thiết bị', ...reps.map(r => r.d.configSettings.formFactor)]);
for (const k of Object.keys(CAT)) rows.push([CAT[k], ...reps.map(r => r.d.categories[k] ? Math.round(r.d.categories[k].score * 100) : '-')]);
for (const [n, k] of METRICS) rows.push([n, ...reps.map(r => (r.d.audits[k].displayValue || '').replace(/ /g, ' '))]);
rows.push(['LCP là', ...reps.map(r => {
  const n = nodes(r.d.audits['lcp-breakdown-insight']?.details || r.d.audits['largest-contentful-paint-element']?.details)[0];
  return n ? `${ART.test(n.selector || '') ? '[bài] ' : '[khung] '}${(n.nodeLabel || n.snippet || '').slice(0, 35)}` : '-';
})]);
rows.forEach(r => console.log(r.map((c, i) => String(c).padEnd(i ? 22 : 10)).join('')));

const fails = r => {
  const out = {};
  for (const c of Object.values(r.d.categories)) for (const ref of c.auditRefs) {
    const a = r.d.audits[ref.id];
    if (a.score === null || a.score >= 0.9 || ['informative', 'notApplicable', 'manual'].includes(a.scoreDisplayMode)) continue;
    const ns = nodes(a.details);
    const where = ns.length ? (ns.some(n => ART.test(n.selector || '')) ? 'bài' : 'khung') : 'khung';
    out[ref.id] = `${where.padEnd(6)}${a.title}${a.displayValue ? ' (' + a.displayValue.replace(/ /g, ' ') + ')' : ''}${ns.length ? ` – ${ns.length} phần tử` : ''}`;
  }
  return out;
};
const last = fails(reps[reps.length - 1]);
console.log(`\nLỗi lần ${reps.length} (${Object.keys(last).length}):`);
Object.values(last).forEach(v => console.log('  ' + v));
if (reps.length > 1) {
  const prev = fails(reps[reps.length - 2]);
  const added = Object.keys(last).filter(k => !prev[k]), gone = Object.keys(prev).filter(k => !last[k]);
  console.log(added.length || gone.length
    ? `\nSo với lần trước: mới ${added.join(', ') || '-'}; hết ${gone.join(', ') || '-'}`
    : '\nSo với lần trước: danh sách lỗi giống hệt.');
}
