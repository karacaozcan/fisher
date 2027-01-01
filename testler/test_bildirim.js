// Yorum/yanıt ve hikaye bildirimi testi (sunucu, sahte Firebase ile): node testler/test_bildirim.js
const Module = require('module'), path = require('path');
let D = {}, sent = [], MAIL = {}, USR = {}, FILES = {}, FT = [], FR = () => ({ ok: true, status: 200, headers: { get: () => 'image/jpeg' }, arrayBuffer: async () => new ArrayBuffer(900) });
global.fetch = async u => { FT.push(u); return FR(u); };
const snap = k => ({ id: k.split('/').pop(), exists: k in D, data: () => D[k] });
const db = {
  doc: k => ({ path: k, get: async () => snap(k), set: async v => { D[k] = v; }, delete: async () => { delete D[k]; },
    create: async v => { if (k in D) throw { code: 6 }; D[k] = v; }, update: async v => { if (!(k in D)) throw { code: 5 }; Object.assign(D[k], v); } }),
  runTransaction: async f => f({ get: r => r.get(), set: (r, v) => { D[r.path] = v; }, update: (r, v) => { Object.assign(D[r.path], v); } }),
  recursiveDelete: async r => { Object.keys(D).forEach(a => { if (a.startsWith(r.path + '/')) delete D[a]; }); },
  collection: (k, W = []) => { let n = 1e9; const al = (x, f) => f.split('.').reduce((o, i) => o && o[i], x); const q = {
    orderBy: () => q, where: (f, o, v) => db.collection(k, [...W, o === '<' ? x => al(x, f) < v : o === '<=' ? x => al(x, f) && +(al(x, f).toMillis ? al(x, f).toMillis() : al(x, f)) <= +v : x => al(x, f) === v]), limit: x => { n = x; return q; },
    count: () => ({ get: async () => ({ data: () => ({ count: q.L().length }) }) }),
    L: () => Object.keys(D).filter(a => a.startsWith(k + '/') && !a.slice(k.length + 1).includes('/') && W.every(w => w(D[a]))),
    get: async () => ({ docs: q.L().sort((a, b) => D[b].ts - D[a].ts).slice(0, n).map(a => Object.assign(snap(a), { ref: { path: a } })) }) }; return q; },
  batch: () => { const L = []; return { delete: r => L.push(r.path), commit: async () => L.forEach(k => delete D[k]) }; }
};
const trig = (_, f) => f;
const fake = {
  'firebase-functions/v2/firestore': { onDocumentCreated: trig, onDocumentUpdated: trig, onDocumentDeleted: trig },
  'firebase-functions/v2/scheduler': { onSchedule: trig },
  'firebase-functions/v2/https': { onCall: (o, f) => f, HttpsError: class extends Error { constructor(c, m) { super(m); this.code = c; } } },
  'firebase-functions/v2': { setGlobalOptions() {} },
  'firebase-admin': { initializeApp() {}, auth: () => ({ getUser: async k => { const u = USR[k]; if (!u) throw { code: 'auth/user-not-found' }; return u; }, getUserByEmail: async e => { const u = MAIL[e]; if (!u) throw { code: 'auth/user-not-found' }; return u; } }), storage: () => ({ bucket: () => ({ getFiles: async o => [Object.keys(FILES).filter(k => k.startsWith(o.prefix)).map(k => ({ name: k, delete: async () => { delete FILES[k]; } }))], file: k => ({ delete: async () => {}, save: async (b, o) => { FILES[k] = o; } }) }) }), firestore: Object.assign(() => db, { FieldValue: { serverTimestamp: () => Date.now(), delete: () => null } }), messaging: () => ({ send: async m => { sent.push([m.token, m.data.t, m.data.b, m.data.go]); } }) }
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
/* --- v97: "Haber ver" --- */
async function haber(st) {
  const fs = require('fs'), A = fs.readFileSync(path.join(__dirname, '..', 'deneme', 'index.html'), 'utf8'), B = fs.readFileSync(path.join(__dirname, '..', 'functions', 'score.js'), 'utf8');
  const al = (x, n) => { const i = x.search(new RegExp('(async )?function ' + n + '\\(')); if (i < 0) return n + '?'; let d = 0, j = x.indexOf('{', x.indexOf(')', i)); do { d += x[j] === '{' ? 1 : x[j] === '}' ? -1 : 0; j++; } while (d); return x.slice(i, j); };
  for (const n of ['coastInfo', 'curEst', 'lakeFetch', 'lakeWave', 'WV', 'solunar', 'hourScore']) st('puan kodu uygulamadakiyle aynı: ' + n, al(A, n).length > 40 && al(A, n) === al(B, n));
  const sun = x => x.slice(x.indexOf('(c) 2011-2015'), x.indexOf('window.SunCalc = SunCalc')); st('güneş ve ay kodu aynı', sun(A).length > 5000 && sun(A) === sun(B));

  /* eşleşme sınırları: her ölçü tek başına bozunca eşleşmemeli */
  const M0 = F.hbMatch, e0 = { sc: 80, cx: { hr: 7.6, ws: 14, wh: .6, sst: 18, p: 1013, dp: -1, ph: .25 } }, w0 = { hr: 7, ws: 14, wh: .6, sst: 18, ta: 20, p: 1013, dp: -1, ph: .25, sc: 80, sea: true }, W = o => M0(e0, { ...w0, ...o });
  st('aynı şartlar eşleşir', W({})); st('ilk dördün = son dördün', W({ ph: .75 }));
  for (const [ad, k, iyi, kotu] of [['rüzgâr 3', 'ws', [11, 17], [10.9, 17.1]], ['dalga 20 cm', 'wh', [.4, .8], [.39, .81]], ['su 2', 'sst', [16, 20], [15.9, 20.1]], ['basınç 2', 'p', [1011, 1015], [1010.9, 1015.1]], ['gidiş yönü', 'dp', [-.5, -5], [-.4, .5]], ['ay 3 gün', 'ph', [.25 + 2.9 / 29.53, .25 - 2.9 / 29.53], [.25 + 3.1 / 29.53, .25 - 3.1 / 29.53]], ['saat 1', 'hr', [6, 8], [5, 9]], ['puan 10', 'sc', [70, 90], [69, 91]]])
    st('sınır: ' + ad, iyi.every(v => W({ [k]: v })) && !kotu.some(v => W({ [k]: v })) && !W({ [k]: null }));
  st('deniz avı tatlı suyla eşleşmez', !W({ sea: false })); const e1 = { sc: 60, cx: { hr: 0, ws: 5, ta: 20, p: 1013, dp: 0, ph: .02 } }, w1 = { hr: 23, ws: 5, ta: 21, p: 1013, dp: .1, ph: .98, sc: 60, sea: false };
  st('tatlı suda hava sıcaklığı, gece yarısını aşan saat', M0(e1, w1) && !M0(e1, { ...w1, ta: 22.1 }) && !M0(e1, { ...w1, sea: true, sst: 18, wh: .5 })); st('sıfır dalga da ölçüdür', !M0({ ...e0, cx: { ...e0.cx, wh: 0 } }, { ...w0, wh: .3 }));

  /* gece kuralı */
  const TZ = 'Europe/Istanbul', yer = (g, s, d = 0) => Date.UTC(2026, 10, g, s - 3, d), gd = (g, s, d) => { const x = new Date(F.hbDue(yer(g, s, d), TZ) + 3 * 36e5); return x.getUTCDate() + ' ' + x.toISOString().slice(11, 16); };
  st('gece kuralı', gd(12, 22, 59) === '12 22:59' && gd(12, 23) === '12 21:00' && gd(13, 2) === '12 21:00' && gd(13, 7, 29) === '12 21:00' && gd(13, 7, 30) === '13 07:30');

  /* sahte hava: rüzgâr yalnız G günü 06-09 arasında avdaki gibi, öteki saatlerde sert */
  const SC = require(path.join(__dirname, '..', 'functions', 'score.js')), G = 13; let NOW = 0, WS = () => 14, KES = false, BOZ = false, GOL = [];
  global.fetch = async u => {
    FT.push(u); if (BOZ && (u.includes('forecast?') || u.includes('marine?')) && new URL(u).searchParams.get('longitude').includes('31.6')) return { ok: false, status: 400 }; if (KES) return { ok: false, status: 429 }; const q = new URL(u), la = q.searchParams.get('latitude').split(','), n = la.length, ok = v => ({ ok: true, status: 200, json: async () => v });
    if (u.includes('/elevation')) return ok({ elevation: la.map((_, i) => i % 48 < 24 ? 12 : 0) });
    if (u.includes('flood')) return ok(la.map(() => ({ daily: { time: [], river_discharge: [] } })));
    const l0 = Math.floor((NOW + 3 * 36e5) / 864e5) * 864e5 - 864e5, T = [...Array(96)].map((_, i) => new Date(l0 + i * 36e5).toISOString().slice(0, 16)), V = f => T.map(t => f(+t.slice(8, 10), +t.slice(11, 13), t));
    const one = i => u.includes('marine') ? { hourly: { time: T, wave_height: V(() => GOL[i] ? null : .5), wave_direction: V(() => 180), sea_surface_temperature: V(() => GOL[i] ? null : 18), ocean_current_velocity: V(() => GOL[i] ? null : .5), ocean_current_direction: V(() => 90) } }
      : { utc_offset_seconds: 10800, hourly: { time: T, pressure_msl: V((g, s) => 1030 - ((g * 24 + s) % 48) * .4), wind_speed_10m: V((g, s) => g === G && s >= 6 && s < 9 ? WS(i) : 27), wind_direction_10m: V(() => 200), temperature_2m: V(() => 18), cloud_cover: V(() => 20) } };
    return ok(n > 1 ? la.map((_, i) => one(i)) : one(0));
  };
  /* avın şartları: sahte havanın G günü 07:00'deki değerleri, puanı aynı kodla */
  const mera = (id, la, nm, o) => ({ ['users/me/meras/' + id]: { id, lat: la, lon: 30.6, nm, ...o } });
  const kur = (L, ek) => { D = { 'tokens/me': { t: 'me', lang: 'tr' }, 'hab/me': { pr: true, pu: 0, tz: TZ, lang: 'tr', up: 1, L }, ...mera('m1', 36.85, 'Mendirek ucu'), ...ek }; sent = []; FT = []; KES = false; GOL = []; WS = () => 14; };
  const ge = async (a, b) => { const R = []; for (let t = a + 8 * 6e4; t <= b; t += 36e5) { NOW = t; const n = sent.length; await F.habRun(t); sent.slice(n).forEach(x => R.push([new Date(t + 3 * 36e5).getUTCDate() + ' ' + new Date(t + 3 * 36e5).toISOString().slice(11, 16), ...x])); } return R; };
  kur({}); NOW = yer(12, 12); D['hab/me'].L = { x: { f: 'Minekop', l: 50, u: 'cem', at: yer(1, 12), sc: 1, cx: { hr: 7.4 } } }; let P0;
  { const real = SC.hourScore; SC.hourScore = (d, X, la, lo) => { const r = real(d, X, la, lo); if (d.getDate() === G && d.getHours() === 7) P0 = { r, ph: SC.solunar(d, la, lo).ill.phase }; return r; }; await F.habRun(NOW); SC.hourScore = real; }
  st('puan hesaplanıyor', P0 && P0.r.score > 5 && P0.r.dp < -1); const av = o => ({ f: 'Minekop', l: 50, u: 'cemaydin', at: yer(9, 12), sc: P0.r.score, cx: { hr: 7.4, p: P0.r.o.p, dp: P0.r.dp, ws: 14, wh: .5, sst: 18, ph: P0.ph }, ...o });
  kur({ x: av() }); let R = await ge(yer(10, 0), yer(14, 12));
  st('iki bildirim: bir gün önce (gece kuralıyla 21:00) ve 12 saat önce ' + JSON.stringify(R), R.length === 2 && R[0][0] === '11 21:08' && R[1][0] === '12 18:08' && R[0][3] === 'Mendirek ucu: cuma 06:00–09:00 benzer şartlar bekleniyor' && R[1][3] === 'Mendirek ucu: yarın 06:00–09:00 benzer şartlar bekleniyor' && R[1][2] === 'Benzer şartlar' && R[1][4] === 'hb:m1:' + yer(13, 6));
  const hv = FT.filter(u => u.includes('/v1/forecast')).length; st('hava saat başı değil, gerektikçe istenir ' + hv, hv > 4 && hv <= 34); st('kıyı yönü bir kez sorulur', FT.filter(u => u.includes('elevation')).length === 1); st('saat geçince işaret kalkar', !D['hab/me'].R.L.length);
  kur({ x: av() }); await ge(yer(12, 18), yer(12, 19)); let w = D['hab/me'].R.L[0]; st('sonuç kaydı karşılaştırmaya yetiyor', w && w.e === 'x' && w.m === 'm1' && w.a === yer(13, 6) && w.b === yer(13, 9) && w.off === 10800 && w.ws === 14 && w.wh === .5 && w.sst === 18 && w.sc === P0.r.score && w.dp < -1 && w.nm === 'Mendirek ucu'); st('geç bulunan tek bildirim', sent.length === 1);
  kur({ x: av() }); R = await ge(yer(11, 12), yer(12, 10)); WS = () => 25; R.push(...await ge(yer(12, 11), yer(13, 12))); st('şartlar bozulursa ikincisi gitmez, işaret kalkar', R.length === 1 && !D['hab/me'].R.L.length);
  kur({ x: av() }, mera('m2', 36.95, 'Kayalık')); R = await ge(yer(11, 12), yer(13, 12)); st('iki merada tek bildirim ' + JSON.stringify(R.map(x => x.slice(3))), R.length === 2 && R[1][3] === 'Yarın 2 meranda benzer şartlar var' && R[1][4] === 'hb'); st('meralar tek istekte', FT.filter(u => u.includes('/v1/forecast')).every(u => new URL(u).searchParams.get('latitude').split(',').length === 2));
  kur({ x: av(), y: av({ f: 'Levrek' }) }); R = await ge(yer(11, 12), yer(13, 12)); st('iki av aynı saatte: tek bildirim', R.length === 2 && R[1][4].startsWith('hb:m1:'));
  kur({ x: av() }, { ...mera('m1', 36.85, 'x', { del: true }) }); st('silinen meraya bakılmaz', !(await ge(yer(11, 12), yer(13, 12))).length);
  kur({ x: av() }); D['hab/me'].pr = false; st('Pro değilse durur', !(await ge(yer(11, 12), yer(13, 12))).length && !FT.length); D['hab/me'].pr = true; st('yeniden Pro olunca sürer', D['hab/me'].L.x && !(D['hab/me'].R || {}).L);
  kur({ x: av() }); D['hab/me'].pu = yer(11, 0); st('süresi geçmiş Pro durur', !(await ge(yer(11, 12), yer(13, 12))).length);
  kur({ x: av() }); GOL = [1]; st('deniz avı gölde eşleşmez', !(await ge(yer(11, 12), yer(13, 12))).length);
  kur({ x: av() }); KES = true; await ge(yer(11, 12), yer(12, 20)); KES = false; R = await ge(yer(12, 21), yer(13, 12)); st('hava alınamadıysa sonraki saat yeniden bakılır ' + JSON.stringify(R.map(x => x[0])), R.length === 1 && R[0][0] === '12 21:08');
  kur({ x: av({ at: yer(12, 23, 30) }) }); R = await ge(yer(13, 0), yer(13, 5)); st('gece eklenen: işaret var, gece bildirim yok', !R.length && D['hab/me'].R.L.length === 1);
  D['hab/me'].lang = 'en'; kur({ x: av() }); D['hab/me'].lang = 'en'; await ge(yer(12, 18), yer(12, 19)); st('İngilizce', sent[0][1] === 'Similar conditions' && sent[0][2] === 'Mendirek ucu: similar conditions expected tomorrow 06:00–09:00');
  /* aynı yer iki kullanıcıda bir kez istenir */
  kur({ x: av() }, { 'hab/iki': { pr: true, pu: 0, tz: TZ, lang: 'tr', up: 1, L: { x: av() } }, 'tokens/iki': { t: 'iki', lang: 'tr' }, 'users/iki/meras/z': { lat: 36.85, lon: 30.6, nm: 'Aynı yer' } }); await ge(yer(12, 18), yer(12, 19)); st('aynı yer bir kez istenir, ikisine de gider', sent.length === 2 && FT.filter(u => u.includes('/v1/forecast')).length === 1 && new URL(FT.find(u => u.includes('/v1/forecast'))).searchParams.get('latitude') === '36.85');
  kur({ x: av() }, { 'users/me/meras/b': { lat: 36, lon: 31.6, nm: 'Bozuk' } }); BOZ = true; await ge(yer(12, 18), yer(12, 19)); BOZ = false; st('bozuk yer ötekileri durdurmaz', sent.length === 1 && sent[0][3].startsWith('hb:m1:'));
  { kur({ x: av() }); const f0 = global.fetch; global.fetch = u => { delete D['hab/me']; return f0(u); }; NOW = yer(12, 18, 8); await F.habRun(NOW); global.fetch = f0; st('iş sürerken silinen hesaba kayıt ve bildirim yok', !D['habs/me'] && !D['hab/me'] && !sent.length); }
  /* 60 gün */
  WS = () => 25; kur({ x: av({ at: yer(12, 12) - 60 * 864e5 }), y: av() }); WS = () => 25; R = await ge(yer(12, 0), yer(12, 20)); st('60 günde oluşmayan kapanır ve haber verilir ' + JSON.stringify(R), R.length === 1 && R[0][0] === '12 12:08' && R[0][2] === 'Takip süresi doldu' && R[0][3] === 'cemaydin, Minekop avındaki şartlar 60 günde oluşmadı' && !D['hab/me'].L.x && D['hab/me'].L.y && D['hab/me'].R.x[0].f === 'Minekop');
  kur({ x: av({ at: yer(13, 12) - 60 * 864e5 }) }); R = await ge(yer(11, 12), yer(14, 12)); st('oluşmuş olan sessizce kapanır', R.length === 2 && !Object.keys(D['hab/me'].L).length && !D['hab/me'].R.x.length);
  D['users/me'] = {}; delete D['users/me']; await F.onUserDel({ params: { uid: 'me' } }); st('hesap silinince takip kayıtları da silinir', !D['hab/me'] && !D['habs/me']);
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
  st('gönderide etiket: tek bildirim, engelliye ve kendine yok', JSON.stringify(sent) === JSON.stringify([['can', 'Bir gönderide etiketlendin', 'ali_x seni bir gönderide etiketledi', 'post:p1']]) && D['ntf/tp_posts_p1_can'].t === 'can' && D['ntf/tp_posts_p1_can'].im === 'foto' && !D['ntf/tp_p1_eng']);
  sent = []; await F.onStNew({ params: { sid: 's1' }, data: { data: () => ({ uid: 'ali', u: 'ali_x', fr: false, rd: ['can'], ph: 'f', tg: ['can', 'eng'] }) } });
  st('hikayede etiket bildirimi', sent.length === 1 && sent[0][3] === 'sto:s1' && D['ntf/ts_s1_can'].fr === false);
  await F.onCmtP({ params: { pid: 'p1', cid: 'y' }, data: { data: () => ({ uid: 'can', u: 'can_x', x: 'Güzel' }) } }).catch(() => {});
  D['posts/p1'] = { uid: 'ali', ph: 'foto' }; D['posts/p1/cmts/a'] = { uid: 'can', u: 'can_x', x: 'selam', ts: 1 };
  await F.onCmtP({ params: { pid: 'p1', cid: 'y2' }, data: { data: () => ({ uid: 'ali', u: 'ali_x', x: '@can_x sağol' }) } });
  st('yoruma yanıt Bildirimler listesine yazılıyor', D['ntf/rp_posts_p1_y2'] && D['ntf/rp_posts_p1_y2'].t === 'can' && D['ntf/rp_posts_p1_y2'].x === 'sağol' && D['ntf/rp_posts_p1_y2'].pid === 'p1');
  const msj = async (m, ek) => { D = {}; sent = []; tk('ali', 'can'); Object.assign(D, ek || {}); D['msgs/m'] = { ts: 1, ...m }; await F.onMsg({ data: { data: () => D['msgs/m'] } }); return sent[0] && sent[0][1]; };
  const M0 = { f: 'can', t: 'ali', p: 'ali_can', x: 'selam' };
  st('tanımadığından mesaj: istek bildirimi', await msj(M0) === 'Yeni mesaj isteği');
  st('arkadaştan mesaj: doğrudan', await msj(M0, { 'freq/ali_can': { st: 'a' } }) === 'can_x');
  st('takip ettiğinden mesaj: doğrudan', await msj(M0, { 'follows/ali_can': {} }) === 'can_x');
  st('kabul edilmiş istek: doğrudan', await msj(M0, { 'prefs/ali': { acp: ['can'] } }) === 'can_x');
  st('önce kendisi yazdıysa: doğrudan', await msj(M0, { 'msgs/o': { f: 'ali', t: 'can', p: 'ali_can', ts: 0 } }) === 'can_x');
  await msj({ ...M0, x: '', k: 'mera', nm: 'Koy' }, { 'freq/ali_can': { st: 'a' } }); st('mera mesajında gönderenin adı', sent[0][1] === 'can_x' && sent[0][2] === 'Mera paylaştı');
  await msj(M0, { 'freq/ali_can': { st: 'a' } }); st('v98: düz mesajın bildiriminde yazının kendisi (p dolu)', sent[0][1] === 'can_x' && sent[0][2] === 'selam');
  await msj({ ...M0, k: 'st', x: 'güzel av' }, { 'freq/ali_can': { st: 'a' } }); st('v98: hikaye yanıtı bozulmadı', /güzel av/.test(sent[0][2]));
  D = {}; sent = []; tk('ali', 'can');
  await F.onFreqAcc({ params: { id: 'ali_can' }, data: { before: { data: () => ({ st: 'p' }) }, after: { data: () => ({ f: 'ali', t: 'can', fu: 'ali_x', tu: 'can_x', st: 'a' }) } } });
  st('arkadaş olunca karşılıklı takip', D['follows/ali_can'] && D['follows/can_ali'] && D['follows/can_ali'].tu === 'ali_x');
  sent = []; await F.onFollow({ params: { id: 'can_ali' }, data: { data: () => D['follows/can_ali'] } }); st('otomatik takip bildirim üretmez, sayılar yazılır', !sent.length && D['pub/ali'].fi === 1 && D['pub/ali'].fo === 1);
  D['stories/x'] = { uid: 'can', sh: { k: 'p', id: 'p9' } }; D['stories/y'] = { uid: 'can' }; D['ntf/tp_p9_can'] = { pid: 'p9', col: 'posts' };
  await F.onPostDelP({ params: { pid: 'p9' } }); st('gönderi silinince ondan paylaşılan hikaye de silinir', !D['stories/x'] && D['stories/y'] && !D['ntf/tp_p9_can']);
  D['stories/x'] = { uid: 'can', sh: { k: 's', id: 's9' } }; await F.onStDel({ params: { sid: 's9' }, data: { data: () => ({ uid: 'ali', ex: at(-5) }) } }); const kald = !!D['stories/x'];
  await F.onStDel({ params: { sid: 's9' }, data: { data: () => ({ uid: 'ali', ex: at(36e5) }) } }); st('hikaye elle silinince paylaşılan da silinir, süresi dolunca kalır', kald && !D['stories/x']);
  /* v89: Bildirimler listesine düşen her şey ntf kaydıdır */
  const nt = id => D['ntf/' + id];
  await msj(M0, { 'freq/ali_can': { st: 'a' } }); st('mesaj kaydı kişi başına tek satır', nt('ms_can_ali').k === 'ms' && nt('ms_can_ali').t === 'ali' && nt('ms_can_ali').n === 'CAN' && !('x' in nt('ms_can_ali')));
  await msj({ ...M0, q: 1 }); st('telefon bildirimi kapalı mesaj da listeye düşer', !sent.length && nt('ms_can_ali'));
  D = {}; sent = []; await F.onMsg({ data: { data: () => ({ ...M0, ts: 1 }) } }); st('jetonu olmayana da kayıt yazılır', !sent.length && nt('ms_can_ali'));
  await msj(M0, { 'blocks/ali_can': {} }); st('engelli kişiden kayıt yok', !nt('ms_can_ali'));
  D = {}; tk('ali', 'can'); const fr = { f: 'can', t: 'ali', fu: 'can_x', tu: 'ali_x', st: 'p' };
  await F.onFreqNew({ params: { id: 'can_ali' }, data: { data: () => fr } }); const var1 = nt('fr_can_ali') && nt('fr_can_ali').t === 'ali'; await F.onFreqDel({ params: { id: 'can_ali' }, data: { data: () => fr } }); st('istek kaydı yazılır, geri alınınca silinir', var1 && !nt('fr_can_ali'));
  await F.onFreqAcc({ params: { id: 'can_ali' }, data: { before: { data: () => fr }, after: { data: () => ({ ...fr, st: 'a' }) } } }); st('kabul kaydı isteği gönderene', nt('fa_can_ali').t === 'can' && nt('fa_can_ali').f === 'ali');
  D = {}; tk('ali', 'can'); await F.onFollow({ params: { id: 'can_ali' }, data: { data: () => ({ f: 'can', t: 'ali', fu: 'can_x' }) } }); st('takip kaydı', nt('fo_can_ali').t === 'ali'); D = {}; tk('ali', 'can'); await F.onFollow({ params: { id: 'can_ali' }, data: { data: () => ({ f: 'can', t: 'ali', a: 1 }) } }); st('otomatik takipte kayıt yok', !nt('fo_can_ali'));
  D = {}; tk('ali', 'can'); D['posts/p1'] = { uid: 'ali', ph: 'foto' }; await F.onLikeP({ params: { pid: 'p1', uid: 'can' }, data: { data: () => ({}) } }); st('gönderi beğenisi kaydı', nt('lk_posts_p1_can') && nt('lk_posts_p1_can').t === 'ali' && nt('lk_posts_p1_can').pid === 'p1' && nt('lk_posts_p1_can').im === 'foto');
  hik({ nt: false }); await begen(); st('hikaye beğenisi kaydı, telefon bildirimi kapalıyken de', !sent.length && nt('sl_s_can') && nt('sl_s_can').sid === 's');
  hik(); D['ntf/eski'] = { t: 'ali', ts: at(-90 * 864e5) }; await F.stClean(); st('eski kayıtlar kendiliğinden silinmez', D['ntf/eski']);
  /* gönderi düzenleme */
  D = {}; sent = []; tk('ali', 'can', 'cem'); const upd = (a, b) => F.onPostUpdP({ params: { pid: 'p1' }, data: { before: { data: () => ({ uid: 'ali', u: 'ali_x', ph: 'foto', ...a }) }, after: { data: () => ({ uid: 'ali', u: 'ali_x', ph: 'foto', ...b }) } } });
  await upd({ tg: ['can'] }, { tg: ['can', 'cem'] }); st('düzenlemede yalnız yeni etiketlenene bildirim', sent.length === 1 && sent[0][0] === 'cem' && nt('tp_posts_p1_cem') && !nt('tp_posts_p1_can'));
  sent = []; await upd({ tg: ['can', 'cem'], lk: 1 }, { tg: ['can', 'cem'], lk: 2 }); st('beğeni sayısı değişince bildirim yok', !sent.length); await upd({ tg: ['can', 'cem'] }, { tg: ['can'] }); st('etiketi kaldırılanın kaydı silinir', !nt('tp_posts_p1_cem') && !sent.length);
  sent = []; for (let i = 0; i < 5; i++) { await upd({ tg: [] }, { tg: ['cem'] }); await upd({ tg: ['cem'] }, { tg: [] }); } st('etiketi kaldırıp eklemek yeniden bildirim göndermez', !sent.length && !nt('tp_posts_p1_cem'));
  D = {}; sent = []; for (let i = 0; i < 30; i++) { tk('k' + i); await upd({ tg: [] }, { tg: ['k' + i] }); } st('bir gönderiden en çok 20 etiket bildirimi', sent.length === 20);
  /* başkasının gönderisiyle aynı kimlikte kayıt açıp silmek ona dokunmaz */
  D = { 'stories/x': { uid: 'can', sh: { k: 'p', id: 'p9' } }, 'ntf/a': { t: 'can', pid: 'p9', col: 'posts' }, 'ntf/b': { t: 'can', pid: 'p9', col: 'fposts' } };
  await F.onPostDelF({ params: { pid: 'p9' } }); await F.onStDel({ params: { sid: 'p9' }, data: { data: () => ({ uid: 'ali', ex: at(36e5) }) } }); st('aynı kimlikli arkadaş gönderisi ya da hikaye silinince asıl gönderinin kayıtları kalır', D['stories/x'] && D['ntf/a'] && !D['ntf/b']);
  D = { 'ntf/1': { t: 'ali', f: 'can' }, 'ntf/2': { t: 'can', f: 'ali' }, 'ntf/3': { t: 'can', f: 'cem' } }; await F.onUserDel({ params: { uid: 'ali' } }); st('hesap silinince ilgili kayıtlar silinir', !D['ntf/1'] && !D['ntf/2'] && D['ntf/3']);
  /* yorumda @ ile etiketleme */
  const mn = async (x, o, col) => { col = col || 'posts'; D = {}; sent = []; tk('sahip', 'can', 'cem', 'ali', 'yab'); D[col + '/p'] = { uid: 'sahip', ph: 'f', ...(o || {}) };
    for (const [n, u] of [['cemaydin', 'cem'], ['mehmet balik', 'ali'], ['mehmet', 'yab'], ['ozcan', 'sahip'], ['can_x', 'can']]) D['usernames/' + n] = { uid: u };
    for (const u of ['cem', 'ali', 'sahip']) D['freq/can_' + u] = { st: 'a' }; Object.assign(D, (o || {}).ek || {});
    const c = D[col + '/p/cmts/y'] = { uid: 'can', u: 'can_x', x, ts: 9 }; await F[col === 'posts' ? 'onCmtP' : 'onCmtF']({ params: { pid: 'p', cid: 'y' }, data: { data: () => c } }); return sent.map(s => s[0] + ':' + s[1]).join('|'); };
  const B = ':Yorumda senden bahsedildi', C = 'sahip:Gönderine yorum';
  st('ortada etiket: kişiye ve sahibine', await mn('Eline sağlık @cemaydin, gel') === 'cem' + B + '|' + C && sent[0][3] === 'cmt:p:y' && nt('mn_posts_p_y_cem').cid === 'y');
  st('aynı kişi iki kez: tek bildirim', await mn('@cemaydin @CemAydin') === 'cem' + B + '|' + C);
  st('boşluklu ad, en uzun eşleşen', await mn('bak @Mehmet Balik burada') === 'ali' + B + '|' + C);
  st('arkadaş olmayana, bilinmeyene, kendine, e-postaya gitmez', await mn('@mehmet sen @yokboyle @can_x a@cemaydin') === C);
  st('sahibi etiketlenince tek bildirim', await mn('sağol @ozcan') === 'sahip' + B);
  st('engelli kişiye gitmez', await mn('@cemaydin gel', { ek: { 'blocks/cem_can': {} } }) === C && !nt('mn_posts_p_y_cem')); st('gönderi sahibini engelleyene gitmez', await mn('@cemaydin gel', { ek: { 'blocks/cem_sahip': {} } }) === C);
  st('"Sadece arkadaşlar": yalnız görebilene', await mn('@cemaydin @mehmet balik', { rd: ['can', 'ali', 'sahip'] }, 'fposts') === 'ali' + B + '|' + C);
  st('yanıtlanan ayrıca etiket bildirimi almaz', await mn('@cemaydin tamam @cemaydin', { ek: { 'posts/p/cmts/e': { uid: 'cem', u: 'cemaydin', x: 'a', ts: 1 } } }) === 'cem:Yorumuna cevap|' + C);
  st('en çok 5 etiket', (await mn('@a11 @a22 @a33 @a44 @a55 @cemaydin')) === C);
  /* v91: profil fotoğrafı */
  const G = 'https://lh3.googleusercontent.com/a/', gu = p => ({ providerData: [{ providerId: 'google.com', photoURL: p }] }), pu2 = (o, d) => F.onPubUpd({ params: { uid: 'ali' }, data: { before: { data: () => o }, after: { data: () => d } } }), fk = () => Object.keys(FILES).join();
  st('küçük boy istenir', F.avSrc(gu(G + 'Ab_c-1=s96-c')) === G + 'Ab_c-1=s192-c' && F.avSrc(gu(G + 'Abc')) === G + 'Abc=s192-c' && F.avSrc(gu('https://lh5.googleusercontent.com/-x/A/s96-c/photo.jpg')).includes('/s192-c/'));
  st('yalnız Google sağlayıcısının adresi', !F.avSrc(gu('https://kotu.site/a.jpg')) && !F.avSrc(gu('https://lh3.googleusercontent.com.kotu.site/a')) && !F.avSrc({ photoURL: G + 'x', providerData: [{ providerId: 'password', photoURL: G + 'x' }] }) && !F.avSrc(null));
  USR = { ali: gu(G + 'bir=s96-c') }; D = { 'users/ali': { age: 'adult' }, 'users/can': { age: 'adult' }, 'users/yok': { age: 'adult' }, 'pub/ali': { name: 'Ali', nk: ['al', 'ali'], fi: 0, ts: 1 }, 'pub/bos': { name: 'Bo', ts: 1 } };
  await F.onPub({ params: { uid: 'ali' }, data: { data: () => D['pub/ali'] } }); const p1 = D['pub/ali'].ph, f1 = fk();
  st('fotoğraf kopyalanır ve profile yazılır', /^https:\/\/firebasestorage\.googleapis\.com\/v0\/b\/[^/]+\/o\/avatars%2Fali%2F[0-9a-f]{16}\.jpg\?alt=media&token=[0-9a-f]{32}$/.test(p1) && f1.startsWith('avatars/ali/') && FT.length === 1);
  await pu2({ ts: 1 }, { ...D['pub/ali'], ts: 2 }); st('değişmeyen fotoğraf yeniden indirilmez', FT.length === 1 && D['pub/ali'].ph === p1);
  await pu2({ ts: 2 }, { ...D['pub/ali'], ts: 2, ph: '' }); st('sunucunun kendi yazdığı kayıt işlemi yeniden başlatmaz', FT.length === 1);
  USR.ali = gu(G + 'iki=s96-c'); const eskiF = FR; FR = () => ({ ok: false, status: 503, headers: { get: () => '' } }); await pu2({ ts: 2 }, { ...D['pub/ali'], ts: 3 }); st('geçici hatada eskisi kalır', D['pub/ali'].ph === p1 && fk() === f1);
  FR = eskiF; await pu2({ ts: 3 }, { ...D['pub/ali'], ts: 4 }); st('değişince yenisi yazılır, eskisi silinir', D['pub/ali'].ph !== p1 && Object.keys(FILES).length === 1 && fk() !== f1);
  FR = () => ({ ok: true, status: 200, headers: { get: () => 'text/html' }, arrayBuffer: async () => new ArrayBuffer(9) }); USR.ali = gu(G + 'uc=s96-c'); await pu2({ ts: 4 }, { ...D['pub/ali'], ts: 5 }); st('resim değilse fotoğraf yazılmaz, eskisi kalmaz', !D['pub/ali'].ph && !fk()); FR = eskiF;
  await pu2({ ts: 5 }, { ...D['pub/ali'], ts: 6 }); USR.ali = { providerData: [] }; await pu2({ ts: 6 }, { ...D['pub/ali'], ts: 7 }); st('fotoğraf kalkınca kopya silinir', !D['pub/ali'].ph && !fk());
  USR = { ali: gu(G + 'bir'), can: gu(G + 'can') }; D = { 'users/ali': { age: 'adult' }, 'users/can': { age: 'adult' }, 'users/yok': { age: 'adult' }, 'pub/ali': { name: 'Ali', fi: 0 }, 'pub/can': { name: 'Can', fi: 0 }, 'pub/yok': { name: 'Yok', fi: 0 } }; await F.stClean(); const n0 = FT.length;
  st('eski profiller bir kez doldurulur', D['pub/ali'].ph && D['pub/can'].ph && !D['pub/yok'].ph && D['srv/av'].n === 3); await F.stClean(); st('ikinci kez taranmaz', FT.length === n0);
  await F.onUserDel({ params: { uid: 'ali' } }); st('hesap silinince fotoğraf silinir', !D['pub/ali'].ph && fk().startsWith('avatars/can/') && Object.keys(FILES).length === 1);
  USR.ali = gu(G + 'bir'); const yas = async (x, y) => { D['users/ali'] = { age: y }; await F.onUserUpd({ params: { uid: 'ali' }, data: { before: { data: () => ({ age: x }) }, after: { data: () => D['users/ali'] } } }); }, var_ = () => !!D['pub/ali'].ph && fk().includes('avatars/ali/');
  await yas('minor', 'adult'); st('18 yaş üstü seçilince fotoğraf gelir', var_()); await yas('adult', 'minor'); st('18 yaş altı seçilince fotoğraf silinir', !D['pub/ali'].ph && !fk().includes('avatars/ali/'));
  await F.onPub({ params: { uid: 'ali' }, data: { data: () => D['pub/ali'] } }); await pu2({ ts: 1 }, { ...D['pub/ali'], ts: 9 }); st('18 yaş altında yayınlanmaz', !D['pub/ali'].ph && !fk().includes('avatars/ali/'));
  delete D['users/ali']; await pu2({ ts: 1 }, { ...D['pub/ali'], ts: 10 }); st('yaşı bilinmeyende yayınlanmaz', !D['pub/ali'].ph); D['users/ali'] = { age: 'adult' }; await F.onUserNew({ params: { uid: 'ali' } }); st('yaş kaydı profilden sonra gelirse fotoğraf dolar', var_());
  FILES['avatars/ali/kalan.jpg'] = 1; D['pub/ali'].ph = null; await yas('adult', 'minor'); st('silme yarıda kaldıysa yeniden denemede dosya silinir', !fk().includes('avatars/ali/'));
  D['users/ali'] = { age: 'adult' }; const f0 = FR; FR = () => { D['users/ali'] = { age: 'minor' }; return f0(); }; await F.onPub({ params: { uid: 'ali' }, data: { data: () => D['pub/ali'] } }); FR = f0; st('indirirken yaş değişirse yayınlanmaz', !D['pub/ali'].ph && !fk().includes('avatars/ali/'));
  const p0 = D['pub/ali']; delete D['pub/ali']; FILES['avatars/ali/kalan.jpg'] = 1; await yas('adult', 'minor'); st('profil yokken de dosya silinir', !fk().includes('avatars/ali/')); D['pub/ali'] = p0;
  delete D['pub/can']; await pu2({ ts: 1 }, { ts: 2 }).catch(() => {}); USR.can = gu(G + 'yeni'); await F.onPub({ params: { uid: 'can' }, data: { data: () => ({ name: 'Can', nk: ['ca', 'can'] }) } }); st('profil yoksa dosya bırakılmaz', !fk().includes('avatars/can/')); USR = {}; FILES = {};
  /* v99: gönderinin ülke kodu */
  {
    const fs = require('fs'), K = path.join(__dirname, '..'), oku = p => fs.readFileSync(path.join(K, p), 'utf8'), al = x => { const i = x.indexOf('function ccAt('); return x.slice(i, x.indexOf("return t?t[1]:''}", i) + 17); }, ya = al(oku('deneme/index.html'));
    /* kurallar ve sunucu uygulamadan önce yayınlanır: uygulama 99'dan eskiyse karşılaştıracak kod yoktur */
    if (+/var BH_V=(\d+)/.exec(oku('deneme/index.html'))[1] >= 99) st('ülke kodu hesabı ve verisi uygulamadakiyle aynı', ya.length > 1000 && ya === al(oku('functions/ulke.js')) && oku('deneme/ulke.json') === oku('functions/ulke.json'));
    const { ccOf } = require('../functions/ulke.js'), N = [['Antalya', 36.85, 30.65, 'TR'], ['Meis', 36.145, 29.585, 'GR'], ['Rodos', 36.44, 28.22, 'GR'], ['Bodrum', 37.03, 27.43, 'TR'], ['Marmara ortası', 40.7, 28.2, 'TR'], ['Antalya açığı', 36.4, 31, 'TR'], ['Hopa', 41.4, 41.42, 'TR'], ['Batum', 41.64, 41.63, 'GE'], ['Edirne', 41.67, 26.55, 'TR'], ['Halep', 36.2, 37.16, 'SY'], ['Girne', 35.34, 33.32, 'CY'], ['Berlin', 52.52, 13.4, 'DE'], ['Kuzey Denizi', 54.2, 7.8, 'DE'], ['Key West', 24.55, -81.8, 'US'], ['Kanarya', 28.1, -15.4, 'ES'], ['Azor', 37.74, -25.67, 'PT'], ['Marsilya', 43.29, 5.36, 'FR'], ['Monako', 43.735, 7.42, 'MC'], ['Malta', 35.9, 14.5, 'MT'], ['Lesotho', -29.5, 28.2, 'LS'], ['Fiji 180°', -17, -179.95, 'FJ'], ['Priştine', 42.66, 21.16, 'XK'], ['Londra', 51.5, .1, 'GB'], ['okyanus ortası', -30, -25, ''], ['bozuk', NaN, 3, '']];
    const y = N.filter(n => ccOf(n[1], n[2]) !== n[3]).map(n => n[0] + ' ' + ccOf(n[1], n[2])); st('noktalar doğru ülkede ' + y, !y.length);
    const yeni = async (d, ek) => { D = { 'posts/c1': d, ...ek }; const o = JSON.stringify(d); await F.onPostCc({ params: { pid: 'c1' }, data: { data: () => JSON.parse(o) } }); const s = { ...D['posts/c1'] }, c = s.cc; delete s.cc; const b = JSON.parse(o); delete b.cc; return [c, JSON.stringify(s) === JSON.stringify(b)]; }, es = async (ad, d, ek, c) => { const r = await yeni({ uid: 'ali', ...d }, ek); st('ülke: ' + ad + ' ' + r, r[0] === c && r[1]); };
    const av = o => ({ 'users/ali/catches/k1': { lat: 52.5, lon: 13.4, ...o } }), tk = { 'tokens/ali': { t: 'x', lat: 48.85, lon: 2.35 } };
    await es('uygulamanın yazdığı değişmez', { cc: 'ES', cid: 'k1' }, av(), 'ES'); await es('geçersiz kod düzelir', { cc: 'x', lat: 36.85, lon: 30.65 }, {}, 'TR'); await es('tam konum', { lat: 36.85, lon: 30.65 }, tk, 'TR');
    await es('konumu gizli: günlükteki yerden, başka alan eklenmez', { loc: 'yok', cid: 'k1' }, { ...av({ priv: true }), ...tk }, 'DE'); await es('konumsuz av: kişinin ülkesi', { loc: 'yok', cid: 'k1' }, { ...av({ lat: null, lon: null }), ...tk }, 'FR');
    await es('yalnız bölge', { loc: 'bolge', rg: 'akdeniz' }, {}, 'TR'); await es('hiçbir bilgi yok', { loc: 'yok' }, {}, undefined); await es('ayrılmış ada benzeyen av kimliği', { cid: '__x__' }, tk, 'FR');
    await F.onPostCc({ params: { pid: 'silindi' }, data: { data: () => ({ uid: 'ali', lat: 36.85, lon: 30.65 }) } }); st('silinmiş gönderi hata vermez, yeniden oluşmaz', !D['posts/silindi']);
    D = { 'posts/a': { uid: 'ali', lat: 36.85, lon: 30.65, ts: 1 }, 'posts/b': { uid: 'ali', cid: 'k1', ts: 2 }, 'posts/c': { uid: 'yok', ts: 3 }, 'posts/d': { uid: 'ali', cc: 'NO', ts: 4 }, 'fposts/f': { uid: 'ali', lat: 36.85, lon: 30.65, ts: 1 }, ...av() }; await F.stClean();
    st('eski gönderiler doldurulur', D['posts/a'].cc === 'TR' && D['posts/b'].cc === 'DE' && !('cc' in D['posts/c']) && D['posts/d'].cc === 'NO' && !('cc' in D['fposts/f']) && D['srv/cc'].n === 4 && D['srv/cc'].e === 0);
    delete D['posts/a'].cc; await F.stClean(); st('ikinci kez taranmaz', !D['posts/a'].cc);
    D = { 'posts/a': { uid: 'ali', get lat() { throw { code: 14 }; }, ts: 1 }, 'posts/b': { uid: 'ali', lat: 36.85, lon: 30.65, ts: 2 } }; await F.stClean(); st('biri hata verirse öteki dolar, sonra yeniden denenir', D['posts/b'].cc === 'TR' && D['srv/cc'].e === 1); for (let i = 0; i < 9; i++) await F.stClean(); st('en çok 5 kez denenir', D['srv/cc'].k === 5);
  }
  /* v90: ada göre arama ve tam e-postayla bulma */
  st('ad kelimelerinin başları', JSON.stringify(F.nkOf('Çağrı Şen')) === JSON.stringify(['ca', 'cag', 'cagr', 'cagri', 'se', 'sen']) && !F.nkOf('').length && F.nkOf('a '.repeat(9) + 'abcdefghijklmnop').length === 11);
  st('iki parçalı harfler bölünmez', F.nkOf('𠀀𠀁𠀂 𝟘𝟙').every(x => x.isWellFormed()) && F.nkOf('𠀀𠀁𠀂').length === 2);
  D = { 'pub/ali': { name: 'İsmail', fi: 0 } }; const pu = () => ({ params: { uid: 'ali' }, data: { after: { data: () => D['pub/ali'] }, data: () => D['pub/ali'] } });
  await F.onPubUpd(pu()); st('profil yazılınca nk dolar', D['pub/ali'].nk.includes('ismail'));
  const kn = D['pub/ali'].nk; await F.onPubUpd(pu()); st('değişmediyse yeniden yazılmaz', D['pub/ali'].nk === kn);
  D = { 'pub/ali': { name: 'Ali', fi: 0 }, 'pub/can': { name: 'Can', fi: 0 } }; await F.stClean(); st('eski profiller bir kez dolar', D['pub/ali'].nk.length === 2 && D['pub/can'].nk.length === 2 && D['srv/nk'].n === 2);
  D = { 'pub/ali': { get name() { throw { code: 3 }; } }, 'pub/can': { name: 'Can', fi: 0 } }; await F.stClean(); st('bozuk kayıt diğerlerini durdurmaz', D['pub/can'].nk && D['srv/nk']); D['pub/ali'] = { name: 'Ali' };
  await F.stClean(); st('ikinci kez taramaz', !D['pub/ali'].nk);
  const fm = (e, a) => F.findMail({ auth: a === undefined ? { uid: 'can', token: { email_verified: true } } : a, data: { e } }).then(x => x.r, x => x.code), say = x => JSON.stringify(x);
  MAIL = { 'ali@ornek.com': { uid: 'ali', emailVerified: true }, 'cem@ornek.com': { uid: 'cem', emailVerified: false }, 'can@ornek.com': { uid: 'can', emailVerified: true } };
  const kur = o => { D = { 'pub/ali': { name: 'Ali', uname: 'ali_surf' }, 'pub/cem': { name: 'Cem', uname: 'cem' }, 'prefs/ali': { em: true }, 'prefs/cem': { em: true }, ...(o || {}) }; };
  kur(); st('tam adres: izin veren kişi bulunur, adres dönmez', say(await fm(' Ali@Ornek.com ')) === say({ uid: 'ali', u: 'ali_surf', n: 'Ali' }) && !say(D).includes('ornek'));
  kur({ 'prefs/ali': {} }); st('izin yoksa bulunmaz', await fm('ali@ornek.com') === null); kur({ 'prefs/ali': { em: 1 } }); st('izin yalnız açıkça açıksa', await fm('ali@ornek.com') === null);
  kur({ 'blocks/ali_can': {} }); st('engelleyen bulunmaz', await fm('ali@ornek.com') === null); kur({ 'blocks/can_ali': {} }); st('engellenen bulunmaz', await fm('ali@ornek.com') === null);
  kur(); st('doğrulanmamış adres, bilinmeyen ve kendisi aynı yanıt', await fm('cem@ornek.com') === null && await fm('yok@ornek.com') === null && await fm('can@ornek.com') === null);
  st('yarım adres, girişsiz ve doğrulanmamış arayan reddedilir', await fm('ali@orn') === 'invalid-argument' && await fm('ali@ornek.com', null) === 'unauthenticated' && await fm('ali@ornek.com', { uid: 'can', token: {} }) === 'failed-precondition');
  kur(); for (let i = 0; i < 20; i++) await fm('yok@ornek.com'); st('günde 20 deneme', await fm('ali@ornek.com') === 'resource-exhausted' && D['mailq/can'].n === 20); D['mailq/can'].d = '2000-01-01'; st('ertesi gün açılır', (await fm('ali@ornek.com')).uid === 'ali');
  await F.onUserDel({ params: { uid: 'can' } }); st('hesap kaydı silinince sayaç sıfırlanmaz', !!D['mailq/can']);
  D['mailq/eski'] = { d: '2000-01-01', n: 20 }; await F.stClean(); st('günü geçen sayaç silinir, bugünkü kalır', !D['mailq/eski'] && !!D['mailq/can']);
  /* v93: kanca */
  const day = () => new Date().toISOString().slice(0, 10), W = () => D['wallet/ali'] || {}, gp = (cid, o, col) => F[col === 'f' ? 'onGainF' : 'onGainP']({ params: { pid: 'p' }, data: { data: () => ({ uid: 'ali', k: 'c', cid, ...o }) } });
  const yk = o => { D = { 'users/ali': { age: 'adult' }, 'pub/ali': { name: 'Ali', nk: ['al', 'ali'], fi: 0, k: 340 }, ...(o || {}) }; }; USR = { ali: { email: 'Ali.Surf+x@gmail.com', emailVerified: true }, ali2: { email: 'alisurf@gmail.com', emailVerified: true }, can: { email: 'can@ornek.com', emailVerified: true } };
  yk(); await gp('1'); st('Herkes +10', W().b === 10 && W().t === 10 && W().n === 1 && W().d === day() && D['wallet/ali/aw/1'].a === 10); st('herkese açık unvan cüzdandan gelir', D['pub/ali'].k === 10);
  await gp('1'); st('aynı olay iki kez gelse de tek ödül', W().b === 10); await gp('1', {}, 'f'); st('aynı av arkadaşlara da paylaşılsa tek ödül', W().b === 10 && W().n === 1);
  await gp('2', {}, 'f'); st('Sadece arkadaşlar +5', W().b === 15 && D['wallet/ali/aw/2'].a === 5); await gp('3'); await gp('4'); st('günde ilk 3', W().b === 25 && W().n === 3 && D['wallet/ali/aw/4'].a === 0);
  D['wallet/ali'].d = '2000-01-01'; await gp('5'); st('ertesi gün yeniden kazandırır', W().b === 35 && W().n === 1 && W().d === day()); await gp('4'); st('sınırda paylaşılan av ertesi gün de kazandırmaz', W().b === 35);
  const b0 = W().b; await gp('', {}); await gp('a/b'); await gp('9', { k: 'm' }); await gp(7); await gp('__x__'); st('avsız, mera ve geçersiz kimlik kazandırmaz', W().b === b0); await gp('6', { uid: 'yok' }); st('hesabı olmayana cüzdan açılmaz', !D['wallet/yok']);
  yk({ 'cfg/kanca': { all: 7, fr: -1, day: 1, neu: 'x' } }); await gp('1', {}, 'f'); await gp('2'); st('ayar sunucudan değişir, bozuk değer yok sayılır', W().b === 5 && W().n === 1); yk({ 'cfg/kanca': { all: 7 } }); await gp('1'); st('yeni değer hemen geçerli', W().b === 7);
  const nw = u => F.onUserNew({ params: { uid: u } });
  yk(); await nw('ali'); st('yeni üyeye 20', W().b === 20 && W().t === 20 && !W().n && D['pub/ali'].k === 20); await nw('ali'); st('olay iki kez gelse de tek hediye', W().b === 20); await gp('1'); st('hediye günlük paylaşım hakkını yemez', W().b === 30 && W().n === 1);
  st('hediye kaydında adres yok', !JSON.stringify(D).toLowerCase().includes('gmail'));
  D['users/ali/meras/m'] = {}; D['users/ali/gear/g'] = {}; delete D['users/ali']; await F.onUserDel({ params: { uid: 'ali' } }); st('hesap silinince cüzdan, meralar ve ekipmanlar silinir', !Object.keys(D).some(k => /^(wallet|users)\/ali/.test(k)));
  D['users/ali'] = { age: 'adult' }; await nw('ali'); st('kaydı silip yeniden açan tekrar alamaz', !W().b); D['users/ali2'] = { age: 'adult' }; await nw('ali2'); st('aynı adresle yeni hesap tekrar alamaz', !D['wallet/ali2']); D['users/can'] = {}; await nw('can'); st('başka kişi alır', D['wallet/can'].b === 20);
  { const ac = u => F.onPubUpd({ params: { uid: u }, data: { before: { data: () => ({ ts: 1 }) }, after: { data: () => ({ ...D['pub/' + u], ts: 2 }) } } }), nk = ['x'], D0 = D;
    D = { 'users/sahte': {}, 'pub/sahte': { fi: 0, nk }, 'users/cem': {}, 'pub/cem': { fi: 0, nk } }; USR.sahte = { email: 'cem@ornek.com', emailVerified: false }; USR.cem = { email: 'cem@ornek.com', emailVerified: true };
    await nw('sahte'); await ac('sahte'); st('doğrulanmamış adrese hediye yok', !D['wallet/sahte']); await nw('cem'); st('adresin gerçek sahibi hediyesini alır', D['wallet/cem'].b === 20);
    USR.sahte = { email: 'deniz@ornek.com', emailVerified: true }; await ac('sahte'); await ac('sahte'); st('doğrulanınca bir kez gelir', D['wallet/sahte'].b === 20);
    D['users/eski'] = {}; D['pub/eski'] = { fi: 0, nk }; USR.eski = { email: 'eski@ornek.com', emailVerified: true }; await ac('eski'); st('var olan hesaba hediye yok', !D['wallet/eski']); D = D0; }
  st('Pro hediyesi kapalı', await F.giveGift('can', 'pro') === 0 && D['wallet/can'].b === 20); D['cfg/kanca'] = { proOn: true }; st('açılınca bir kez 40', await F.giveGift('can', 'pro') === 40 && await F.giveGift('can', 'pro') === 0 && D['wallet/can'].b === 60 && D['wallet/can'].t === 60);
  yk({ 'wallet/ali': { b: 5, t: 120 } }); await F.onPubUpd({ params: { uid: 'ali' }, data: { before: { data: () => ({ ts: 1 }) }, after: { data: () => ({ ...D['pub/ali'], ts: 1 }) } } }); st('uydurulan unvan düzeltilir, unvan toplama göre', D['pub/ali'].k === 120);
  D = {}; await F.stClean(); st('kanca ayarı bir kez oluşur', D['cfg/kanca'].all === 10 && D['cfg/kanca'].proOn === false); D['cfg/kanca'].all = 8; await F.stClean(); st('konsoldaki değer ezilmez', D['cfg/kanca'].all === 8);
  /* --- v97: gönderi mesajı --- */
  D = { 'tokens/ali': { t: 'ali', lang: 'tr' }, 'tokens/en': { t: 'en', lang: 'en' }, 'pub/can': { uname: 'can_x' }, 'freq/can_ali': { st: 'a' }, 'freq/can_en': { st: 'a' } }; sent = [];
  for (const t of ['ali', 'en']) await F.onMsg({ data: { data: () => ({ f: 'can', t, p: 'can_' + t, k: 'post', x: 'Levrek', pid: 'p', pc: 'posts' }) } });
  st('gönderi mesajının bildirimi', sent[0][2] === 'Gönderi paylaştı · Levrek' && sent[1][2] === 'Shared a post · Levrek');
  await haber(st);
  console.log('SONUC', ok); process.exit(ok ? 0 : 1);
})();
