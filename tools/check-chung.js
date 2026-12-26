#!/usr/bin/env node
// Usage: node tools/check-chung.js <file|dir> [...]  — flags wording that contradicts data/chung.json
const fs = require('fs');
const path = require('path');

const CHUNG = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'data/chung.json'), 'utf8'));
const so = s => /[kK]$/.test(s.trim()) ? parseInt(s) * 1000 : parseInt(s.replace(/[.,]/g, ''));
const plain = h => h.replace(/<!--[\s\S]*?-->/g, ' ').replace(/<[^>]+>/g, ' ').replace(/&nbsp;/g, ' ').replace(/\s+/g, ' ');

function lech(html) {
  const t = plain(html), out = [];
  for (const r of CHUNG.sai) {
    for (const m of t.matchAll(new RegExp(r.mau, 'giu'))) {
      if (r.dung_so && m[1] && r.dung_so.includes(so(m[1]))) continue;
      out.push(`${r.ten}: "${m[0].trim()}" → đúng: ${r.dung}`);
    }
  }
  const homNay = new Date().toISOString().slice(0, 10);
  for (const k of CHUNG.dot_khuyen_mai || []) {
    if (k.den >= homNay) continue;
    const m = t.match(new RegExp(k.dau_hieu, 'iu'));
    if (m) out.push(`Khuyến mãi ${k.ma} đã hết hạn ${k.den}: "${m[0]}" → ${k.het_han_lam}`);
  }
  for (const g of CHUNG.giai_fpt_play || []) {
    if (g.den >= homNay) continue;
    const m = t.match(new RegExp(g.dau_hieu, 'iu'));
    if (m) out.push(`Giải ${g.ten} mùa ${g.mua} đã hết (${g.den}): "${m[0].trim()}" → cập nhật mùa mới trong data/chung.json giai_fpt_play rồi sửa bài`);
  }
  if (/\bC1\b|Champions League/i.test(t) && !/(\bC1\b|Champions League)[^.]{0,40}không|không[^.]{0,40}(\bC1\b|Champions League)/i.test(t))
    out.push('Nhắc Cúp C1: mùa 2026/27 không chiếu trên FPT Play (data/chung.json giai_khong_tren_fpt_play)');
  return [...new Set(out)];
}

module.exports = { CHUNG, lech };

if (require.main === module) {
  const files = process.argv.slice(2).flatMap(p => fs.statSync(p).isDirectory()
    ? fs.readdirSync(p).filter(f => /\.(html|json)$/.test(f)).map(f => path.join(p, f)) : [p]);
  let n = 0;
  for (const f of files) for (const w of lech(fs.readFileSync(f, 'utf8'))) { console.log(`CANH BAO ${f}: ${w}`); n++; }
  if (!n) console.log('Chu khop data/chung.json.');
}
