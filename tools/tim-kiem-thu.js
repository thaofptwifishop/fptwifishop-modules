// node -e "require('./tools/tim-kiem-thu.js')('doi pass wifi')" – what /tim-kiem shows for these words (called by tools/tim_kiem.py thu)
const fs = require('fs'), path = require('path'), R = path.join(__dirname, '..');
let src = fs.readFileSync(path.join(R, 'templates/tim-kiem/tim-kiem.js'), 'utf8');
src = src.replace(/window\.tksSearch = \{/, 'globalThis.TK = { load: load, ').replace(/if \(window\.tksSearch[^\n]*\n/, '').replace(/\n  if \(document\.readyState[^\n]*\n/, '\n');
module.exports = async function (q) {
  globalThis.fetch = async () => ({ ok: true, json: async () => JSON.parse(fs.readFileSync(path.join(R, 'data/tim-kiem.json'), 'utf8')) });
  (0, eval)(src);
  const g = TK.find(await TK.load(), q) || [];
  console.log('"' + q + '": ' + g.reduce((s, x) => s + x.rows.length, 0) + ' ket qua');
  g.forEach(x => { console.log('  ' + x.name + ' (' + x.rows.length + ')'); x.rows.slice(0, 4).forEach(r => console.log('     ' + r.name.slice(0, 74) + '  ' + r.url.slice(0, 60))); });
};
