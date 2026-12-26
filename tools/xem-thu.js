// runs inside the preview page (tools/xem-thu.py): what a visitor would see broken at this width
(goc) => {
  const W = document.documentElement.clientWidth, main = document.querySelector('.light-main'), R = {};
  const ten = e => { const c = (e.getAttribute('class') || '').split(/\s+/).find(x => x && !/^(ws1|allowedit|w1-|display-none)/.test(x)); return e.tagName.toLowerCase() + (c ? '.' + c : ''); };
  const thay = e => { const s = getComputedStyle(e), r = e.getBoundingClientRect(); return s.visibility !== 'hidden' && s.display !== 'none' && +s.opacity > .05 && r.width > 1 && r.height > 1; };
  const rieng = e => !e.closest('section.xt-chung');
  const them = (k, x) => { (R[k] = R[k] || []); if (R[k].length < 12 && !R[k].includes(x)) R[k].push(x); };
  const E = [...main.querySelectorAll('*')].filter(e => !/^(SCRIPT|STYLE|BR|OPTION|PATH|SVG)$/i.test(e.tagName) && rieng(e));
  const V = E.filter(thay);
  if (document.documentElement.scrollWidth > W + 1) {
    V.filter(e => e.getBoundingClientRect().right > W + 1 && !(() => { for (let p = e.parentElement; p && p !== main; p = p.parentElement) if (/(auto|scroll|hidden|clip)/.test(getComputedStyle(p).overflowX)) return true; return false; })())
      .slice(0, 6).forEach(e => them('tran ngang', ten(e) + ' toi ' + Math.round(e.getBoundingClientRect().right) + 'px'));
    if (!R['tran ngang']) them('tran ngang', 'trang rong ' + document.documentElement.scrollWidth + 'px');
  }
  const chu = e => [...e.childNodes].filter(n => n.nodeType === 3).map(n => n.data.trim()).join(' ').trim();
  for (const e of V) {
    const s = getComputedStyle(e), t = chu(e);
    if (t && /hidden|clip/.test(s.overflowX) && e.scrollWidth > e.clientWidth + 1 && e.clientWidth > 4) them('chu bi cat', ten(e) + ': ' + t.slice(0, 40));
    if (/^(A|BUTTON|SUMMARY)$/.test(e.tagName) || e.getAttribute('role') === 'button') {
      const r = e.getBoundingClientRect(), nut = s.display !== 'inline';
      if (nut && (r.height < 32 || r.width < 32) && W < 800) them('nut nho kho bam', ten(e) + ' ' + Math.round(r.width) + 'x' + Math.round(r.height) + ': ' + (e.innerText || e.getAttribute('aria-label') || '').trim().slice(0, 30));
      if (!(e.innerText || '').trim() && !e.getAttribute('aria-label') && !e.querySelector('img[alt]:not([alt=""])')) them('nut khong ten', ten(e));
    }
    if (t && parseFloat(s.fontSize) < 12) them('chu nho hon 12px', ten(e) + ' ' + s.fontSize + ': ' + t.slice(0, 30));
    if (t) {
      let bg = null, anh = false;
      for (let p = e; p; p = p.parentElement) { const q = getComputedStyle(p); if (q.backgroundImage !== 'none') { anh = true; break; } const m = q.backgroundColor.match(/[\d.]+/g).map(Number); if (m.length < 4 || m[3] > .95) { bg = m; break; } if (m[3] > 0) { anh = true; break; } }
      if (!anh) {
        const L = c => { const f = c.slice(0, 3).map(v => { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }); return .2126 * f[0] + .7152 * f[1] + .0722 * f[2]; };
        const a = L(s.color.match(/[\d.]+/g).map(Number)), b = L(bg || [255, 255, 255]), k = (Math.max(a, b) + .05) / (Math.min(a, b) + .05);
        const to = parseFloat(s.fontSize) >= 24 || parseFloat(s.fontSize) >= 18.6 && +s.fontWeight >= 700;
        if (k < (to ? 3 : 4.5)) them('chu nhat, kho doc', ten(e) + ' ' + k.toFixed(1) + ':1 "' + t.slice(0, 25) + '"');
      }
    }
  }
  if (!goc) return R;
  const h1 = V.filter(e => e.tagName === 'H1');
  if (h1.length !== 1) them('H1', h1.length + ' the H1');
  let cap = 1;
  E.filter(e => /^H[1-6]$/.test(e.tagName)).forEach(e => { const n = +e.tagName[1]; if (n > cap + 1) them('nhay cap tieu de', e.tagName + ' "' + e.textContent.trim().slice(0, 40) + '" sau H' + cap); cap = n; if (!e.textContent.trim() && !e.querySelector('img') && thay(e)) them('tieu de rong', ten(e)); });
  E.filter(e => e.tagName === 'IMG').forEach(e => { const f = (e.getAttribute('src') || '').split('/').pop().slice(0, 40); if (!e.getAttribute('src')) return; if (!(e.getAttribute('alt') || '').trim()) them('anh thieu alt', f); if (!e.getAttribute('width') || !e.getAttribute('height')) them('anh thieu width/height', f); });
  const id = {};
  main.querySelectorAll('[id]').forEach(e => { id[e.id] = (id[e.id] || 0) + 1; });
  Object.keys(id).filter(k => id[k] > 1).forEach(k => them('id trung', k));
  E.filter(e => e.tagName === 'A').forEach(e => { const h = e.getAttribute('href') || ''; if (h.length > 1 && h[0] === '#' && !document.getElementById(h.slice(1))) them('neo khong co dich', h); if (!h) them('link rong', ten(e) + ': ' + e.textContent.trim().slice(0, 30)); if (/^tel:/.test(h) && !/^tel:(0933000870|19006600)$/.test(h)) them('so dien thoai la', h); });
  if (innerWidth < 500) {
    const man = V.filter(e => e.getBoundingClientRect().top < innerHeight - 40 && e.getBoundingClientRect().bottom > 0);
    if (!man.some(e => e.tagName === 'H1')) them('man hinh dau (dien thoai)', 'khong thay H1');
    if (!man.some(e => e.tagName === 'A' && (/^tel:/.test(e.getAttribute('href') || '') || /^#./.test(e.getAttribute('href') || '')) && e.getBoundingClientRect().bottom <= innerHeight)) them('man hinh dau (dien thoai)', 'khong co nut goi / dang ky');
  }
  return R;
}
