#!/usr/bin/env node
// Usage: node tools/check-bai.js tin-tuc/bai/<file>.html   (no arg: all files in danh-sach.json)
const fs = require('fs');
const path = require('path');
const { CHUNG, lech } = require('./check-chung');

const ROOT = path.resolve(__dirname, '..');
const LIST = JSON.parse(fs.readFileSync(path.join(ROOT, 'tin-tuc/danh-sach.json'), 'utf8'));
const { tu: TU, chung: PHO_THONG } = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/tu-da-chot.json'), 'utf8'));
const CHUNG_RE = new RegExp('^(' + PHO_THONG.join('|') + ')$');
const { execFileSync } = require('child_process');
const KNOWN = ['data/chung.json', 'templates/tinh/cards.json', 'templates/tinh/wifi7.json', 'templates/tinh/antam.json', 'data/modem-fpt-ax3000cv2.json', 'data/modem-fpt-ax3000hv2.json']
  .map(f => fs.readFileSync(path.join(ROOT, f), 'utf8')).join('\n') + '\n' + TU.join('\n');
const TOK = t => t.match(/[A-Za-z0-9][A-Za-z0-9.+-]*[A-Za-z0-9]/g) || [];
let DANG = null; // names already used in published articles were checked when those went live
function daDang(file) {
  if (!DANG) DANG = LIST.filter(x => /^Đã đăng/.test(x.status || '')).map(x => {
    let h = '';
    try { h = execFileSync('git', ['show', 'HEAD:tin-tuc/bai/' + x.file], { cwd: ROOT, encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'], maxBuffer: 1e8 }); } catch (e) {}
    return new Set(TOK(text(h)));
  });
  return w => DANG.some(s => s.has(w));
}
function tenLa(t) {
  const tok = TOK(t);
  let odd = tok.filter(w => (/[A-Z].*[A-Z]/.test(w) || /[A-Za-z]\d|\d[A-Za-z]/.test(w)) && !/^\d+([.,]\d+)?(Gbps|Mbps|GHz|GB|MB|Mb|k|K|h|H)$/.test(w) && !CHUNG_RE.test(w) && !KNOWN.includes(w));
  if (odd.length) { const co = daDang(); odd = odd.filter(w => !co(w)); }
  const combo = (t.match(/(?<!Combo )\b(SpeedX\d+|Sky|Meta|Giga)( F\d)? V\.VIP/g) || []);
  return { odd: [...new Set(odd)], combo: [...new Set(combo)] };
}
function trungChuDe(meta) {
  if (!meta.keyword) return [];
  const r = require('child_process').spawnSync('python3', [path.join(ROOT, 'tools/trang.py'), 'kiem', meta.keyword], { encoding: 'utf8' });
  return (r.stdout || '').split('\n').map(l => l.match(/^\s*(\d+)%\s+\S+\s+(\S+)/)).filter(m => m && +m[1] >= 75 && m[2] !== meta.url).map(m => m[2]);
}
const TRANG = new Map(JSON.parse(fs.readFileSync(path.join(ROOT, 'data/trang.json'), 'utf8')).map(e => [e.url, e]));
const BANNED = ['trong bài viết này', 'bài viết sẽ hướng dẫn', 'hãy cùng tìm hiểu', 'một cách nhanh chóng',
  'một cách hiệu quả', 'đóng vai trò quan trọng', 'chính xác hơn', 'như đã nói ở trên', 'nhìn chung', 'tóm lại'];

const text = h => h.replace(/<!--[\s\S]*?-->/g, ' ').replace(/<[^>]+>/g, ' ').replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();
const words = s => (s.match(/\S+/g) || []).length;
const sentences = s => s.split(/(?<=[.!?])\s+(?=[A-ZÀ-Ỹ0-9"“(])/u).filter(x => words(x) > 0);
const short = s => s.length > 70 ? s.slice(0, 70) + '…' : s;

function check(file) {
  const meta = LIST.find(x => x.file === path.basename(file)) || {};
  const src = fs.readFileSync(file, 'utf8');
  const html = src.replace(/<!--wf7-->[\s\S]*?<!--\/wf7-->/g, '').replace(/<!--[\s\S]*?-->/g, '').replace(/<script[\s\S]*?<\/script>/g, '').replace(/<style[\s\S]*?<\/style>/g, '');
  const body = text(html);
  const err = [], warn = [];
  const kw = (meta.keyword || '').toLowerCase();

  if (meta.title !== undefined) {
    const n = [...meta.title].length;
    if ((n < 50 || n > 60) && !meta.giu_tieu_de) err.push(`Tiêu đề ${n} ký tự (cần 50–60)`);
    if (kw && !meta.title.toLowerCase().startsWith(kw)) warn.push('Tiêu đề không mở đầu bằng từ khoá');
    if (/[぀-ヿ一-鿿가-힯]/.test(meta.title)) err.push('Tiêu đề có chữ Trung/Nhật/Hàn');
  } else warn.push('Chưa có trong danh-sach.json');
  if (meta.desc !== undefined) {
    const n = [...meta.desc].length;
    if (!n) warn.push('Chưa có mô tả trong danh-sach.json');
    else if (n < 140 || n > 160) err.push(`Mô tả ${n} ký tự (cần 140–160)`);
    else if (kw && !meta.desc.toLowerCase().includes(kw)) warn.push('Mô tả thiếu từ khoá');
  }

  const total = words(body);

  const paras = [...html.matchAll(/<p(\s[^>]*)?>([\s\S]*?)<\/p>/g)];
  const plain = paras.filter(m => !/style=/.test(m[1] || ''));
  if (plain[0]) { const n = words(text(plain[0][2])); if (n > 50) err.push(`Mở bài ${n} chữ (tối đa 50)`); }
  if (kw && plain[0] && !text(plain[0][2]).toLowerCase().includes(kw)) warn.push('Câu mở bài thiếu từ khoá');

  const longS = [], longP = [], bold = [];
  const faqAt = html.search(/<h2[^>]*>\s*Câu hỏi thường gặp/);
  for (const m of plain) {
    const t = text(m[2]); const ss = sentences(t);
    const inFaq = faqAt >= 0 && m.index > faqAt;
    if (inFaq ? (ss.length > 3 || words(t) > 50) : (ss.length > 2 || words(t) > 40)) longP.push(short(t));
    if ((m[2].match(/<strong>/g) || []).length > 1) bold.push(short(t));
  }
  for (const m of html.matchAll(/<(p|li|td)(\s[^>]*)?>([\s\S]*?)<\/\1>/g))
    for (const s of sentences(text(m[3]))) if (words(s) > 20) longS.push(`${words(s)} chữ: ${short(s)}`);
  if (longS.length) warn.push(`${longS.length} câu quá 20 chữ:\n      ` + longS.slice(0, 5).join('\n      '));
  if (longP.length) warn.push(`${longP.length} đoạn quá 2 câu/40 chữ:\n      ` + longP.slice(0, 5).join('\n      '));
  if (bold.length) warn.push(`${bold.length} đoạn in đậm quá 1 chỗ`);

  const h2 = [...html.matchAll(/<h2[^>]*>([\s\S]*?)<\/h2>/g)].map(m => text(m[1]));
  const h3 = [...html.matchAll(/<h3[^>]*>([\s\S]*?)<\/h3>/g)].map(m => text(m[1]));
  if (h2.length < 5 || h2.length > 8) warn.push(`${h2.length} thẻ H2 (cần 5–8)`);
  if (kw) {
    const a = h2.filter(x => x.toLowerCase().includes(kw)).length, b = h3.filter(x => x.toLowerCase().includes(kw)).length;
    if (a < 2) warn.push(`Từ khoá có trong ${a} H2 (cần ≥2)`);
    if (b < 1) warn.push('Từ khoá chưa có trong H3 nào');
  }
  const faq = html.match(/<h2[^>]*>\s*Câu hỏi thường gặp\s*<\/h2>\s*<(\w+)/);
  if (!faq) warn.push('Thiếu H2 "Câu hỏi thường gặp"');
  else if (faq[1] !== 'h3') err.push('Dưới H2 FAQ không vào thẳng H3');
  const faqQ = faq ? (html.split(/<h2[^>]*>\s*Câu hỏi thường gặp\s*<\/h2>/)[1].split(/<h2/)[0].match(/<h3/g) || []).length : 0;
  if (faq && (faqQ < 4 || faqQ > 5)) warn.push(`FAQ có ${faqQ} câu (cần 4–5)`);

  const hrefs = [...html.matchAll(/href="([^"]+)"/g)].map(m => m[1]);
  const internal = hrefs.filter(h => h.startsWith('/'));
  if (internal.length < 3 || internal.length > 9) warn.push(`${internal.length} link nội bộ (cần 3–9)`);
  if (!internal.includes('/lap-mang-fpt')) err.push('Thiếu link /lap-mang-fpt');
  const path0 = h => h.split(/[?#]/)[0];
  const off = internal.filter(h => !TRANG.has(path0(h)) && !LIST.some(x => x.url === path0(h)));
  if (off.length) warn.push('Link không có trong data/trang.json (trang có thật thì: python3 tools/trang.py them <url> <loai> "<tiêu đề>"): ' + off.join(', '));
  const noidx = internal.filter(h => /noindex/.test((TRANG.get(path0(h)) || {}).robots || '') || (TRANG.get(path0(h)) || {}).loai === 'khac');
  if (noidx.length) warn.push('Link tới trang noindex/rác: ' + noidx.join(', '));
  if (meta.keyword && internal.length < 3) warn.push(`Gợi ý link: python3 tools/trang.py lien-ket "${meta.keyword}" ${meta.url || ''}`);
  const tel = hrefs.filter(h => h === 'tel:0933000870').length;
  if (tel !== 2) warn.push(`Link 0933 000 870 xuất hiện ${tel} lần (cần 2)`);
  const ext = hrefs.filter(h => /^https?:/.test(h) && !h.includes('fptwifishop.vn') && !/^https:\/\/(fptplay\.vn|fast\.com|apps\.apple\.com|play\.google\.com|apps\.microsoft\.com)(\/|$)/.test(h) && h !== 'https://fpt.vn/tin-tuc/fpt-telecom-dan-dau-internet-co-dinh-tai-viet-nam-theo-nperf-2026-16280.html'); // fptplay.vn: Thao duyet 21/12; fast.com (nguon do): 22/12; kho ung dung chinh thuc: 22/12; fpt.vn nPerf 2026 (dung 1 link nay): 26/12
  if (ext.length) err.push('Link website khác: ' + ext.join(', '));

  // markup or boxes that readers would see broken
  const chu = [...html.matchAll(/>([^<>]+)</g)].map(m => m[1].trim()).filter(Boolean);
  const sot = chu.filter(t => /\*\*|\]\(|!\[|\s::\s|^(#{1,6}|[*•])\s|^\||`/.test(t) || /\{\s*[A-Z][A-Z_]+\s*[:}]/.test(t));
  if (sot.length) err.push('Ký hiệu chữ gọn còn sót trên trang: ' + [...new Set(sot)].slice(0, 5).map(short).join(' | '));
  const matXuong = [...html.matchAll(/<\/strong>\s\/\s[^<]{0,50}/g)].map(m => m[0].replace(/^<\/strong>/, '').trim());
  if (matXuong.length) err.push('" / " thay chỗ xuống dòng (viết <br>, hoặc "1. Việc :: mô tả"): ' + matXuong.join(' | '));
  const rong = [...src.replace(/<!--wf7-->[\s\S]*?<!--\/wf7-->/g, 'x').replace(/<!--[\s\S]*?-->/g, 'x').matchAll(/<(p|li|h2|h3|ul|ol)(?:\s[^>]*)?>\s*(?:<br\s*\/?>|&nbsp;)?\s*<\/\1>|<div class="step-(?:box|num)"[^>]*>\s*<\/div>/g)];
  if (rong.length) err.push(`${rong.length} ô/đoạn trống: ` + [...new Set(rong.map(m => m[1] || 'ô bước'))].join(', '));
  if (/<a\b[^>]*>(?:(?!<\/a>)[\s\S])*?<a\b/.test(html)) err.push('Link lồng trong link');
  for (const p of html.split(/(?=<h[23]\b)/)) {
    const so = [...p.matchAll(/class="step-num"[^>]*>\s*(\d+)/g)].map(m => +m[1]);
    if (so.some((x, i) => x !== 1 && x !== (so[i - 1] || 0) + 1)) err.push('Số bước không liền nhau: ' + so.join(', ') + ' — ' + short(text(p)));
  }
  const choAnh = (src.match(/<!--\s*ẢNH \d+\s*-->/g) || []).length;
  if (choAnh) warn.push(`${choAnh} chỗ [ẢNH n] chưa thay bằng ảnh thật`);

  const notes = (html.match(/#FFF4E5/g) || []).length;
  if (notes < 1 || notes > 2) warn.push(`${notes} hộp Lưu ý (cần 1–2)`);

  const low = body.toLowerCase();
  const bad = BANNED.filter(b => low.includes(b));
  if (/(^|[.!?:]\s)trước khi/i.test(body)) bad.push('Trước khi… (đầu câu)');
  const hua = body.match(/[^.!?]{0,40}((liên hệ|gọi lại|phản hồi|xử lý|hỗ trợ)[^.!?]{0,25}(trong|sau)( vòng)? (\d+\s*[–-]\s*)?\d+ phút|cài (đặt )?giúp miễn phí|nhanh hơn (gọi )?tổng đài)/gi);
  if (hua) warn.push('Lời hứa nên bỏ (Thao 16/12): ' + hua.map(x => x.trim()).join(' | '));
  if (bad.length) err.push('Cụm bị cấm: ' + bad.join('; '));
  const nguon = path.join(ROOT, 'tin-tuc/nguon', path.basename(file));
  const hasNguon = fs.existsSync(nguon);
  if (/\{(GIA|GIASO|BANG_GIA|THE_\w+|PHONG_GIAO_DICH):/.test(src)) err.push('Còn thẻ {GIA:}/{THE_…:} chưa thay: chạy python3 tools/build-bai.py ' + path.basename(file, '.html'));
  const pt = (hasNguon ? text(fs.readFileSync(nguon, 'utf8').replace(/<script[\s\S]*?<\/script>/g, '').replace(/\{(GIA|GIASO|BANG_GIA):[^}]+\}/g, ' ')) : body).split(CHUNG.khuyen_mai.tra_sau.replace(/^Hoặc g/, 'g')).join(' ');
  const fee = [CHUNG.phi_hoa_mang, CHUNG.phi_hoa_mang_wifi7];
  const typed = (pt.match(/\d{1,3}(?:\.\d{3})+\s?(?:đ|đồng|vnđ)(?!\p{L})/giu) || []).filter(x => !fee.includes(parseInt(x.replace(/\D/g, ''))));
  const ptK = pt.replace(new RegExp('(ho(?:à|a) mạng|hòa mạng) (?:' + fee.map(x => x / 1000).join('|') + ')k(?!\\p{L})', 'giu'), '$1');
  const price = (ptK.match(/chỉ còn|\d{2,3}\s?[kK](?!\p{L})|giảm còn/gu) || []).concat(typed);
  if (price.length) err.push('Giá gõ tay/giá sau giảm: ' + [...new Set(price)].join(', ') + ' — giá gói viết {GIA:MÃ@tinh[/phuong]} hoặc {BANG_GIA:tinh:nhom} trong tin-tuc/nguon/');
  const coc = [...body.matchAll(/((?:\S+\s+){0,2})đặt cọc/gi)].filter(m => !/không/i.test(m[1] || '') && !/không\s*\?/.test(body.slice(m.index, m.index + m[0].length + 8)));
  if (coc.length) warn.push(`Chữ "đặt cọc" không đi sau "không": ${coc.length} chỗ`);
  const nodau = body.match(/\b(lap mang|dang ky|mang fpt|wifi fpt|lắp mạng fpt|wifi)\b/g);
  if (nodau) warn.push('Viết sai/không dấu: ' + [...new Set(nodau)].join(', ') + ' (đúng: lắp mạng FPT, WiFi)');
  if (/\bfpt\b/.test(body.replace(/https?:\S+/g, ''))) warn.push('Có chữ "fpt" viết thường');
  lech(html).forEach(x => warn.push('Lệch data/chung.json — ' + x));
  const la = tenLa(body);
  if (la.odd.length) warn.push('Tên lạ chưa có trong dữ liệu đã chốt (hỏi Thao, đúng thì thêm data/tu-da-chot.json): ' + la.odd.join(', '));
  if (la.combo.length) warn.push('Tên gói combo thiếu chữ "Combo": ' + la.combo.join(', '));
  const tr = trungChuDe(meta);
  if (tr.length) warn.push('Trang cùng chủ đề "' + meta.keyword + '" (đặt link qua lại / tránh viết trùng): ' + tr.slice(0, 6).join(', '));
  for (const m of html.matchAll(/<img[^>]*>/g)) {
    const alt = (m[0].match(/alt="([^"]*)"/) || [])[1];
    if (!alt) err.push('Ảnh thiếu alt'); else if ([...alt].length > 125) warn.push('Alt quá 125 ký tự');
    if (!/\swidth="\d+"/.test(m[0]) || !/\sheight="\d+"/.test(m[0])) warn.push('Ảnh thiếu width/height (Lighthouse trừ điểm): ' + ((m[0].match(/src="([^"]*)"/) || [])[1] || ''));
  }

  console.log(`\n${path.basename(file)} — ${total} chữ, ${h2.length} H2, ${internal.length} link nội bộ`);
  err.forEach(e => console.log('  LỖI  ' + e));
  warn.forEach(w => console.log('  NHẮC ' + w));
  if (!err.length && !warn.length) console.log('  Đạt hết.');
  return err.length;
}

const files = process.argv.slice(2);
const list = files.length ? files : LIST.map(x => path.join(ROOT, 'tin-tuc/bai', x.file));
const errors = list.reduce((n, f) => n + check(f), 0);
process.exit(errors ? 1 : 0);
