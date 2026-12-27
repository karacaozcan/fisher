// Yorum/yanıt bildirimi testi (sunucu, sahte Firebase ile): node testler/test_bildirim.js
const Module = require('module'), path = require('path');
let D = {}, sent = [];
const snap = k => ({ id: k.split('/').pop(), exists: k in D, data: () => D[k] });
const db = {
  doc: k => ({ get: async () => snap(k) }),
  collection: k => { let n = 1e9; const q = {
    orderBy: () => q, limit: x => { n = x; return q; },
    get: async () => ({ docs: Object.keys(D).filter(a => a.startsWith(k + '/')).sort((a, b) => D[b].ts - D[a].ts).slice(0, n).map(snap) }) }; return q; }
};
const trig = (_, f) => f;
const fake = {
  'firebase-functions/v2/firestore': { onDocumentCreated: trig, onDocumentUpdated: trig },
  'firebase-functions/v2/scheduler': { onSchedule: trig },
  'firebase-functions/v2': { setGlobalOptions() {} },
  'firebase-admin': { initializeApp() {}, firestore: () => db, messaging: () => ({ send: async m => { sent.push([m.token, m.data.t, m.data.b, m.data.go]); } }) }
};
const load = Module._load;
Module._load = function (r) { return fake[r] || load.apply(this, arguments); };
const F = require(path.join(__dirname, '..', 'functions', 'index.js'));

let ok = true;
async function run(ad, uid, u, x, want, ek) {
  D = { 'posts/p': { uid: 'sahip' } }; sent = [];
  for (const k of ['sahip', 'ali', 'mehmet', 'balik', 'can']) D['tokens/' + k] = { t: k, lang: 'tr' };
  [['ali', 'ali_surf', 'Helal'], ['mehmet', 'mehmet', 'Güzel'], ['balik', 'mehmet balik', 'Hangi yem?'], ['sahip', 'ozcan', 'Sağ olun']]
    .forEach(([a, b, c], i) => { D['posts/p/cmts/c' + i] = { uid: a, u: b, x: c, ts: i }; });
  Object.assign(D, ek || {});
  const c = D['posts/p/cmts/yeni'] = { uid, u, x, ts: 99 };
  await F.onCmtP({ params: { pid: 'p', cid: 'yeni' }, data: { data: () => c } });
  const g = JSON.stringify(sent.map(s => s.slice(0, 3))), w = JSON.stringify(want), iyi = g === w && sent.every(s => s[3] === 'post:p');
  console.log((iyi ? '✅ ' : '❌ ') + ad + (iyi ? '' : '\n   gelen ' + g + '\n   beklenen ' + w)); ok = ok && iyi;
}
const cm = b => ['sahip', 'Gönderine yorum', b], rp = (k, b) => [k, 'Yorumuna cevap', b];
(async () => {
  await run('düz yorum yalnız gönderi sahibine', 'can', 'can', 'Süper', [cm('can: Süper')]);
  await run('yanıt yalnız o kişiye (+ sahibine yorum)', 'can', 'can', '@ali_surf sağol', [rp('ali', 'can yorumuna cevap verdi: sağol'), cm('can: @ali_surf sağol')]);
  await run('sahibinin yanıtı yalnız o kişiye', 'sahip', 'ozcan', '@ali_surf sağol', [rp('ali', 'ozcan yorumuna cevap verdi: sağol')]);
  await run('sahibine yanıt tek bildirim', 'can', 'can', '@ozcan rica ederim', [rp('sahip', 'can yorumuna cevap verdi: rica ederim')]);
  await run('boşluklu ad, büyük harf', 'sahip', 'ozcan', '@Mehmet Balik boru kurdu', [rp('balik', 'ozcan yorumuna cevap verdi: boru kurdu')]);
  await run('kısa ad uzun adla karışmıyor', 'sahip', 'ozcan', '@mehmet sağol', [rp('mehmet', 'ozcan yorumuna cevap verdi: sağol')]);
  await run('yalnız @ad', 'sahip', 'ozcan', '@mehmet', [rp('mehmet', 'ozcan yorumuna cevap verdi')]);
  await run('bilinmeyen ad düz yorum sayılır', 'can', 'can', '@yok merhaba', [cm('can: @yok merhaba')]);
  await run('kendine yanıt bildirim üretmez', 'ali', 'ali_surf', '@ali_surf ek', [cm('ali_surf: @ali_surf ek')]);
  await run('engelli kişiye gitmez', 'sahip', 'ozcan', '@ali_surf sağol', [], { 'blocks/ali_sahip': {} });
  await run('İngilizce metin', 'sahip', 'ozcan', '@ali_surf thanks', [['ali', 'Reply to your comment', 'ozcan replied to your comment: thanks']], { 'tokens/ali': { t: 'ali', lang: 'en' } });
  console.log('SONUC', ok); process.exit(ok ? 0 : 1);
})();
