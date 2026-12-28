// Yorum/yanıt ve hikaye bildirimi testi (sunucu, sahte Firebase ile): node testler/test_bildirim.js
const Module = require('module'), path = require('path');
let D = {}, sent = [];
const snap = k => ({ id: k.split('/').pop(), exists: k in D, data: () => D[k] });
const db = {
  doc: k => ({ path: k, get: async () => snap(k), set: async v => { D[k] = v; }, delete: async () => { delete D[k]; },
    create: async v => { if (k in D) throw { code: 6 }; D[k] = v; }, update: async v => { if (!(k in D)) throw { code: 5 }; Object.assign(D[k], v); } }),
  recursiveDelete: async r => { Object.keys(D).forEach(a => { if (a.startsWith(r.path + '/')) delete D[a]; }); },
  collection: (k, W = []) => { let n = 1e9; const al = (x, f) => f.split('.').reduce((o, i) => o && o[i], x); const q = {
    orderBy: () => q, where: (f, o, v) => db.collection(k, [...W, o === '<=' ? x => al(x, f) && +(al(x, f).toMillis ? al(x, f).toMillis() : al(x, f)) <= +v : x => al(x, f) === v]), limit: x => { n = x; return q; },
    count: () => ({ get: async () => ({ data: () => ({ count: q.L().length }) }) }),
    L: () => Object.keys(D).filter(a => a.startsWith(k + '/') && !a.slice(k.length + 1).includes('/') && W.every(w => w(D[a]))),
    get: async () => ({ docs: q.L().sort((a, b) => D[b].ts - D[a].ts).slice(0, n).map(a => Object.assign(snap(a), { ref: { path: a } })) }) }; return q; },
  batch: () => { const L = []; return { delete: r => L.push(r.path), commit: async () => L.forEach(k => delete D[k]) }; }
};
const trig = (_, f) => f;
const fake = {
  'firebase-functions/v2/firestore': { onDocumentCreated: trig, onDocumentUpdated: trig, onDocumentDeleted: trig },
  'firebase-functions/v2/scheduler': { onSchedule: trig },
  'firebase-functions/v2': { setGlobalOptions() {} },
  'firebase-admin': { initializeApp() {}, storage: () => ({ bucket: () => ({ file: () => ({ delete: async () => {} }) }) }), firestore: Object.assign(() => db, { FieldValue: { serverTimestamp: () => Date.now(), delete: () => null } }), messaging: () => ({ send: async m => { sent.push([m.token, m.data.t, m.data.b, m.data.go]); } }) }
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
  const g = JSON.stringify(sent.map(s => s.slice(0, 3))), w = JSON.stringify(want), iyi = g === w && sent.every(s => s[3] === 'cmt:p');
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
  /* v88: etiket, istek, karşılıklı takip, Hikayene ekle */
  const tk = (...L) => L.forEach(k => { D['tokens/' + k] = { t: k, lang: 'tr' }; D['pub/' + k] = { uname: k + '_x', name: k.toUpperCase() }; });
  D = {}; sent = []; tk('ali', 'can', 'eng'); D['blocks/eng_ali'] = {};
  await F.onPostNewP({ params: { pid: 'p1' }, data: { data: () => ({ uid: 'ali', u: 'ali_x', ph: 'foto', tg: ['can', 'ali', 'eng', 'can'] }) } });
  st('gönderide etiket: tek bildirim, engelliye ve kendine yok', JSON.stringify(sent) === JSON.stringify([['can', 'Bir gönderide etiketlendin', 'ali_x seni bir gönderide etiketledi', 'post:p1']]) && D['ntf/tp_p1_can'].t === 'can' && D['ntf/tp_p1_can'].im === 'foto' && !D['ntf/tp_p1_eng']);
  sent = []; await F.onStNew({ params: { sid: 's1' }, data: { data: () => ({ uid: 'ali', u: 'ali_x', fr: false, rd: ['can'], ph: 'f', tg: ['can', 'eng'] }) } });
  st('hikayede etiket bildirimi', sent.length === 1 && sent[0][3] === 'sto:s1' && D['ntf/ts_s1_can'].fr === false);
  await F.onCmtP({ params: { pid: 'p1', cid: 'y' }, data: { data: () => ({ uid: 'can', u: 'can_x', x: 'Güzel' }) } }).catch(() => {});
  D['posts/p1'] = { uid: 'ali', ph: 'foto' }; D['posts/p1/cmts/a'] = { uid: 'can', u: 'can_x', x: 'selam', ts: 1 };
  await F.onCmtP({ params: { pid: 'p1', cid: 'y2' }, data: { data: () => ({ uid: 'ali', u: 'ali_x', x: '@can_x sağol' }) } });
  st('yoruma yanıt Bildirimler listesine yazılıyor', D['ntf/rp_y2'] && D['ntf/rp_y2'].t === 'can' && D['ntf/rp_y2'].x === 'sağol' && D['ntf/rp_y2'].pid === 'p1');
  const msj = async (m, ek) => { D = {}; sent = []; tk('ali', 'can'); Object.assign(D, ek || {}); D['msgs/m'] = { ts: 1, ...m }; await F.onMsg({ data: { data: () => D['msgs/m'] } }); return sent[0] && sent[0][1]; };
  const M0 = { f: 'can', t: 'ali', p: 'ali_can', x: 'selam' };
  st('tanımadığından mesaj: istek bildirimi', await msj(M0) === 'Yeni mesaj isteği');
  st('arkadaştan mesaj: doğrudan', await msj(M0, { 'freq/ali_can': { st: 'a' } }) === 'can_x');
  st('takip ettiğinden mesaj: doğrudan', await msj(M0, { 'follows/ali_can': {} }) === 'can_x');
  st('kabul edilmiş istek: doğrudan', await msj(M0, { 'prefs/ali': { acp: ['can'] } }) === 'can_x');
  st('önce kendisi yazdıysa: doğrudan', await msj(M0, { 'msgs/o': { f: 'ali', t: 'can', p: 'ali_can', ts: 0 } }) === 'can_x');
  await msj({ ...M0, x: '', k: 'mera', nm: 'Koy' }, { 'freq/ali_can': { st: 'a' } }); st('mera mesajında gönderenin adı', sent[0][1] === 'can_x' && sent[0][2] === 'Mera paylaştı');
  D = {}; sent = []; tk('ali', 'can');
  await F.onFreqAcc({ params: { id: 'ali_can' }, data: { before: { data: () => ({ st: 'p' }) }, after: { data: () => ({ f: 'ali', t: 'can', fu: 'ali_x', tu: 'can_x', st: 'a' }) } } });
  st('arkadaş olunca karşılıklı takip', D['follows/ali_can'] && D['follows/can_ali'] && D['follows/can_ali'].tu === 'ali_x');
  sent = []; await F.onFollow({ params: { id: 'can_ali' }, data: { data: () => D['follows/can_ali'] } }); st('otomatik takip bildirim üretmez, sayılar yazılır', !sent.length && D['pub/ali'].fi === 1 && D['pub/ali'].fo === 1);
  D['stories/x'] = { uid: 'can', sh: { k: 'p', id: 'p9' } }; D['stories/y'] = { uid: 'can' }; D['ntf/tp_p9_can'] = { pid: 'p9' };
  await F.onPostDelP({ params: { pid: 'p9' } }); st('gönderi silinince ondan paylaşılan hikaye de silinir', !D['stories/x'] && D['stories/y'] && !D['ntf/tp_p9_can']);
  D['stories/x'] = { uid: 'can', sh: { k: 's', id: 's9' } }; await F.onStDel({ params: { sid: 's9' }, data: { data: () => ({ uid: 'ali', ex: at(-5) }) } }); const kald = !!D['stories/x'];
  await F.onStDel({ params: { sid: 's9' }, data: { data: () => ({ uid: 'ali', ex: at(36e5) }) } }); st('hikaye elle silinince paylaşılan da silinir, süresi dolunca kalır', kald && !D['stories/x']);
  console.log('SONUC', ok); process.exit(ok ? 0 : 1);
})();
