#!/usr/bin/env node
// Usage: node tools/gen.js data/<slug>.json [--out dir]
// Writes modules/<slug>/m*_copN.html and head/<slug>.html from templates/<template>/
const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..');
const SITE = 'https://fptwifishop.vn';
const args = process.argv.slice(2);
const dataFile = args.find(a => !a.startsWith('--'));
const outIdx = args.indexOf('--out');
const OUT = outIdx >= 0 ? path.resolve(args[outIdx + 1]) : ROOT;
if (!dataFile) { console.error('usage: node tools/gen.js data/<slug>.json [--out dir]'); process.exit(2); }

const d = JSON.parse(fs.readFileSync(path.resolve(ROOT, dataFile), 'utf8'));
const TPL = path.join(ROOT, 'templates', d.template);
const S = JSON.parse(fs.readFileSync(path.join(TPL, 'shared.json'), 'utf8'));
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const txt = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const html = x => (typeof x === 'object' && x.html !== undefined) ? x.html : txt(x);
const img = f => (/^\//.test(f) ? f : S.imgDir + f);
const first = (i, cls) => cls + (i === 0 ? ' ws1NoDelete' : '');

const bodies = {
  'm1-hero': () =>
    '<div class="mapd-hero" role="main"><div class="mapd-hero__container ws1DefaultWidth"><ol class="mapd-hero__crumb">' +
    '<li class="mapd-hero__crumbitem"><a class="mapd-hero__crumblink ws1Link" href="/"><span class="allowedit">Trang chủ</span></a></li>' +
    '<li class="mapd-hero__crumbitem"><a class="mapd-hero__crumblink ws1Link" href="' + S.parent.href + '"><span class="allowedit">' + txt(S.parent.name) + '</span></a></li>' +
    '<li class="mapd-hero__crumbitem" aria-current="page"><span class="allowedit">' + txt(d.name) + '</span></li></ol>' +
    '<div class="mapd-hero__row"><div class="mapd-hero__media"><figure class="mapd-hero__imgbox ws1Img" data-name="img"><img class="mapd-hero__img" src="' + img(d.hero.img) + '" alt="' + esc(d.hero.alt) + '" width="' + d.hero.w + '" height="' + d.hero.h + '" loading="eager" fetchpriority="high"></figure></div>' +
    '<div class="mapd-hero__content"><div class="mapd-hero__tag"><i class="mapd-hero__tagicon fas fa-wifi"></i><span class="allowedit">' + txt(d.heroTag || S.heroTag) + '</span></div>' +
    '<h1 class="mapd-hero__title ws1Name allowedit">' + txt(d.name) + '</h1>' +
    '<div class="mapd-hero__price"><span class="mapd-hero__pricenew allowedit">' + d.price + '</span>' + (d.priceOld ? '<span class="mapd-hero__priceold allowedit">' + d.priceOld + '</span>' : '') + '</div>' +
    (d.promo ? '<p class="mapd-hero__promo"><span class="allowedit">' + txt(d.promo) + '</span>' + (d.promoNote ? '<span class="mapd-hero__promonote allowedit">' + txt(d.promoNote) + '</span>' : '') + '</p>' : '') +
    '<ul class="mapd-hero__list">' + (d.heroList || S.heroList).map((t, i) => '<li class="' + first(i, 'mapd-hero__item ws1adsitem') + '"><i class="mapd-hero__check fas fa-check"></i><span class="mapd-hero__itemtext allowedit">' + html(t) + '</span></li>').join('') + '</ul>' +
    '<div class="mapd-hero__cta"><div class="mapd-hero__btnbox ws1adsitem ws1NoDelete"><a class="mapd-hero__btn-quote ws1Link dnp-form-open" href="tel:' + S.phone + '" data-value="' + esc(d.cta + ' - ' + d.price) + '"><i class="mapd-hero__btnicon fas fa-shopping-cart"></i><span class="allowedit">Đăng ký mua thiết bị</span></a></div>' +
    '<div class="mapd-hero__btnbox ws1adsitem"><a class="mapd-hero__btn-call ws1Link" href="tel:' + S.phone + '"><i class="mapd-hero__btnicon fas fa-phone-alt"></i><span class="allowedit">Gọi ' + S.phoneText + '</span></a></div></div></div></div></div></div>',

  'm2-thong-so': () =>
    '<div class="mapd-spec" id="thong-so"><div class="mapd-spec__container ws1DefaultWidth"><div class="mapd-spec__head"><div class="mapd-spec__tag"><i class="mapd-spec__tagicon fas fa-list-ul"></i><span class="allowedit">Thông số kỹ thuật</span></div>' +
    '<h2 class="mapd-spec__title allowedit">' + txt(d.specTitle) + '</h2></div><div class="mapd-spec__box"><table class="mapd-spec__table"><tbody>' +
    d.specs.map((r, i) => '<tr class="' + first(i, 'mapd-spec__row ws1adsitem') + '"><th class="mapd-spec__th allowedit" scope="row">' + txt(r[0]) + '</th><td class="mapd-spec__td allowedit">' + html(r[1]) + '</td></tr>').join('') +
    '</tbody></table></div></div></div>',

  'm3-tinh-nang': () =>
    '<div class="mapd-feat"><div class="mapd-feat__container ws1DefaultWidth">' +
    d.features.map((f, i) => '<div class="' + first(i, 'mapd-feat__item ws1adsitem') + '"><div class="mapd-feat__text"><h2 class="mapd-feat__title allowedit">' + txt(f.title) + '</h2><ul class="mapd-feat__list">' +
      f.items.map(t => '<li class="mapd-feat__li"><i class="mapd-feat__check fas fa-check-circle"></i><span class="allowedit">' + html(t) + '</span></li>').join('') +
      '</ul></div><figure class="mapd-feat__imgbox ws1Img" data-name="img"><img class="mapd-feat__img" src="' + img(f.img) + '" alt="' + esc(f.alt) + '" width="' + f.w + '" height="' + f.h + '" loading="lazy"></figure></div>').join('') +
    '</div></div>',

  'm4-lien-quan': () =>
    '<div class="mapd-rel"><div class="mapd-rel__container ws1DefaultWidth"><div class="mapd-rel__quick">' +
    S.quick.map((q, i) => '<div class="' + first(i, 'mapd-rel__qbox ws1adsitem') + '"><a class="mapd-rel__qbtn ws1Link" href="' + q.href + '"><i class="mapd-rel__qicon fas ' + q.icon + '"></i><span class="allowedit">' + txt(q.text) + '</span></a></div>').join('') +
    '</div><div class="mapd-rel__head"><div class="mapd-rel__label"><span class="allowedit">Thiết bị liên quan</span></div><h2 class="mapd-rel__title allowedit">Có thể bạn quan tâm</h2></div><div class="mapd-rel__grid">' +
    d.related.map((k, i) => {
      const c = S.catalog[k];
      if (!c) throw new Error('related: unknown catalog key ' + k);
      return '<div class="' + first(i, 'mapd-rel__card ws1adsitem') + '"><a class="mapd-rel__imglink ws1Link" href="' + c.href + '" aria-label="Xem ' + esc(c.name) + '"><figure class="mapd-rel__imgbox ws1Img" data-name="img"><img class="mapd-rel__img" src="' + img(c.img) + '" alt="' + esc(c.name) + '" width="600" height="450" loading="lazy"></figure></a>' +
        '<div class="mapd-rel__body"><span class="mapd-rel__tag allowedit">' + txt(c.tag) + '</span><h3 class="mapd-rel__name allowedit">' + txt(c.name) + '</h3><p class="mapd-rel__spec allowedit">' + txt(c.spec) + '</p><p class="mapd-rel__price allowedit">' + c.price + '</p>' +
        '<a class="mapd-rel__btn ws1Link dnp-form-open" href="tel:' + S.phone + '" data-value="' + esc(c.name + ' - ' + c.price) + '"><span class="allowedit">Đăng ký thiết bị này</span></a></div></div>';
    }).join('') +
    '</div></div></div>'
};

function pyjson(v) {
  if (Array.isArray(v)) return '[' + v.map(pyjson).join(', ') + ']';
  if (v && typeof v === 'object') return '{' + Object.keys(v).map(k => JSON.stringify(k) + ': ' + pyjson(v[k])).join(', ') + '}';
  return JSON.stringify(v);
}

function head() {
  const url = SITE + '/' + d.slug;
  const plain = s => String(s);
  const product = {
    '@context': 'https://schema.org', '@type': 'Product', '@id': url + '#product', name: d.fullName,
    image: [d.hero.img].concat(d.features.map(f => f.img)).map(f => SITE + img(f)),
    description: d.description, brand: { '@type': 'Brand', name: 'FPT Telecom' }, model: d.model, category: d.category || 'Modem WiFi', url,
    offers: { '@type': 'Offer', price: d.price.replace(/\D/g, ''), priceCurrency: 'VND', availability: 'https://schema.org/InStock', itemCondition: 'https://schema.org/NewCondition', url, seller: { '@id': SITE + '/#organization' } }
  };
  const crumb = {
    '@context': 'https://schema.org', '@type': 'BreadcrumbList', '@id': url + '#breadcrumb', itemListElement: [
      { '@type': 'ListItem', position: 1, name: 'Trang chủ', item: SITE + '/' },
      { '@type': 'ListItem', position: 2, name: plain(S.parent.name), item: SITE + S.parent.href },
      { '@type': 'ListItem', position: 3, name: plain(d.name), item: url }]
  };
  const faq = {
    '@context': 'https://schema.org', '@type': 'FAQPage', '@id': url + '#faq',
    mainEntity: (d.faq || S.faq).map(q => ({ '@type': 'Question', name: q[0], acceptedAnswer: { '@type': 'Answer', text: q[1] } }))
  };
  return '<script type="application/ld+json">' + pyjson([product, crumb]) + '</script>\n<script type="application/ld+json">' + pyjson(faq) + '</script>';
}

const modDir = path.join(OUT, 'modules', d.slug);
fs.mkdirSync(modDir, { recursive: true });
fs.mkdirSync(path.join(OUT, 'head'), { recursive: true });
fs.readdirSync(TPL).filter(f => /^m\d.*\.html$/.test(f)).sort().forEach(f => {
  const key = f.replace(/\.html$/, '');
  if (!bodies[key]) throw new Error('no body builder for ' + key);
  const out = fs.readFileSync(path.join(TPL, f), 'utf8').replace('{{BODY}}', bodies[key]());
  fs.writeFileSync(path.join(modDir, key + '_copN.html'), out.endsWith('\n') ? out : out + '\n');
  console.log('wrote ' + path.relative(OUT, path.join(modDir, key + '_copN.html')) + ' ' + out.length);
});
const h = head() + '\n';
fs.writeFileSync(path.join(OUT, 'head', d.slug + '.html'), h);
console.log('wrote head/' + d.slug + '.html ' + h.length);
