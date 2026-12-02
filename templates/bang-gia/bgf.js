(function () {
    /* bgf: price source page. Admin panel only in EditViewLight. */
    if (window.bgfPrice) { window.bgfPrice.init(); return; }

    var ROOT = '.bgf';
    var C = {
        sec: 'bgf__sec', list: 'bgf__list', card: 'bgf__card', visual: 'bgf__visual', figure: 'bgf__figure', img: 'bgf__img',
        badge: 'bgf__badge', name: 'bgf__name', tagline: 'bgf__tagline', amount: 'bgf__amount', unit: 'bgf__unit', where: 'bgf__where',
        down: 'bgf__speed-down', up: 'bgf__speed-up', num: 'bgf__speed-num', feats: 'bgf__features', feat: 'bgf__feature', featText: 'bgf__feature-text',
        prices: 'bgf__prices', price: 'bgf__price', picker: 'bgf__picker', cur: 'bgf__picker-cur', provs: 'bgf__provs', prov: 'bgf__prov',
        provName: 'bgf__prov-name', provNote: 'bgf__prov-note', groups: 'bgf__groups', group: 'bgf__group', secTitle: 'bgf__sec-title'
    };
    var S = {
        cardOff: 'bgf__card--js-off', secOff: 'bgf__sec--js-off', provOn: 'bgf__prov--js-on', badgeShow: 'bgf__badge--js-show',
        sel: 'bgf__card--js-selected', admin: 'bgf--js-admin', panel: 'bgf-admin', hide: 'bgf-admin__body--js-hide'
    };
    var NO_DEL = 'ws1NoDelete';
    var ALL = 'all';
    var NOTE_TODO = 'chưa duyệt';
    var EDIT_URL = /EditViewLight/i;
    var EDIT_FRAME = '.divWs1LightMainFrame';
    var EDIT_BTN = '.ws1EditViewSite';
    var store = new WeakMap();

    function one(el, cls) { return el ? el.querySelector('.' + cls) : null; }
    function all(el, cls) { return el ? Array.prototype.slice.call(el.querySelectorAll('.' + cls)) : []; }
    function kids(el, cls) {
        var out = [];
        if (!el) { return out; }
        for (var i = 0; i < el.children.length; i++) { if (el.children[i].classList.contains(cls)) { out.push(el.children[i]); } }
        return out;
    }
    function txt(el) { return el ? el.textContent.replace(/\s+/g, ' ').trim() : ''; }
    function setTxt(el, v) { if (el && el.textContent !== v) { el.textContent = v; } }
    function code(el) { return el ? (el.getAttribute('data-code') || '') : ''; }
    function digits(v) { var d = String(v || '').replace(/\D/g, ''); return d ? parseInt(d, 10) : 0; }
    function fmt(n) { return n ? String(n).replace(/\B(?=(\d{3})+(?!\d))/g, '.') + 'đ' : ''; }
    function normalize(list) { for (var i = 0; i < list.length; i++) { list[i].classList.toggle(NO_DEL, i === 0); } }
    function el(tag, cls, text) { var e = document.createElement(tag); if (cls) { e.className = cls; } if (text !== undefined) { e.textContent = text; } return e; }

    function cards(root) { return all(root, C.card); }
    function provs(root) { return kids(one(root, C.provs), C.prov); }
    function groups(root) { return kids(one(root, C.groups), C.group); }
    function groupLabel(root, g) {
        var list = groups(root);
        for (var i = 0; i < list.length; i++) { if (code(list[i]) === g) { return txt(list[i]); } }
        return g;
    }
    function priceItem(card, g) {
        var list = kids(one(card, C.prices), C.price);
        for (var i = 0; i < list.length; i++) { if (code(list[i]) === g) { return list[i]; } }
        return null;
    }
    function priceOf(card, g) {
        var p = priceItem(card, g);
        if (p && digits(txt(p))) { return { v: digits(txt(p)), all: false }; }
        p = priceItem(card, ALL);
        if (p && digits(txt(p))) { return { v: digits(txt(p)), all: true }; }
        return null;
    }
    function setPrice(card, g, value) {
        var box = one(card, C.prices);
        if (!box) { return; }
        var item = priceItem(card, g);
        var n = digits(value);
        if (!n) { if (item) { box.removeChild(item); } normalize(kids(box, C.price)); return; }
        if (!item) {
            item = el('li', C.price + ' ws1adsitem');
            item.setAttribute('data-code', g);
            box.appendChild(item);
        }
        setTxt(item, String(n));
        normalize(kids(box, C.price));
    }

    function startProv(root) {
        var list = provs(root);
        var m = /[?&]tinh=([a-z0-9-]+)/i.exec(location.search);
        if (m) { for (var i = 0; i < list.length; i++) { if (code(list[i]) === m[1].toLowerCase()) { return list[i]; } } }
        return list[0] || null;
    }

    function render(root, st) {
        var prov = st.prov;
        if (!prov || !root.contains(prov)) { prov = st.prov = startProv(root); }
        var g = prov ? (prov.getAttribute('data-value') || '') : '';
        var pname = prov ? txt(one(prov, C.provName)) : '';
        var list = provs(root);
        for (var i = 0; i < list.length; i++) { list[i].classList.toggle(S.provOn, list[i] === prov); }
        setTxt(one(root, C.cur), pname || 'Chọn tỉnh / thành');
        var cs = cards(root);
        for (var k = 0; k < cs.length; k++) {
            var p = priceOf(cs[k], g);
            cs[k].classList.toggle(S.cardOff, !p && !st.admin);
            setTxt(one(cs[k], C.amount), p ? fmt(p.v) : 'Chưa có giá');
            setTxt(one(cs[k], C.where), p ? (p.all ? 'Giá toàn quốc · đã gồm VAT' : 'Giá tại ' + pname + ' · đã gồm VAT') : 'Gói chưa có giá ở nhóm này');
            var b = one(cs[k], C.badge);
            if (b) { b.classList.toggle(S.badgeShow, txt(b) !== ''); }
            cs[k].classList.toggle(S.sel, !!(st.admin && cs[k] === st.card));
        }
        var secs = all(root, C.sec);
        for (var s = 0; s < secs.length; s++) {
            var vis = false, sc = all(secs[s], C.card);
            for (var j = 0; j < sc.length; j++) { if (!sc[j].classList.contains(S.cardOff)) { vis = true; } }
            secs[s].classList.toggle(S.secOff, !vis);
        }
    }

    function readCard(card) {
        var img = one(card, C.img);
        var feats = [];
        var fl = kids(one(card, C.feats), C.feat);
        for (var i = 0; i < fl.length; i++) { feats.push(txt(one(fl[i], C.featText))); }
        return {
            code: code(card), name: txt(one(card, C.name)), tagline: txt(one(card, C.tagline)), unit: txt(one(card, C.unit)),
            down: txt(one(one(card, C.down), C.num)), up: txt(one(one(card, C.up), C.num)), badge: txt(one(card, C.badge)),
            feats: feats.join('\n'), img: img ? (img.getAttribute('src') || '') : '', alt: img ? (img.getAttribute('alt') || '') : ''
        };
    }
    function setFeats(card, value) {
        var box = one(card, C.feats);
        var items = kids(box, C.feat);
        if (!items.length) { return; }
        var lines = String(value || '').split('\n').map(function (x) { return x.trim(); }).filter(function (x) { return x !== ''; });
        if (!lines.length) { lines = ['']; }
        for (var i = items.length - 1; i >= 1; i--) { box.removeChild(items[i]); }
        setTxt(one(items[0], C.featText), lines[0]);
        for (var j = 1; j < lines.length; j++) {
            var n = items[0].cloneNode(true);
            n.classList.remove(NO_DEL);
            setTxt(one(n, C.featText), lines[j]);
            box.appendChild(n);
        }
        normalize(kids(box, C.feat));
    }
    function setImage(card, url, alt) {
        var vis = one(card, C.visual);
        url = (url || '').trim();
        if (!url) { if (vis) { card.removeChild(vis); } return; }
        if (!vis) {
            vis = el('div', C.visual);
            var fig = el('figure', C.figure + ' ws1Img');
            fig.setAttribute('data-name', 'img');
            var im = el('img', C.img);
            im.setAttribute('loading', 'lazy');
            im.setAttribute('width', '528');
            im.setAttribute('height', '380');
            im.setAttribute('alt', txt(one(card, C.name)));
            fig.appendChild(im);
            vis.appendChild(fig);
            card.insertBefore(vis, card.firstChild);
        }
        var img = one(vis, C.img);
        if (img.getAttribute('src') !== url) {
            img.setAttribute('src', url);
            var safe = url;
            try { safe = encodeURI(decodeURI(url)); } catch (e) { safe = url; }
            one(vis, C.figure).style.backgroundImage = 'url("' + safe + '")';
        }
        if (typeof alt === 'string') { img.setAttribute('alt', alt); }
    }

    var TSV_HEAD = ['Mã gói', 'Tên gói', 'Toàn quốc'];
    function exportTsv(root) {
        var gs = groups(root).map(code);
        var out = [TSV_HEAD.concat(gs).join('\t')];
        var cs = cards(root);
        for (var i = 0; i < cs.length; i++) {
            var row = [code(cs[i]), txt(one(cs[i], C.name))];
            var a = priceItem(cs[i], ALL);
            row.push(a ? txt(a) : '');
            for (var k = 0; k < gs.length; k++) { var p = priceItem(cs[i], gs[k]); row.push(p ? txt(p) : ''); }
            out.push(row.join('\t'));
        }
        return out.join('\n');
    }
    function importTsv(root, text) {
        var rows = String(text || '').replace(/\r/g, '').split('\n').filter(function (r) { return r.replace(/\t/g, '').trim() !== ''; }).map(function (r) { return r.split('\t').map(function (c) { return c.replace(/^"|"$/g, '').trim(); }); });
        if (rows.length < 2) { return { ok: 0, miss: [] }; }
        var head = rows.shift();
        var cols = [];
        for (var h = 2; h < head.length; h++) { cols.push(/^to[aà]n qu[oố]c$/i.test(head[h]) ? ALL : head[h]); }
        var known = {};
        groups(root).forEach(function (g) { known[code(g)] = 1; });
        known[ALL] = 1;
        var byCode = {};
        cards(root).forEach(function (c) { byCode[code(c)] = c; });
        var ok = 0, miss = [];
        for (var r = 0; r < rows.length; r++) {
            var card = byCode[rows[r][0]];
            if (!card) { miss.push(rows[r][0]); continue; }
            for (var k = 0; k < cols.length; k++) { if (known[cols[k]]) { setPrice(card, cols[k], rows[r][k + 2] || ''); } }
            ok++;
        }
        return { ok: ok, miss: miss };
    }

    var PANEL_HTML = [
        '<div class="bgf-admin__head"><span class="bgf-admin__head-title">Quản trị bảng giá</span><span class="bgf-admin__head-btn" data-code="fold">−</span></div>',
        '<div class="bgf-admin__body">',
        '<div class="bgf-admin__sec"><div class="bgf-admin__title">Tỉnh đang xem</div>',
        '<select class="bgf-admin__full bgf-admin__f-prov"></select>',
        '<div class="bgf-admin__label">Nhóm giá của tỉnh này</div><select class="bgf-admin__full bgf-admin__f-group"></select>',
        '<label class="bgf-admin__check"><input type="checkbox" class="bgf-admin__checkbox bgf-admin__f-ok">Đã duyệt giá tỉnh này</label></div>',
        '<div class="bgf-admin__sec"><div class="bgf-admin__title">Tên nhóm giá</div><div class="bgf-admin__glist"></div>',
        '<div class="bgf-admin__btns"><span class="bgf-admin__ghost" data-code="group-add">+ Thêm nhóm</span></div></div>',
        '<div class="bgf-admin__sec"><div class="bgf-admin__title">Chọn gói</div><div class="bgf-admin__tabs bgf-admin__cards"></div>',
        '<div class="bgf-admin__btns"><span class="bgf-admin__btn" data-code="card-add">+ Nhân bản gói này</span><span class="bgf-admin__ghost" data-code="card-up">◀ Lên trước</span><span class="bgf-admin__ghost" data-code="card-down">Ra sau ▶</span><span class="bgf-admin__danger" data-code="card-del">Xoá gói</span></div></div>',
        '<div class="bgf-admin__sec"><div class="bgf-admin__title">Giá gói đang chọn (để trống = không bán)</div><div class="bgf-admin__plist"></div></div>',
        '<div class="bgf-admin__sec"><div class="bgf-admin__title">Thông tin gói đang chọn</div>',
        '<div class="bgf-admin__line"><div class="bgf-admin__half"><div class="bgf-admin__label">Mã gói</div><input type="text" class="bgf-admin__full bgf-admin__f-code" autocomplete="off"></div>',
        '<div class="bgf-admin__half"><div class="bgf-admin__label">Nhãn (HOT, Bán chạy...)</div><input type="text" class="bgf-admin__full bgf-admin__f-badge" autocomplete="off"></div></div>',
        '<div class="bgf-admin__label">Tên gói</div><input type="text" class="bgf-admin__full bgf-admin__f-name" autocomplete="off">',
        '<div class="bgf-admin__label">Mô tả ngắn</div><input type="text" class="bgf-admin__full bgf-admin__f-tagline" autocomplete="off">',
        '<div class="bgf-admin__line"><div class="bgf-admin__half"><div class="bgf-admin__label">Download</div><input type="text" class="bgf-admin__full bgf-admin__f-down" autocomplete="off"></div>',
        '<div class="bgf-admin__half"><div class="bgf-admin__label">Upload</div><input type="text" class="bgf-admin__full bgf-admin__f-up" autocomplete="off"></div></div>',
        '<div class="bgf-admin__label">Đơn vị</div><input type="text" class="bgf-admin__full bgf-admin__f-unit" autocomplete="off">',
        '<div class="bgf-admin__label">Tính năng (mỗi dòng 1 ý)</div><textarea class="bgf-admin__area bgf-admin__f-feats" rows="4"></textarea>',
        '<div class="bgf-admin__label">Đường dẫn ảnh (để trống = không ảnh)</div><input type="text" class="bgf-admin__full bgf-admin__f-img" placeholder="/Files/224/tin-tuc/ten-anh.jpg" autocomplete="off">',
        '<div class="bgf-admin__label">Mô tả ảnh (alt)</div><input type="text" class="bgf-admin__full bgf-admin__f-alt" autocomplete="off"></div>',
        '<div class="bgf-admin__sec"><div class="bgf-admin__title">Cập nhật giá hàng loạt với Excel</div>',
        '<div class="bgf-admin__note">Xuất bảng, dán vào Excel sửa giá (ô trống = không bán), rồi copy cả bảng dán lại đây và bấm Cập nhật giá. Gói nhận theo cột Mã gói.</div>',
        '<textarea class="bgf-admin__area bgf-admin__tsv" rows="6" spellcheck="false"></textarea>',
        '<div class="bgf-admin__btns"><span class="bgf-admin__ghost" data-code="tsv-export">Xuất bảng</span><span class="bgf-admin__ghost" data-code="tsv-copy">Sao chép</span><span class="bgf-admin__btn" data-code="tsv-import">Cập nhật giá</span></div></div>',
        '<div class="bgf-admin__msg"></div>',
        '<div class="bgf-admin__note">Sửa xong bấm LƯU của Light. Bảng này chỉ hiện trong trình quản trị.</div>',
        '</div>'
    ].join('');
    var FIELDS = [['bgf-admin__f-code', 'code'], ['bgf-admin__f-badge', 'badge'], ['bgf-admin__f-name', 'name'], ['bgf-admin__f-tagline', 'tagline'], ['bgf-admin__f-down', 'down'], ['bgf-admin__f-up', 'up'], ['bgf-admin__f-unit', 'unit'], ['bgf-admin__f-feats', 'feats'], ['bgf-admin__f-img', 'img'], ['bgf-admin__f-alt', 'alt']];

    function msg(st, t) {
        var b = one(st.panel, 'bgf-admin__msg');
        if (!b) { return; }
        b.textContent = t;
        clearTimeout(st.msgTimer);
        st.msgTimer = setTimeout(function () { b.textContent = ''; }, 4000);
    }
    function selCard(root, st) {
        var cs = cards(root);
        if (!st.card || cs.indexOf(st.card) < 0) { st.card = cs[0] || null; }
        return st.card;
    }
    function option(value, label, on) { var o = el('option', '', label); o.value = value; if (on) { o.selected = true; } return o; }
    function rowInput(label, cls, value, dv, placeholder) {
        var r = el('div', 'bgf-admin__row');
        r.appendChild(el('span', 'bgf-admin__rowlabel', label));
        var i = el('input', 'bgf-admin__item ' + cls);
        i.type = 'text';
        i.autocomplete = 'off';
        i.value = value;
        i.placeholder = placeholder || '';
        i.setAttribute('data-value', dv);
        r.appendChild(i);
        return r;
    }

    function renderPanel(root, st, force) {
        var p = st.panel;
        if (!p || (!force && p.contains(document.activeElement))) { return; }
        var card = selCard(root, st);
        var gs = groups(root);
        var ps = provs(root);
        var fp = one(p, 'bgf-admin__f-prov');
        fp.innerHTML = '';
        ps.forEach(function (x, i) { fp.appendChild(option(String(i), txt(one(x, C.provName)) + ' · ' + (x.getAttribute('data-value') || '?') + (txt(one(x, C.provNote)) ? ' · ' + txt(one(x, C.provNote)) : ''), x === st.prov)); });
        var fg = one(p, 'bgf-admin__f-group');
        fg.innerHTML = '';
        var cur = st.prov ? (st.prov.getAttribute('data-value') || '') : '';
        gs.forEach(function (g) { fg.appendChild(option(code(g), txt(g), code(g) === cur)); });
        fg.disabled = !st.prov;
        var ok = one(p, 'bgf-admin__f-ok');
        ok.checked = !!st.prov && txt(one(st.prov, C.provNote)) === '';
        ok.disabled = !st.prov;
        var gl = one(p, 'bgf-admin__glist');
        gl.innerHTML = '';
        gs.forEach(function (g, i) {
            var n = ps.filter(function (x) { return x.getAttribute('data-value') === code(g); }).length;
            gl.appendChild(rowInput(code(g) + ' (' + n + ' tỉnh)', 'bgf-admin__f-glabel', txt(g), String(i)));
        });
        var tabs = one(p, 'bgf-admin__cards');
        tabs.innerHTML = '';
        var cs = cards(root);
        var lastSec = null;
        cs.forEach(function (c, i) {
            var sec = c.closest('.' + C.sec);
            if (sec !== lastSec) { tabs.appendChild(el('div', 'bgf-admin__tabgap', txt(one(sec, C.secTitle)))); lastSec = sec; }
            var t = el('span', c === card ? 'bgf-admin__tabon' : 'bgf-admin__tab', txt(one(c, C.name)) || '(chưa tên)');
            t.setAttribute('data-code', 'card-pick');
            t.setAttribute('data-value', String(i));
            tabs.appendChild(t);
        });
        var pl = one(p, 'bgf-admin__plist');
        pl.innerHTML = '';
        if (card) {
            var a = priceItem(card, ALL);
            pl.appendChild(rowInput('Toàn quốc (mọi nhóm)', 'bgf-admin__f-price', a ? txt(a) : '', ALL, 'vd 350000'));
            gs.forEach(function (g) { var it = priceItem(card, code(g)); pl.appendChild(rowInput(txt(g), 'bgf-admin__f-price', it ? txt(it) : '', code(g), '')); });
        }
        var d = card ? readCard(card) : null;
        FIELDS.forEach(function (f) { var i = one(p, f[0]); i.value = d ? d[f[1]] : ''; i.disabled = !d; });
    }

    function runAction(root, st, act, btn) {
        var p = st.panel;
        var card = selCard(root, st);
        var cs = cards(root);
        var idx = parseInt(btn.getAttribute('data-value') || '0', 10);
        var area = one(p, 'bgf-admin__tsv');
        if (act === 'fold') {
            var body = one(p, 'bgf-admin__body');
            var h = !body.classList.contains(S.hide);
            body.classList.toggle(S.hide, h);
            btn.textContent = h ? '+' : '−';
            return;
        }
        if (act === 'card-pick') {
            st.card = cs[idx] || card;
            if (st.card && st.card.scrollIntoView) { st.card.scrollIntoView({ block: 'nearest', behavior: 'smooth' }); }
        } else if (act === 'card-add' && card) {
            var n = card.cloneNode(true);
            n.classList.remove(NO_DEL, S.sel);
            n.setAttribute('data-code', code(card) + '-2');
            card.parentNode.insertBefore(n, card.nextSibling);
            normalize(kids(card.parentNode, C.card));
            st.card = n;
            msg(st, 'Đã nhân bản, đổi mã gói, tên và giá cho gói mới.');
        } else if (act === 'card-del' && card) {
            if (kids(card.parentNode, C.card).length <= 1) { msg(st, 'Mỗi nhóm gói phải còn ít nhất 1 gói.'); return; }
            if (!window.confirm('Xoá gói "' + txt(one(card, C.name)) + '"?')) { return; }
            var box = card.parentNode;
            box.removeChild(card);
            normalize(kids(box, C.card));
            st.card = null;
        } else if ((act === 'card-up' || act === 'card-down') && card) {
            var sib = act === 'card-up' ? card.previousElementSibling : card.nextElementSibling;
            if (!sib || !sib.classList.contains(C.card)) { msg(st, 'Gói đã ở đầu / cuối nhóm.'); return; }
            if (act === 'card-up') { card.parentNode.insertBefore(card, sib); } else { card.parentNode.insertBefore(sib, card); }
            normalize(kids(card.parentNode, C.card));
        } else if (act === 'group-add') {
            var gs = groups(root);
            var max = 0;
            gs.forEach(function (g) { var m = /(\d+)$/.exec(code(g)); if (m) { max = Math.max(max, parseInt(m[1], 10)); } });
            var ng = gs[gs.length - 1].cloneNode(true);
            ng.classList.remove(NO_DEL);
            ng.setAttribute('data-code', 'N' + (max + 1));
            setTxt(ng, 'N' + (max + 1) + ' · Nhóm mới');
            one(root, C.groups).appendChild(ng);
            msg(st, 'Đã thêm nhóm N' + (max + 1) + '. Nhập giá cho nhóm này rồi gán tỉnh vào.');
        } else if (act === 'tsv-export') {
            area.value = exportTsv(root);
            msg(st, 'Đã xuất bảng.');
            return;
        } else if (act === 'tsv-copy') {
            if (!area.value.trim()) { area.value = exportTsv(root); }
            area.select();
            try { document.execCommand('copy'); msg(st, 'Đã sao chép, dán vào Excel.'); } catch (e) { msg(st, 'Bấm Ctrl+C để sao chép.'); }
            return;
        } else if (act === 'tsv-import') {
            if (!area.value.trim()) { msg(st, 'Dán bảng từ Excel vào ô trước.'); return; }
            if (!window.confirm('Cập nhật giá theo bảng vừa dán?')) { return; }
            var r = importTsv(root, area.value);
            msg(st, 'Đã cập nhật ' + r.ok + ' gói.' + (r.miss.length ? ' Không thấy mã: ' + r.miss.join(', ') : ''));
        }
        render(root, st);
        renderPanel(root, st, true);
    }

    function onInput(root, st, t) {
        var card = selCard(root, st);
        var p = st.panel;
        if (t.classList.contains('bgf-admin__f-prov')) {
            st.prov = provs(root)[parseInt(t.value, 10)] || st.prov;
            render(root, st);
            renderPanel(root, st, true);
            return;
        }
        if (t.classList.contains('bgf-admin__f-group')) {
            if (st.prov) { st.prov.setAttribute('data-value', t.value); }
            render(root, st);
            renderPanel(root, st, true);
            return;
        }
        if (t.classList.contains('bgf-admin__f-ok')) {
            if (st.prov) { setTxt(one(st.prov, C.provNote), t.checked ? '' : NOTE_TODO); }
            renderPanel(root, st, true);
            return;
        }
        if (t.classList.contains('bgf-admin__f-glabel')) {
            setTxt(groups(root)[parseInt(t.getAttribute('data-value'), 10)], t.value);
            return;
        }
        if (!card) { return; }
        if (t.classList.contains('bgf-admin__f-price')) {
            setPrice(card, t.getAttribute('data-value'), t.value);
            render(root, st);
            return;
        }
        for (var i = 0; i < FIELDS.length; i++) {
            if (!t.classList.contains(FIELDS[i][0])) { continue; }
            var k = FIELDS[i][1];
            var v = t.value;
            if (k === 'code') { card.setAttribute('data-code', v.trim()); }
            else if (k === 'down' || k === 'up') { setTxt(one(one(card, k === 'down' ? C.down : C.up), C.num), v); }
            else if (k === 'feats') { setFeats(card, v); }
            else if (k === 'img') { setImage(card, v, null); }
            else if (k === 'alt') { var im = one(card, C.img); if (im) { im.setAttribute('alt', v); } }
            else if (k === 'name') { setTxt(one(card, C.name), v); var tab = p.querySelector('.bgf-admin__tabon'); if (tab) { tab.textContent = v; } }
            else { setTxt(one(card, k === 'badge' ? C.badge : k === 'tagline' ? C.tagline : C.unit), v); }
            render(root, st);
            return;
        }
    }

    function cleanAdmin(root) {
        all(root, S.panel).forEach(function (x) { x.parentNode.removeChild(x); });
        root.classList.remove(S.admin);
        all(root, S.sel).forEach(function (x) { x.classList.remove(S.sel); });
    }
    function openAdmin(root) {
        var st = store.get(root);
        if (!st || st.admin) { return; }
        cleanAdmin(root);
        var p = el('div', S.panel);
        p.innerHTML = PANEL_HTML;
        root.appendChild(p);
        st.panel = p;
        st.admin = true;
        root.classList.add(S.admin);
        render(root, st);
        renderPanel(root, st, true);
    }
    function closeAdmin(root) {
        var st = store.get(root);
        if (!st) { return; }
        st.admin = false;
        st.panel = null;
        cleanAdmin(root);
        render(root, st);
    }
    function isEdit(root, st) {
        if (st.forced || EDIT_URL.test(location.href)) { return true; }
        try { if (window.top !== window && EDIT_URL.test(window.top.location.href)) { return true; } } catch (e) { return false; }
        return !!root.closest(EDIT_FRAME);
    }
    function checkEdit(root) {
        var st = store.get(root);
        if (!st) { return; }
        var want = isEdit(root, st);
        if (want && !st.admin) { openAdmin(root); } else if (!want && st.admin) { closeAdmin(root); }
    }

    function initOne(root) {
        if (store.has(root)) { render(root, store.get(root)); return; }
        var st = { prov: null, card: null, admin: false, forced: false, panel: null, msgTimer: 0, timers: [] };
        store.set(root, st);
        cleanAdmin(root);
        all(root, C.picker).forEach(function (d) { d.removeAttribute('open'); });
        st.onClick = function (e) {
            var t = e.target;
            if (!t || !t.closest) { return; }
            if (t.closest(EDIT_BTN)) { st.forced = true; st.timers.push(setTimeout(function () { checkEdit(root); }, 300)); return; }
            if (!root.contains(t)) { all(root, C.picker).forEach(function (d) { d.removeAttribute('open'); }); return; }
            if (st.panel && st.panel.contains(t)) {
                var b = t.closest('[data-code]');
                if (b && st.panel.contains(b)) { runAction(root, st, b.getAttribute('data-code'), b); }
                return;
            }
            var pv = t.closest('.' + C.prov);
            if (pv && root.contains(pv)) {
                st.prov = pv;
                var d = pv.closest('.' + C.picker);
                if (d) { d.removeAttribute('open'); }
                render(root, st);
                renderPanel(root, st, true);
                return;
            }
            var c = t.closest('.' + C.card);
            if (c && st.admin) { st.card = c; render(root, st); renderPanel(root, st, true); }
        };
        st.onInput = function (e) { if (st.panel && e.target && st.panel.contains(e.target)) { onInput(root, st, e.target); } };
        st.onKey = function (e) { if (e.key === 'Escape') { all(root, C.picker).forEach(function (d) { d.removeAttribute('open'); }); } };
        document.addEventListener('click', st.onClick);
        document.addEventListener('input', st.onInput);
        document.addEventListener('change', st.onInput);
        document.addEventListener('keydown', st.onKey);
        render(root, st);
        checkEdit(root);
        st.timers.push(setTimeout(function () { checkEdit(root); }, 1500));
    }
    function destroyOne(root) {
        var st = store.get(root);
        if (!st) { return; }
        document.removeEventListener('click', st.onClick);
        document.removeEventListener('input', st.onInput);
        document.removeEventListener('change', st.onInput);
        document.removeEventListener('keydown', st.onKey);
        clearTimeout(st.msgTimer);
        st.timers.forEach(clearTimeout);
        cleanAdmin(root);
        store.delete(root);
    }
    function each(scope, fn) {
        var base = scope || document;
        if (base.matches && base.matches(ROOT)) { fn(base); }
        Array.prototype.slice.call(base.querySelectorAll(ROOT)).forEach(fn);
    }
    window.bgfPrice = {
        init: function (scope) { each(scope, initOne); },
        destroy: function (scope) { each(scope, destroyOne); },
        openAdmin: function (scope) { each(scope, function (r) { var s = store.get(r); if (s) { s.forced = true; openAdmin(r); } }); }
    };
    if (document.readyState === 'loading') { document.addEventListener('DOMContentLoaded', function () { window.bgfPrice.init(); }); } else { window.bgfPrice.init(); }
})();
