// Yorum/yanıt ve hikaye bildirimi testi (sunucu, sahte Firebase ile): node testler/test_bildirim.js
const Module = require('module'), path = require('path');
let D = {}, sent = [];
const snap = k => ({ id: k.split('/').pop(), exists: k in D, data: () => D[k] });
const db = {
  doc: k => ({ path: k, get: async () => snap(k), set: async v => { D[k] = v; }, delete: async () => { delete D[k]; } }),
  collection: k => { let n = 1e9, W = () => true; const q = {
    orderBy: () => q, where: (f, _, v) => { W = x => +x[f].toMillis() <= +v; return q; }, limit: x => { n = x; return q; },
    get: async () => ({ docs: Object.keys(D).filter(a => a.startsWith(k + '/') && !a.slice(k.length + 1).includes('/') && W(D[a])).sort((a, b) => D[b].ts - D[a].ts).slice(0, n).map(a => Object.assign(snap(a), { ref: { path: a } })) }) }; return q; },
  batch: () => { const L = []; return { delete: r => L.push(r.path), commit: async () => L.forEach(k => delete D[k]) }; }
};
const trig = (_, f) => f;
const fake = {
  'firebase-functions/v2/firestore': { onDocumentCreated: trig, onDocumentUpdated: trig, onDocumentDeleted: trig },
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
  /* hikayeler */
  const st = (ad, kosul) => { console.log((kosul ? '✅ ' : '❌ ') + ad + (kosul ? '' : ' ' + JSON.stringify([sent, D['msgs/st_r1']]))); ok = ok && !!kosul; };
  const at = ms => ({ toMillis: () => Date.now() + ms });
  const hik = o => { D = { 'stories/s': Object.assign({ uid: 'ali', ex: at(36e5), rd: ['can'], rp: true, nt: true, ph: 'foto' }, o), 'pub/can': { uname: 'can_x', name: 'Can' }, 'pub/ali': { uname: 'ali_x', name: 'Ali' }, 'tokens/ali': { t: 'ali', lang: 'tr' } }; sent = []; };
  const yanit = async (uid, x) => { const r = D['stories/s/r/r1'] = { uid, x, ts: 1 }; await F.onStReply({ params: { sid: 's', rid: 'r1' }, data: { data: () => r, ref: db.doc('stories/s/r/r1') } });
    const m = D['msgs/st_r1']; if (m) await F.onMsg({ data: { data: () => m } }); return m; };
  const begen = () => F.onStLike({ params: { sid: 's', uid: 'can' } });
  hik(); await begen(); st('hikaye beğenisi sahibine', JSON.stringify(sent) === JSON.stringify([['ali', 'Hikayen beğenildi', 'can_x hikayeni beğendi', 'st']]));
  hik({ nt: false }); await begen(); st('bildirim kapalıysa beğeni gelmez', !sent.length);
  hik(); let m = await yanit('can', 'Harika'); st('yanıt mesaj olur ve bildirilir', m && m.t === 'ali' && m.f === 'can' && m.p === 'ali_can' && !D['stories/s/r/r1'] && JSON.stringify(sent) === JSON.stringify([['ali', 'can_x', 'hikayene yanıt verdi: Harika', 'msg:can']]));
  hik({ nt: false }); m = await yanit('can', 'Harika'); st('bildirim kapalıysa yanıt sessiz düşer', m && !sent.length);
  for (const [ad, o, u] of [['yanıt kapalı', { rp: false }, 'can'], ['süresi dolmuş', { ex: at(-1000) }, 'can'], ['göremeyen kişi', {}, 'deniz']]) { hik(o); m = await yanit(u, 'x'); st(ad + ': mesaj oluşmaz', !m && !sent.length && !D['stories/s/r/r1']); }
  hik(); D['blocks/ali_can'] = {}; m = await yanit('can', 'x'); st('engelli: mesaj oluşmaz', !m && !sent.length);
  hik(); D['stories/eski'] = { uid: 'ali', ex: at(-1000) }; await F.stClean(); st('saatlik temizlik yalnız süresi dolanı siler', !D['stories/eski'] && D['stories/s']);
  console.log('SONUC', ok); process.exit(ok ? 0 : 1);
})();
