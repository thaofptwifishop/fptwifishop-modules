(function () {
    /* bgf: price source page. Admin panel only in EditViewLight. */
    if (window.bgfPrice && window.bgfPrice.set) { window.bgfPrice.init(); return; }
    if (window.bgfPrice) { window.bgfPrice.destroy(); }

    var ROOT = '.bgf';
    var C = {
        sec: 'bgf__sec', list: 'bgf__list', card: 'bgf__card', visual: 'bgf__visual', figure: 'bgf__figure', img: 'bgf__img',
        badge: 'bgf__badge', name: 'bgf__name', tagline: 'bgf__tagline', amount: 'bgf__amount', unit: 'bgf__unit', where: 'bgf__where',
        down: 'bgf__speed-down', up: 'bgf__speed-up', num: 'bgf__speed-num', feats: 'bgf__features', feat: 'bgf__feature', featText: 'bgf__feature-text',
        prices: 'bgf__prices', price: 'bgf__price', picker: 'bgf__picker', cur: 'bgf__picker-cur', provs: 'bgf__provs', prov: 'bgf__prov',
        provName: 'bgf__prov-name', provNote: 'bgf__prov-note', groups: 'bgf__groups', group: 'bgf__group', secTitle: 'bgf__sec-title',
        wards: 'bgf__prov-wards', overs: 'bgf__overs', over: 'bgf__over', wpick: 'bgf__wpick', wcur: 'bgf__wpick-cur', wsearch: 'bgf__wsearch', wlist: 'bgf__wlist', witem: 'bgf__witem'
    };
    var S = {
        cardOff: 'bgf__card--js-off', secOff: 'bgf__sec--js-off', provOn: 'bgf__prov--js-on', badgeShow: 'bgf__badge--js-show',
        sel: 'bgf__card--js-selected', admin: 'bgf--js-admin', panel: 'bgf-admin', hide: 'bgf-admin__body--js-hide',
        wpickOff: 'bgf__wpick--js-off', witemOn: 'bgf__witem--js-on', witemHide: 'bgf__witem--js-hide', oboxOff: 'bgf-admin__obox--js-off', wardHide: 'bgf-admin__ward--js-hide', wardOther: 'bgf-admin__ward--js-other'
    };
    var NO_DEL = 'ws1NoDelete';
    var ALL = 'all';
    var OFF = '-';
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

    function closePicks(root) { all(root, C.picker).concat(all(root, C.wpick)).forEach(function (d) { d.removeAttribute('open'); }); }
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
    function isOff(p) { return !!p && txt(p) === OFF; }
    function priceOf(card, g, g2) {
        var p = priceItem(card, g);
        if (isOff(p)) { return null; }
        if (p && digits(txt(p))) { return { v: digits(txt(p)), all: false }; }
        p = g2 ? priceItem(card, g2) : null;
        if (isOff(p)) { return null; }
        if (p && digits(txt(p))) { return { v: digits(txt(p)), all: false }; }
        p = priceItem(card, ALL);
        if (p && digits(txt(p))) { return { v: digits(txt(p)), all: true }; }
        return null;
    }
    function setPrice(card, g, value) {
        var box = one(card, C.prices);
        if (!box) { return; }
        var item = priceItem(card, g);
        var off = String(value === undefined || value === null ? '' : value).trim() === OFF;
        var n = off ? OFF : digits(value);
        if (!n) { if (item) { box.removeChild(item); } normalize(kids(box, C.price)); return; }
        if (!item) {
            item = el('li', C.price + ' ws1adsitem');
            item.setAttribute('data-code', g);
            box.appendChild(item);
        }
        setTxt(item, String(n));
        normalize(kids(box, C.price));
    }

    function plain(v) { return String(v || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/g, 'd'); }
    function split(v) { return String(v || '').split(';').map(function (x) { return x.trim(); }).filter(function (x) { return x !== ''; }); }
    function wardsOf(prov) { return prov ? split(txt(one(prov, C.wards))) : []; }
    function oversOf(root, prov) {
        var slug = code(prov);
        return kids(one(root, C.overs), C.over).filter(function (o) { return slug && code(o) === slug; });
    }
    function overOf(root, prov, ward) {
        if (!ward) { return null; }
        var list = oversOf(root, prov);
        for (var i = 0; i < list.length; i++) { if (split(txt(list[i])).indexOf(ward) >= 0) { return list[i]; } }
        return null;
    }
    function groupFor(root, prov, ward) {
        var o = overOf(root, prov, ward);
        if (o) { return o.getAttribute('data-value') || ''; }
        return prov ? (prov.getAttribute('data-value') || '') : '';
    }
    function buildWards(root, st) {
        var pick = one(root, C.wpick);
        var list = one(root, C.wlist);
        if (!pick || !list) { return; }
        if (st.wfor === st.prov && list.children.length) { return; }
        st.wfor = st.prov;
        list.innerHTML = '';
        var ws = wardsOf(st.prov);
        pick.classList.toggle(S.wpickOff, !ws.length);
        var first = el('li', C.witem, 'Tất cả phường / xã');
        first.setAttribute('data-value', '');
        list.appendChild(first);
        ws.forEach(function (w) { var li = el('li', C.witem, w); li.setAttribute('data-value', w); list.appendChild(li); });
        var se = one(root, C.wsearch);
        if (se) { se.value = ''; }
    }
    function filterWards(root, q) {
        var k = plain(q).trim();
        all(root, C.witem).forEach(function (li) { li.classList.toggle(S.witemHide, k !== '' && plain(li.textContent).indexOf(k) < 0); });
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
        if (st.ward && wardsOf(prov).indexOf(st.ward) < 0) { st.ward = ''; }
        var g = groupFor(root, prov, st.ward);
        var gp = prov ? (prov.getAttribute('data-value') || '') : '';
        var pname = prov ? txt(one(prov, C.provName)) : '';
        var place = st.ward ? st.ward + ', ' + pname : pname;
        buildWards(root, st);
        setTxt(one(root, C.wcur), st.ward || 'Tất cả phường / xã');
        all(root, C.witem).forEach(function (li) { li.classList.toggle(S.witemOn, (li.getAttribute('data-value') || '') === st.ward); });
        var list = provs(root);
        for (var i = 0; i < list.length; i++) { list[i].classList.toggle(S.provOn, list[i] === prov); }
        setTxt(one(root, C.cur), pname || 'Chọn tỉnh / thành');
        var cs = cards(root);
        for (var k = 0; k < cs.length; k++) {
            var p = priceOf(cs[k], g, gp);
            cs[k].classList.toggle(S.cardOff, !p && !st.admin);
            setTxt(one(cs[k], C.amount), p ? fmt(p.v) : 'Chưa có giá');
            setTxt(one(cs[k], C.where), p ? (p.all ? 'Giá toàn quốc · đã gồm VAT' : 'Giá tại ' + place + ' · đã gồm VAT') : 'Gói chưa có giá ở nhóm này');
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
        '<div class="bgf-admin__sec"><div class="bgf-admin__title">Giá riêng theo phường / xã của tỉnh này</div>',
        '<div class="bgf-admin__note">Phường / xã không tick thì theo giá của tỉnh. Giá riêng: thêm nhóm giá mới (mục Tên nhóm giá), nhập giá gói khác biệt cho nhóm đó (gói để trống sẽ lấy giá của tỉnh, ghi - là không bán / ẩn gói), rồi tick phường / xã vào đây.</div>',
        '<div class="bgf-admin__tabs bgf-admin__olist"></div>',
        '<div class="bgf-admin__btns"><span class="bgf-admin__ghost" data-code="over-add">+ Thêm giá riêng</span><span class="bgf-admin__danger" data-code="over-del">Xoá giá riêng này</span></div>',
        '<div class="bgf-admin__obox"><div class="bgf-admin__label">Nhóm giá áp dụng</div><select class="bgf-admin__full bgf-admin__f-ogroup"></select>',
        '<div class="bgf-admin__label">Phường / xã áp dụng: <span class="bgf-admin__ocount"></span></div>',
        '<input type="text" class="bgf-admin__full bgf-admin__f-osearch" placeholder="Tìm phường / xã..." autocomplete="off">',
        '<div class="bgf-admin__btns"><span class="bgf-admin__ghost" data-code="ward-all">Tick tất cả đang lọc</span><span class="bgf-admin__ghost" data-code="ward-none">Bỏ tick đang lọc</span></div>',
        '<div class="bgf-admin__wards"></div></div></div>',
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
        renderOvers(root, st);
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

    function renderOvers(root, st) {
        var p = st.panel;
        var ovs = oversOf(root, st.prov);
        if (ovs.indexOf(st.over) < 0) { st.over = ovs[0] || null; }
        var ol = one(p, 'bgf-admin__olist');
        ol.innerHTML = '';
        ovs.forEach(function (o, i) {
            var t = el('span', o === st.over ? 'bgf-admin__tabon' : 'bgf-admin__tab', 'Giá riêng ' + (i + 1) + ': ' + (o.getAttribute('data-value') || '?') + ' (' + split(txt(o)).length + ')');
            t.setAttribute('data-code', 'over-pick');
            t.setAttribute('data-value', String(i));
            ol.appendChild(t);
        });
        one(p, 'bgf-admin__obox').classList.toggle(S.oboxOff, !st.over);
        if (!st.over) { return; }
        var og = one(p, 'bgf-admin__f-ogroup');
        og.innerHTML = '';
        groups(root).forEach(function (g) { og.appendChild(option(code(g), txt(g), code(g) === st.over.getAttribute('data-value'))); });
        one(p, 'bgf-admin__f-osearch').value = st.osearch || '';
        renderWardBoxes(root, st);
    }
    function renderWardBoxes(root, st) {
        var p = st.panel;
        var box = one(p, 'bgf-admin__wards');
        box.innerHTML = '';
        var mine = split(txt(st.over));
        var other = {};
        oversOf(root, st.prov).forEach(function (o) { if (o !== st.over) { split(txt(o)).forEach(function (w) { other[w] = o.getAttribute('data-value') || '?'; }); } });
        wardsOf(st.prov).forEach(function (w) {
            var lab = el('label', 'bgf-admin__ward');
            var cb = el('input', 'bgf-admin__checkbox bgf-admin__f-ward');
            cb.type = 'checkbox';
            cb.setAttribute('data-value', w);
            cb.checked = mine.indexOf(w) >= 0;
            if (other[w]) { cb.disabled = true; lab.classList.add(S.wardOther); }
            lab.appendChild(cb);
            lab.appendChild(document.createTextNode(w + (other[w] ? ' · ' + other[w] : '')));
            box.appendChild(lab);
        });
        filterBoxes(st);
        countWards(st);
    }
    function filterBoxes(st) {
        var k = plain(st.osearch || '').trim();
        all(st.panel, 'bgf-admin__ward').forEach(function (l) { l.classList.toggle(S.wardHide, k !== '' && plain(l.textContent).indexOf(k) < 0); });
    }
    function countWards(st) {
        var n = split(txt(st.over)).length;
        setTxt(one(st.panel, 'bgf-admin__ocount'), n + ' / ' + wardsOf(st.prov).length + ' đã tick');
    }
    function setOverWards(root, st, list) {
        var all2 = wardsOf(st.prov);
        list = all2.filter(function (w) { return list.indexOf(w) >= 0; });
        setTxt(st.over, list.join(';'));
        countWards(st);
        var ol = one(st.panel, 'bgf-admin__olist');
        if (ol) { var on = ol.querySelector('.bgf-admin__tabon'); if (on) { on.textContent = on.textContent.replace(/\(\d+\)$/, '(' + list.length + ')'); } }
        render(root, st);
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
        } else if (act === 'over-pick') {
            st.over = oversOf(root, st.prov)[idx] || st.over;
        } else if (act === 'over-add' && st.prov) {
            var ob = one(root, C.overs);
            var no = el('li', C.over + ' ws1adsitem');
            no.setAttribute('data-code', code(st.prov));
            no.setAttribute('data-value', st.prov.getAttribute('data-value') || '');
            ob.appendChild(no);
            normalize(kids(ob, C.over));
            st.over = no;
            st.osearch = '';
            msg(st, 'Chọn nhóm giá rồi tick phường / xã áp dụng.');
        } else if (act === 'over-del' && st.over) {
            if (!window.confirm('Xoá giá riêng này? Các phường / xã trong đó sẽ theo giá của tỉnh.')) { return; }
            var ob2 = st.over.parentNode;
            ob2.removeChild(st.over);
            normalize(kids(ob2, C.over));
            st.over = null;
        } else if ((act === 'ward-all' || act === 'ward-none') && st.over) {
            var cur = split(txt(st.over));
            all(p, 'bgf-admin__ward').forEach(function (l) {
                var cb = one(l, 'bgf-admin__f-ward');
                if (l.classList.contains(S.wardHide) || cb.disabled) { return; }
                var w = cb.getAttribute('data-value');
                var at = cur.indexOf(w);
                if (act === 'ward-all' && at < 0) { cur.push(w); }
                if (act === 'ward-none' && at >= 0) { cur.splice(at, 1); }
            });
            setOverWards(root, st, cur);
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

    function onInput(root, st, t, e2) {
        var card = selCard(root, st);
        var p = st.panel;
        if (t.classList.contains('bgf-admin__f-prov')) {
            st.prov = provs(root)[parseInt(t.value, 10)] || st.prov;
            st.ward = '';
            st.over = null;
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
        if (t.classList.contains('bgf-admin__f-ogroup')) {
            if (st.over) { st.over.setAttribute('data-value', t.value); }
            render(root, st);
            renderPanel(root, st, true);
            return;
        }
        if (t.classList.contains('bgf-admin__f-osearch')) {
            st.osearch = t.value;
            filterBoxes(st);
            return;
        }
        if (t.classList.contains('bgf-admin__f-ward')) {
            if (e2 === 'input') { return; }
            var cur = split(txt(st.over));
            var w = t.getAttribute('data-value');
            var at = cur.indexOf(w);
            if (t.checked && at < 0) { cur.push(w); }
            if (!t.checked && at >= 0) { cur.splice(at, 1); }
            setOverWards(root, st, cur);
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
        var st0 = store.get(root);
        if (st0 && st0.wrap && st0.wrap.parentNode) { st0.wrap.parentNode.removeChild(st0.wrap); }
        if (st0) { st0.wrap = null; }
        root.classList.remove(S.admin);
        all(root, S.sel).forEach(function (x) { x.classList.remove(S.sel); });
    }
    function openAdmin(root) {
        var st = store.get(root);
        if (!st || st.admin) { return; }
        cleanAdmin(root);
        var p = el('div', S.panel + ' preventedit preventeditallchild');
        p.innerHTML = PANEL_HTML;
        ['pointerdown', 'pointerup', 'mousedown', 'mouseup', 'click', 'dblclick', 'touchstart', 'focusin', 'keydown', 'keyup', 'keypress'].forEach(function (type) {
            p.addEventListener(type, function (e) {
                e.stopPropagation();
                if (type !== 'click') { return; }
                var bt = e.target.closest ? e.target.closest('[data-code]') : null;
                if (bt && p.contains(bt)) { runAction(root, st, bt.getAttribute('data-code'), bt); }
            });
        });
        var sec = root.closest('[class*="w1-freecustom-cop"]');
        var m = sec ? /w1-freecustom-cop\d+/.exec(sec.className) : null;
        var wrap = el('div', (m ? m[0] + ' ' : '') + 'preventedit preventeditallchild');
        wrap.appendChild(p);
        document.body.appendChild(wrap);
        st.wrap = wrap;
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
    function stripState(root) {
        var list = [root].concat(Array.prototype.slice.call(root.querySelectorAll('[class*="--js-"]')));
        list.forEach(function (n) {
            Array.prototype.slice.call(n.classList).forEach(function (c) { if (c.indexOf('--js-') > 0) { n.classList.remove(c); } });
        });
        var wl = one(root, C.wlist);
        if (wl) { wl.innerHTML = ''; }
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
        var st = { prov: null, ward: '', wfor: null, over: null, osearch: '', card: null, admin: false, forced: false, panel: null, msgTimer: 0, timers: [] };
        store.set(root, st);
        cleanAdmin(root);
        closePicks(root);
        st.onClick = function (e) {
            var t = e.target;
            if (!t || !t.closest) { return; }
            if (t.closest(EDIT_BTN)) { st.forced = true; st.timers.push(setTimeout(function () { checkEdit(root); }, 300)); return; }
            if (!root.contains(t)) { closePicks(root); return; }
            if (st.panel && st.panel.contains(t)) { return; }
            var sm = t.closest('summary');
            if (sm && root.contains(sm)) { var own = sm.parentNode; all(root, C.picker).concat(all(root, C.wpick)).forEach(function (d) { if (d !== own) { d.removeAttribute('open'); } }); }
            var wi = t.closest('.' + C.witem);
            if (wi && root.contains(wi)) {
                st.ward = wi.getAttribute('data-value') || '';
                var wd = wi.closest('.' + C.wpick);
                if (wd) { wd.removeAttribute('open'); }
                render(root, st);
                return;
            }
            if (t.closest('.' + C.wsearch)) { return; }
            var pv = t.closest('.' + C.prov);
            if (pv && root.contains(pv)) {
                if (pv !== st.prov) { st.ward = ''; st.over = null; }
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
        st.onInput = function (e) {
            var t = e.target;
            if (!t || !t.classList) { return; }
            if (t.classList.contains(C.wsearch) && root.contains(t)) { filterWards(root, t.value); return; }
            if (st.panel && st.panel.contains(t)) { onInput(root, st, t, e.type); }
        };
        st.onKey = function (e) { if (e.key === 'Escape') { closePicks(root); } };
        document.addEventListener('click', st.onClick);
        document.addEventListener('input', st.onInput);
        document.addEventListener('change', st.onInput);
        document.addEventListener('keydown', st.onKey);
        stripState(root);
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
    function firstRoot() { return document.querySelector(ROOT); }
    function refresh(root) {
        var st = store.get(root);
        if (!st) { return; }
        render(root, st);
        if (st.admin) { renderPanel(root, st, true); }
    }
    function grpCode(root, g) {
        var s = String(g === undefined || g === null ? '' : g).trim();
        if (/^(all|to[aà]n qu[oố]c)$/i.test(s)) { return ALL; }
        s = s.toUpperCase();
        return groups(root).some(function (x) { return code(x) === s; }) ? s : null;
    }
    function cardBy(root, c) {
        var cs = cards(root), k = String(c || '').trim(), lk = k.toLowerCase();
        for (var i = 0; i < cs.length; i++) { if (code(cs[i]) === k) { return cs[i]; } }
        for (var j = 0; j < cs.length; j++) { if (code(cs[j]).toLowerCase() === lk) { return cs[j]; } }
        return null;
    }
    function provBy(root, slug) {
        var ps = provs(root), k = String(slug || '').trim().toLowerCase();
        for (var i = 0; i < ps.length; i++) { if (code(ps[i]) === k) { return ps[i]; } }
        return null;
    }
    function bare(w) { return plain(w).replace(/^(phuong|xa|dac khu|thi tran)\s+/, '').trim(); }
    function findWard(list, name) {
        var n = String(name || '').trim();
        if (list.indexOf(n) >= 0) { return n; }
        var p = plain(n).trim(), b = bare(n), hit = [];
        for (var i = 0; i < list.length; i++) { if (plain(list[i]) === p) { return list[i]; } }
        for (var j = 0; j < list.length; j++) { if (bare(list[j]) === b) { hit.push(list[j]); } }
        return hit.length === 1 ? hit[0] : null;
    }
    function money(v) {
        if (v === undefined || v === null || String(v).trim() === '') { return 0; }
        var s = String(v).trim().toLowerCase();
        var n = digits(s);
        if (/k$/.test(s)) { n = n * 1000; }
        return n;
    }
    function priceTxt(card, g) { var p = priceItem(card, g); return p ? txt(p) : ''; }

    function apiSet(root, goi, nhom, gia) {
        var card = cardBy(root, goi);
        if (!card) { return { err: 'không có gói', goi: goi }; }
        var g = grpCode(root, nhom);
        if (!g) { return { err: 'không có nhóm', nhom: nhom }; }
        var n = String(gia === undefined || gia === null ? '' : gia).trim() === OFF ? OFF : money(gia);
        if (n !== OFF && n && n < 1000) { return { err: 'giá quá nhỏ', goi: goi, gia: gia }; }
        var before = priceTxt(card, g);
        setPrice(card, g, n ? String(n) : '');
        return { goi: code(card), nhom: g, truoc: before, sau: priceTxt(card, g) };
    }
    function apiGroup(root, c, ten) {
        var k = String(c || '').trim().toUpperCase();
        if (!/^N\d+$/.test(k)) { return { err: 'mã nhóm phải dạng N13', nhom: c }; }
        var label = String(ten || '').trim();
        if (label.toUpperCase().indexOf(k + ' ') !== 0) { label = k + ' · ' + (label || 'Nhóm mới'); }
        var gs = groups(root);
        for (var i = 0; i < gs.length; i++) {
            if (code(gs[i]) === k) { var b = txt(gs[i]); setTxt(gs[i], label); return { nhom: k, truoc: b, sau: label }; }
        }
        var ng = gs[gs.length - 1].cloneNode(true);
        ng.classList.remove(NO_DEL);
        ng.setAttribute('data-code', k);
        setTxt(ng, label);
        one(root, C.groups).appendChild(ng);
        normalize(groups(root));
        return { nhom: k, truoc: '', sau: label };
    }
    function provState(p) { return { nhom: p.getAttribute('data-value') || '', duyet: txt(one(p, C.provNote)) === '' }; }
    function apiProvince(root, slug, nhom, ok) {
        var p = provBy(root, slug);
        if (!p) { return { err: 'không có tỉnh', tinh: slug }; }
        var before = provState(p);
        if (nhom !== undefined && nhom !== null && nhom !== '') {
            var g = grpCode(root, nhom);
            if (!g || g === ALL) { return { err: 'không có nhóm', nhom: nhom }; }
            p.setAttribute('data-value', g);
        }
        if (ok === true || ok === false) { setTxt(one(p, C.provNote), ok ? '' : NOTE_TODO); }
        return { tinh: code(p), truoc: before, sau: provState(p) };
    }
    function overSummary(root, p) {
        return oversOf(root, p).map(function (o) { return (o.getAttribute('data-value') || '?') + ':' + split(txt(o)).length; }).join(', ');
    }
    function apiWards(root, slug, nhom, list, mode) {
        var p = provBy(root, slug);
        if (!p) { return { err: 'không có tỉnh', tinh: slug }; }
        var g = grpCode(root, nhom);
        if (!g || g === ALL) { return { err: 'không có nhóm', nhom: nhom }; }
        mode = mode || 'set';
        if (['set', 'add', 'del'].indexOf(mode) < 0) { return { err: 'mode phải là set / add / del' }; }
        if (!Array.isArray(list)) { list = split(String(list || '').replace(/\n/g, ';')); }
        var known = wardsOf(p), want = [], miss = [];
        list.forEach(function (w) { var f = findWard(known, w); if (f) { if (want.indexOf(f) < 0) { want.push(f); } } else { miss.push(w); } });
        if (miss.length) { return { err: 'không thấy phường / xã (chưa sửa gì)', khongThay: miss }; }
        var before = overSummary(root, p);
        var box = one(root, C.overs);
        var mine = oversOf(root, p).filter(function (o) { return o.getAttribute('data-value') === g; });
        var target = mine[0] || null;
        var cur = target ? split(txt(target)) : [];
        for (var i = 1; i < mine.length; i++) { cur = cur.concat(split(txt(mine[i]))); box.removeChild(mine[i]); }
        var moved = [];
        if (mode !== 'del') {
            oversOf(root, p).forEach(function (o) {
                if (o === target) { return; }
                var ws = split(txt(o)), keep = ws.filter(function (w) { return want.indexOf(w) < 0; });
                if (keep.length !== ws.length) { moved.push((o.getAttribute('data-value') || '?') + ' → ' + g + ': ' + (ws.length - keep.length)); setTxt(o, keep.join(';')); }
            });
        }
        if (mode === 'set') { cur = want.slice(); }
        else if (mode === 'add') { want.forEach(function (w) { if (cur.indexOf(w) < 0) { cur.push(w); } }); }
        else { cur = cur.filter(function (w) { return want.indexOf(w) < 0; }); }
        cur = known.filter(function (w) { return cur.indexOf(w) >= 0; });
        if (cur.length && !target) {
            target = el('li', C.over + ' ws1adsitem');
            target.setAttribute('data-code', code(p));
            target.setAttribute('data-value', g);
            box.appendChild(target);
        }
        if (target) { setTxt(target, cur.join(';')); }
        var empty = 0;
        oversOf(root, p).forEach(function (o) { if (!split(txt(o)).length) { box.removeChild(o); empty++; } });
        normalize(kids(box, C.over));
        var out = { tinh: code(p), nhom: g, truoc: before, sau: overSummary(root, p) };
        if (moved.length) { out.chuyen = moved; }
        if (empty) { out.xoaRong = empty; }
        return out;
    }
    function exportProvs(root) {
        var out = ['Tỉnh\tNhóm\tĐã duyệt\tSố phường / xã'];
        provs(root).forEach(function (p) { out.push([code(p), p.getAttribute('data-value') || '', txt(one(p, C.provNote)) === '' ? 'x' : '', wardsOf(p).length].join('\t')); });
        return out.join('\n');
    }
    function exportOvers(root, slug) {
        var out = ['Tỉnh\tNhóm\tSố\tPhường / xã'];
        kids(one(root, C.overs), C.over).forEach(function (o) {
            if (slug && code(o) !== slug) { return; }
            var ws = split(txt(o));
            out.push([code(o), o.getAttribute('data-value') || '', ws.length, ws.join('; ')].join('\t'));
        });
        return out.join('\n');
    }
    function exportGroups(root) {
        return groups(root).map(function (g) {
            var n = provs(root).filter(function (p) { return p.getAttribute('data-value') === code(g); }).length;
            return code(g) + '\t' + txt(g) + '\t' + n + ' tỉnh';
        }).join('\n');
    }
    function apiCard(root, goi, data) {
        var card = cardBy(root, goi);
        if (!card) { return { err: 'không có gói', goi: goi }; }
        if (!data || typeof data !== 'object') { return { err: 'thiếu dữ liệu', goi: goi }; }
        var keys = ['name', 'tagline', 'badge', 'unit', 'down', 'up', 'feats', 'img', 'alt'];
        var bad = Object.keys(data).filter(function (k) { return keys.indexOf(k) < 0; });
        if (bad.length) { return { err: 'trường không hợp lệ', truong: bad }; }
        var before = readCard(card), changed = {};
        keys.forEach(function (k) {
            if (!(k in data)) { return; }
            var v = Array.isArray(data[k]) ? data[k].join('\n') : String(data[k] === null || data[k] === undefined ? '' : data[k]);
            if (k === 'feats') { setFeats(card, v); }
            else if (k === 'img') { setImage(card, v, 'alt' in data ? String(data.alt) : null); }
            else if (k === 'alt') { var im = one(card, C.img); if (im) { im.setAttribute('alt', v); } }
            else if (k === 'down' || k === 'up') { setTxt(one(one(card, k === 'down' ? C.down : C.up), C.num), v); }
            else { setTxt(one(card, k === 'name' ? C.name : k === 'badge' ? C.badge : k === 'tagline' ? C.tagline : C.unit), v); }
        });
        var after = readCard(card);
        keys.forEach(function (k) { if (before[k] !== after[k]) { changed[k] = [before[k], after[k]]; } });
        return { goi: code(card), doi: changed };
    }
    function api(fn) {
        return function () {
            var root = firstRoot();
            if (!root) { return { err: 'không thấy bảng giá .bgf' }; }
            var args = Array.prototype.slice.call(arguments);
            var r;
            if (Array.isArray(args[0]) && Array.isArray(args[0][0])) {
                r = args[0].map(function (a) { return fn.apply(null, [root].concat(a)); });
            } else {
                r = fn.apply(null, [root].concat(args));
            }
            refresh(root);
            return r;
        };
    }
    window.bgfPrice = {
        init: function (scope) { each(scope, initOne); },
        destroy: function (scope) { each(scope, destroyOne); },
        openAdmin: function (scope) { each(scope, function (r) { var s = store.get(r); if (s) { s.forced = true; openAdmin(r); } }); },
        export: function (kind, slug) {
            var root = firstRoot();
            if (!root) { return ''; }
            if (kind === 'tinh') { return exportProvs(root); }
            if (kind === 'rieng') { return exportOvers(root, slug); }
            if (kind === 'nhom') { return exportGroups(root); }
            return exportTsv(root);
        },
        set: api(apiSet),
        group: api(apiGroup),
        province: api(apiProvince),
        wards: api(apiWards),
        card: api(apiCard)
    };
    if (document.readyState === 'loading') { document.addEventListener('DOMContentLoaded', function () { window.bgfPrice.init(); }); } else { window.bgfPrice.init(); }
})();
