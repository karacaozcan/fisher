// KURAL=dosya ile başka bir kural dosyası (ör. taslak) denenir; verilmezse kurallar/firestore.txt.
// Firestore kuralları testi (benzetici ister): firebase emulators:exec --only firestore "node testler/kural_testi.js"
const { initializeTestEnvironment: I, assertSucceeds: E, assertFails: H } = require('@firebase/rules-unit-testing');
const { doc, setDoc, getDoc, updateDoc, deleteDoc, addDoc, collection, serverTimestamp: ST, Timestamp, getDocs, query, where, writeBatch, increment, orderBy, documentId, startAt, limit, deleteField } = require('firebase/firestore');
let ok = true; const chk = async (ad, p) => { try { await p; console.log('✅ ' + ad); } catch (e) { ok = false; console.log('❌ ' + ad + ' ' + String(e.message).slice(0, 160)); } };
(async () => {
  const KR = require('fs').readFileSync(process.env.KURAL || require('path').join(__dirname, '..', 'kurallar', 'firestore.txt'), 'utf8');
  const t = await I({ projectId: 'kural-testi', firestore: { rules: KR, host: '127.0.0.1', port: 8080 } });
  await t.clearFirestore(); const D = u => t.authenticatedContext(u, { email_verified: true }).firestore();
  await t.withSecurityRulesDisabled(async c => { const d = c.firestore(), s = (p, v) => setDoc(doc(d, p), v);
    for (const u of ['a', 'b', 'c', 'e']) await s('users/' + u, { age: 'adult' }); await s('users/k', { age: 'minor' });
    for (const u of ['a', 'b', 'c', 'e']) await s('usernames/' + u, { uid: u });
    await s('blocks/a_e', { f: 'a', t: 'e' }); await s('follows/b_a', { f: 'b', t: 'a' });
    await s('posts/p', { uid: 'a', tg: ['b'], lk: 0, cm: 0 }); await s('ntf/n', { t: 'b', f: 'a' });
    await s('stories/s', { uid: 'a', tg: ['b'], fr: false, rd: ['b', 'c'], rp: true, ex: Timestamp.fromMillis(Date.now() + 1e7) }); await s('stories/z', { uid: 'a', tg: ['b'], fr: true, rd: ['b'] }); });
  const m = (f, t2, o) => ({ f, t: t2, p: 'x', x: 'selam', ts: ST(), ...o }), M = u => collection(D(u), 'msgs');
  await chk('arkadaş olmayana mesaj', E(addDoc(M('a'), m('a', 'b')))); await chk('mera mesajı', E(addDoc(M('a'), m('a', 'b', { x: '', k: 'mera', nm: 'Koy', lat: 1, lon: 2, sc: 5 }))));
  await chk('engelliye mesaj yok', H(addDoc(M('e'), m('e', 'a')))); await chk('engelleyen de yazamaz', H(addDoc(M('a'), m('a', 'e'))));
  await chk('18 yaş altı gönderemez', H(addDoc(M('k'), m('k', 'a')))); await chk('18 yaş altına gönderilemez', H(addDoc(M('a'), m('a', 'k'))));
  await chk('başkası adına mesaj yok', H(addDoc(M('a'), m('b', 'c')))); await chk('sahte hikaye yanıtı yok', H(addDoc(M('a'), m('a', 'b', { k: 'st' }))));
  await chk('istek tercihleri', E(setDoc(doc(D('a'), 'prefs/a'), { acp: ['b'], ts: ST() }, { merge: true }))); await chk('silinen istek', E(setDoc(doc(D('a'), 'prefs/a'), { dl: { b: 5 }, ts: ST() }, { merge: true }))); await chk('başkasının tercihleri okunmaz', H(getDoc(doc(D('b'), 'prefs/a'))));
  const P = { uname: 'a', name: 'A', k: 10, ds: ['surf'], st: [{ n: 'Set', r: '', m: '', i: '', l: '' }], ts: ST() };
  await chk('açık profil', E(setDoc(doc(D('a'), 'pub/a'), P, { merge: true }))); await chk('takipçi sayısını kendisi yazamaz', H(setDoc(doc(D('a'), 'pub/a'), { ...P, fi: 999 }, { merge: true })));
  await t.withSecurityRulesDisabled(c => updateDoc(doc(c.firestore(), 'pub/a'), { fi: 3, fo: 2 })); await chk('sayı varken profil güncellenir', E(setDoc(doc(D('a'), 'pub/a'), { ...P, k: 11 }, { merge: true })));
  await chk('otomatik takip', E(setDoc(doc(D('a'), 'follows/a_c'), { f: 'a', t: 'c', fn: '', fu: '', tn: '', tu: '', ts: ST(), a: 1 })));
  await chk('kendi bildirim kaydını okur', E(getDocs(query(collection(D('b'), 'ntf'), where('t', '==', 'b'))))); await chk('başkasınınkini okuyamaz', H(getDoc(doc(D('c'), 'ntf/n')))); await chk('kayıt uyduramaz', H(setDoc(doc(D('a'), 'ntf/x'), { t: 'b' })));
  const G = o => ({ uid: 'a', u: 'a', n: 'A', ts: ST(), ct: 1, lk: 0, cm: 0, k: 'c', fish: '', len: 0, w: 0, bait: '—', reg: 'Bölge', loc: 'yok', sc: null, cd: null, cx: {}, ph: 'x', ...o });
  await chk('etiketli gönderi', E(setDoc(doc(D('a'), 'posts/y'), G({ note: 'selam', bg: 'mavi', tg: ['b'], tu: ['b'] })))); await chk('uzun açıklama yok', H(setDoc(doc(D('a'), 'posts/y2'), G({ note: 'x'.repeat(301) })))); await chk('arkadaş gönderisi', E(setDoc(doc(D('a'), 'fposts/y'), G({ rd: ['a', 'b'] })))); await chk('profilde özel gönderiler', E(getDocs(query(collection(D('b'), 'fposts'), where('rd', 'array-contains', 'b'), where('uid', '==', 'a')))));
  const dc = D('c'), bt = writeBatch(dc); bt.set(doc(dc, 'posts/p/likes/c'), { ts: ST() }); bt.update(doc(dc, 'posts/p'), { lk: increment(1) }); await chk('takipsiz beğeni', E(bt.commit()));
  const H1 = (u, o) => ({ uid: u, u, ts: ST(), ex: Timestamp.fromMillis(Date.now() + 864e5), fr: false, rd: [], rp: true, nt: true, ph: 'x', ...o });
  await chk('düzenlenmiş hikaye', E(setDoc(doc(D('b'), 'stories/h1'), H1('b', { ov: [{ t: 't', x: 'a' }], bg: 'mavi', tg: ['a'] }))));
  await chk('etiketli kişi gönderiyi ekler', E(setDoc(doc(D('b'), 'stories/h2'), H1('b', { sh: { k: 'p', id: 'p', uid: 'a', u: 'a' } })))); await chk('etiketsiz kişi ekleyemez', H(setDoc(doc(D('c'), 'stories/h3'), H1('c', { sh: { k: 'p', id: 'p', uid: 'a', u: 'a' } }))));
  await chk('etiketli kişi hikayeyi ekler', E(setDoc(doc(D('b'), 'stories/h4'), H1('b', { sh: { k: 's', id: 's', uid: 'a', u: 'a', ov: [], bg: '' } })))); await chk('"Sadece arkadaşlar" hikayesi eklenemez', H(setDoc(doc(D('b'), 'stories/h5'), H1('b', { sh: { k: 's', id: 'z', uid: 'a', u: 'a' } }))));
  await chk('hikaye yanıtı', E(addDoc(collection(D('b'), 'stories/s/r'), { uid: 'b', x: 'güzel', ts: ST() }))); await chk('eski biçim hikaye', E(setDoc(doc(D('a'), 'stories/h6'), H1('a'))));

  /* --- 28 Ara denetimi: her açık için önce uygulamanın akışı (✓ kalmalı), sonra açığın kendisi (kapalı olmalı) --- */
  const W = async (u, f) => { const d = D(u), b = writeBatch(d); f(b, d); return b.commit(); };
  const srv = f => t.withSecurityRulesDisabled(c => f(c.firestore()));
  const FQ = (f, t2, o) => ({ f, t: t2, fn: 'Ad', fu: f, tn: 'Ad', tu: t2, st: 'p', ts: ST(), ...o });
  await srv(async d => { for (const u of ['y1', 'y2', 'y3']) await setDoc(doc(d, 'users/' + u), { age: 'adult' }); await setDoc(doc(d, 'usernames/reis kaptan'), { uid: 'y3' }); });

  console.log('— 1. başkasının adıyla görünme');
  await chk('adsız kullanıcı gönderi paylaşır', E(setDoc(doc(D('y1'), 'posts/n1'), G({ uid: 'y1', u: '' }))));
  await chk('büyük harfli ve boşluklu ad geçer', E(setDoc(doc(D('y3'), 'posts/n2'), G({ uid: 'y3', u: 'Reis Kaptan' }))));
  await chk('kendi adıyla istek', E(setDoc(doc(D('a'), 'freq/a_c'), FQ('a', 'c')))); await chk('kendi adıyla hikaye görüldü', E(setDoc(doc(D('b'), 'stories/s/v/b'), { n: 'B', u: 'b', ts: ST() })));
  await chk('başkasının adıyla gönderi yok', H(setDoc(doc(D('c'), 'posts/n3'), G({ uid: 'c', u: 'a' })))); await chk('başkasının adıyla arkadaş gönderisi yok', H(setDoc(doc(D('c'), 'fposts/n3'), G({ uid: 'c', u: 'a', rd: ['c'] }))));
  await chk('kimseye ait olmayan adla gönderi yok', H(setDoc(doc(D('c'), 'posts/n4'), G({ uid: 'c', u: 'yokboyle' }))));
  await chk('başkasının adıyla yorum yok', H(setDoc(doc(D('c'), 'posts/p/cmts/n1'), { uid: 'c', u: 'a', x: 'merhaba', ts: ST() })));
  await chk('başkasının adıyla hikaye yok', H(setDoc(doc(D('c'), 'stories/n1'), H1('c', { u: 'a' })))); await chk('başkasının adıyla hikaye beğenisi yok', H(setDoc(doc(D('b'), 'stories/s/l/b'), { n: 'A', u: 'a', ts: ST() })));
  await chk('başkasının adıyla profil yok', H(setDoc(doc(D('c'), 'pub/c'), { ...P, uname: 'a' }))); await chk('başkasının adıyla istek yok', H(setDoc(doc(D('c'), 'freq/c_b'), FQ('c', 'b', { fu: 'a' }))));
  await chk('başkasının adıyla takip yok', H(setDoc(doc(D('c'), 'follows/c_b'), { f: 'c', t: 'b', fn: '', fu: 'a', tn: '', tu: 'b', ts: ST() })));

  console.log('— 2. günlük sınır (quota kaydını sunucu yazar)');
  await srv(d => setDoc(doc(d, 'quota/y1'), { mu: Timestamp.fromMillis(Date.now() + 36e5), su: Timestamp.fromMillis(Date.now() + 36e5) }));
  await srv(d => setDoc(doc(d, 'quota/y2'), { mu: Timestamp.fromMillis(Date.now() - 36e5) }));
  await chk('sınır dolunca mesaj yok', H(addDoc(M('y1'), m('y1', 'b')))); await chk('sınır dolunca gönderi yok', H(setDoc(doc(D('y1'), 'posts/q1'), G({ uid: 'y1', u: '' }))));
  await chk('süre geçince mesaj açılır', E(addDoc(M('y2'), m('y2', 'b')))); await chk('mesaj sınırı gönderiyi kapatmaz', E(setDoc(doc(D('y2'), 'posts/q2'), G({ uid: 'y2', u: '' }))));
  await chk('sınır kaydını kendisi silemez', H(deleteDoc(doc(D('y1'), 'quota/y1')))); await chk('sınır kaydını kendisi yazamaz', H(setDoc(doc(D('y1'), 'quota/y1'), {})));

  console.log('— 3. gönderi tarihi ve boyutu');
  await chk('dolu av gönderisi', E(setDoc(doc(D('a'), 'posts/t1'), G({ fish: 'Levrek', len: 45.5, w: 1200, bait: 'Kalamar', reg: 'Konyaaltı civarı', rg: 'akdeniz', loc: 'tam', lat: 36.8, lon: 30.6, sc: 72, cd: Date.now(), cx: { t: '14:30', w: 12.5, gr: 'Kamış' }, ph: 'https://x/' + 'y'.repeat(300) }))));
  await chk('mera gönderisi', E(setDoc(doc(D('a'), 'posts/t2'), { uid: 'a', u: 'a', n: 'A', ts: ST(), ct: 1, lk: 0, cm: 0, k: 'm', mn: 'Koy', isM: true, note: '', loc: 'tam', sc: 60, lat: 36.8, lon: 30.6, card: 'https://x/y' })));
  const il = Timestamp.fromMillis(Date.now() + 864e5 * 365);
  await chk('ileri tarihli gönderi yok', H(setDoc(doc(D('a'), 'posts/t3'), G({ ts: il })))); await chk('ileri tarihli mesaj yok', H(addDoc(M('a'), m('a', 'b', { ts: il })))); await chk('ileri tarihli yorum yok', H(setDoc(doc(D('c'), 'posts/p/cmts/t1'), { uid: 'c', u: 'c', x: 'a', ts: il })));
  for (const [k, n] of [['fish', 41], ['bait', 41], ['reg', 61], ['n', 61], ['ph', 1001], ['mn', 61]]) await chk('aşırı uzun ' + k + ' yok', H(setDoc(doc(D('a'), 'posts/t4' + k), G({ [k]: 'x'.repeat(n) }))));
  await chk('aşırı uzun etiket yok', H(setDoc(doc(D('a'), 'posts/t5'), G({ tg: ['b'], tu: ['x'.repeat(5000)] })))); await chk('sayı yerine yazı yok', H(setDoc(doc(D('a'), 'posts/t6'), G({ len: 'x' })))); await chk('aşırı uzun mera adı yok', H(addDoc(M('a'), m('a', 'b', { k: 'mera', nm: 'x'.repeat(5000) }))));

  console.log('— 4. yorum sayısı');
  const C = u => ({ uid: u, u, x: 'güzel', ts: ST() }), yaz = (u, id, o) => W(u, (b, d) => { b.set(doc(d, 'posts/p/cmts/' + id), C(u)); b.update(doc(d, 'posts/p'), { cm: increment(1), ...o }); });
  await chk('v88: yorum yazılır', E(yaz('c', 'k1', {}))); await chk('v88: yorum silinir', E(deleteDoc(doc(D('c'), 'posts/p/cmts/k1')))); await chk('v88: silince sayı düşer', E(updateDoc(doc(D('c'), 'posts/p'), { cm: increment(-1) })));
  await chk('sayı birden fazla artmaz', H(updateDoc(doc(D('c'), 'posts/p'), { cm: increment(5) }))); await chk('lc ile yorumsuz sayı artmaz', H(updateDoc(doc(D('c'), 'posts/p'), { cm: increment(1), lc: 'yok' })));
  /* GEÇİŞ satırı silinmiş hali: uygulama lc yazmaya başladıktan sonraki kural */
  const KS = KR.split('\n').filter(l => !l.includes('// GEÇİŞ')).join('\n');
  if (KS === KR) { ok = false; console.log('❌ GEÇİŞ satırı bulunamadı'); }
  else {
    const t2 = await I({ projectId: 'kural-testi-kesin', firestore: { rules: KS, host: '127.0.0.1', port: 8080 } }); await t2.clearFirestore();
    await t2.withSecurityRulesDisabled(async c => { const d = c.firestore(); await setDoc(doc(d, 'posts/p'), { uid: 'a', lk: 0, cm: 0 }); for (const u of ['a', 'c']) { await setDoc(doc(d, 'users/' + u), { age: 'adult' }); await setDoc(doc(d, 'usernames/' + u), { uid: u }); } });
    const d2 = t2.authenticatedContext('c').firestore(), pp = doc(d2, 'posts/p'), B = f => { const b = writeBatch(d2); f(b); return b.commit(); };
    await chk('kesin: yorumsuz sayı artmaz', H(updateDoc(pp, { cm: increment(1) }))); await chk('kesin: uydurma yorum kimliği yok', H(updateDoc(pp, { cm: increment(1), lc: 'yok' })));
    await chk('kesin: yorumla sayı artar', E(B(b => { b.set(doc(d2, 'posts/p/cmts/k'), C('c')); b.update(pp, { cm: increment(1), lc: 'k' }); })));
    await chk('kesin: aynı yorum iki kez sayılmaz', H(updateDoc(pp, { cm: increment(1), lc: 'k' }))); await chk('kesin: silmeden sayı düşmez', H(updateDoc(pp, { cm: increment(-1), lc: 'k' })));
    await chk('kesin: silince sayı düşer', E(B(b => { b.delete(doc(d2, 'posts/p/cmts/k')); b.update(pp, { cm: increment(-1), lc: 'k' }); }))); await t2.cleanup();
  }

  console.log('— v89. gönderi düzenleme, av kimliği, bildirim okundu bilgisi');
  await srv(async d => { await setDoc(doc(d, 'posts/ed'), { uid: 'a', u: 'a', lk: 5, cm: 2, k: 'c', ph: 'x', loc: 'tam', lat: 1, lon: 2, reg: 'Bölge', rg: 'ege', fish: 'Levrek', note: 'eski' }); await setDoc(doc(d, 'fposts/ed'), { uid: 'a', u: 'a', lk: 0, cm: 0, k: 'c', ph: 'x', rd: ['a', 'b'] }); await setDoc(doc(d, 'ntf/n9'), { t: 'b', f: 'a', ts: 5 }); });
  const ed = (u, o, c) => updateDoc(doc(D(u), (c || 'posts') + '/ed'), o);
  // v97: konum sonradan gizlenince gün doğumu, batımı ve solunar saatler kayıttan silinir, öteki ölçüler kalır
  await t.withSecurityRulesDisabled(c => updateDoc(doc(c.firestore(), 'posts/ed'), { cx: { p: 1012, sr: '08:12', ss: '17:52', sl: 'm11:48–12:48' } }));
  await chk('v97: konum gizlenince saatler silinebilir', E(ed('a', { loc: 'yok', 'cx.sr': deleteField(), 'cx.ss': deleteField(), 'cx.sl': 'm' })));
  const gx = (await getDoc(doc(D('a'), 'posts/ed'))).data().cx; await chk('v97: kayıtta yalnız Minör kalır', JSON.stringify(gx) === JSON.stringify({ p: 1012, sl: 'm' }) ? Promise.resolve() : Promise.reject(new Error(JSON.stringify(gx))));
  await chk('av kimliğiyle gönderi', E(setDoc(doc(D('a'), 'posts/ci'), G({ cid: '1766900000000' })))); await chk('aşırı uzun av kimliği yok', H(setDoc(doc(D('a'), 'posts/ci2'), G({ cid: 'x'.repeat(41) }))));
  // v99: ülke kodu (cc): yalnız iki büyük harf
  await chk('v99: ülke koduyla gönderi', E(setDoc(doc(D('a'), 'posts/cc1'), G({ cc: 'TR' })))); await chk('v99: ülke kodu olmadan da (eski uygulama)', E(setDoc(doc(D('a'), 'posts/cc2'), G({}))));
  for (const [i, v] of ['tr', 'TUR', 'T', '', 'T1', 'DE-BY', 'Türkiye', 7, null, ['TR'], { c: 'TR' }].entries()) await chk('v99: geçersiz ülke kodu yok: ' + JSON.stringify(v), H(setDoc(doc(D('a'), 'posts/ccx' + i), G({ cc: v }))));
  for (const k of ['city', 'eyalet', 'st', 'ccn']) await chk('v99: başka yer alanı yok: ' + k, H(setDoc(doc(D('a'), 'posts/ccy' + k), G({ cc: 'DE', [k]: 'Berlin' }))));
  await chk('v99: sahibi av değişince ülkeyi değiştirir', E(ed('a', { cc: 'DE' }))); await chk('v99: geçersiz koda değişmez', H(ed('a', { cc: 'Almanya' }))); await chk('v99: başkası ülkeyi değiştiremez', H(ed('b', { cc: 'FR' })));
  // v98: fotoğrafsız gönderiye sonradan fotoğraf
  for (const [c, x] of [['posts', {}], ['fposts', { rd: ['a', 'b'] }]]) {
    await srv(async d => { for (const [i, o] of [['f1', { ph: '' }], ['f2', {}], ['f3', { ph: 'x' }], ['f4', { ph: '', k: 'm', mn: 'Koy' }], ['f5', { ph: '' }]]) await setDoc(doc(d, c + '/' + i), { uid: 'a', u: 'a', lk: 3, cm: 1, k: 'c', fish: 'Levrek', note: '', ...x, ...o }); });
    const f = (u, i, o) => updateDoc(doc(D(u), c + '/' + i), o);
    await chk('v98 ' + c + ': başkası fotoğraf ekleyemez', H(f('b', 'f1', { ph: 'https://x/y.jpg' }))); await chk('v98 ' + c + ': fotoğrafla beğeni değişmez', H(f('a', 'f1', { ph: 'https://x/y.jpg', lk: 9 })));
    await chk('v98 ' + c + ': fotoğrafla sahibi değişmez', H(f('a', 'f1', { ph: 'https://x/y.jpg', uid: 'b' }))); await chk('v98 ' + c + ': aşırı uzun adres yok', H(f('a', 'f1', { ph: 'x'.repeat(1001) })));
    await chk('v98 ' + c + ': fotoğrafsız gönderiye fotoğraf', E(f('a', 'f1', { ph: 'https://x/y.jpg', bg: 'mavi', note: 'yeni' }))); await chk('v98 ' + c + ': ph alanı hiç yoksa da', E(f('a', 'f2', { ph: 'https://x/y.jpg' })));
    await chk('v98 ' + c + ': eklenen fotoğraf sonra değişmez', H(f('a', 'f1', { ph: 'https://x/z.jpg' }))); await chk('v98 ' + c + ': fotoğraf silinemez', H(f('a', 'f3', { ph: '' }))); await chk('v98 ' + c + ': fotoğraflı gönderide arka plan değişmez', H(f('a', 'f3', { bg: 'mavi' })));
    await chk('v98 ' + c + ': mera gönderisine fotoğraf yok', H(f('a', 'f4', { ph: 'https://x/y.jpg' }))); await chk('v98 ' + c + ': fotoğrafsız yalnız arka plan yok', H(f('a', 'f5', { bg: 'mavi' })));
  }
  await chk('sahibi açıklama ve etiketi değiştirir', E(ed('a', { note: 'yeni', tg: ['b'], tu: ['b'] }))); await chk('etiketler boşaltılabilir', E(ed('a', { note: '', tg: [], tu: [] })));
  await chk('sahibi konum ve av bilgisini değiştirir', E(ed('a', { loc: 'yok', reg: 'Bölge', rg: deleteField(), lat: deleteField(), lon: deleteField(), fish: 'Çipura', len: 32, w: 0, bait: '—', sc: null, cd: null, cx: {}, cid: 'k3' }))); await chk('arkadaş gönderisi de düzenlenir', E(ed('a', { note: 'yeni' }, 'fposts')));
  await chk('başkası düzenleyemez', H(ed('b', { note: 'x' }))); await chk('okuyan arkadaş düzenleyemez', H(ed('b', { note: 'x' }, 'fposts')));
  for (const [k, v] of [['ph', 'y'], ['card', 'y'], ['bg', 'mavi'], ['ts', ST()], ['uid', 'b'], ['u', 'b'], ['lk', 900], ['cm', 900], ['k', 'm']]) await chk('düzenlemede ' + k + ' değişmez', H(ed('a', { note: 'z', [k]: v })));
  await chk('düzenlemede görünürlük değişmez', H(ed('a', { rd: ['a', 'b', 'c'] }, 'fposts'))); await chk('düzenlemede uzun açıklama yok', H(ed('a', { note: 'x'.repeat(301) }))); await chk('düzenlemede uzun tür yok', H(ed('a', { fish: 'x'.repeat(41) })));
  await chk('bildirimler sıralı okunur', E(getDocs(query(collection(D('b'), 'ntf'), where('t', '==', 'b'), orderBy('ts', 'desc'), limit(200))))); await chk('kendi bildirimini siler', E(deleteDoc(doc(D('b'), 'ntf/n9')))); await chk('başkasınınkini silemez', H(deleteDoc(doc(D('c'), 'ntf/n'))));
  await chk('dokunulan bildirimler', E(setDoc(doc(D('a'), 'prefs/a'), { rd: { lk_p1_b: 5 }, rb: 3, ts: ST() }, { merge: true }))); await chk('dokunulanlar harita olmalı', H(setDoc(doc(D('a'), 'prefs/a'), { rd: 'x' }, { merge: true }))); await chk('rb sayı olmalı', H(setDoc(doc(D('a'), 'prefs/a'), { rb: 'x' }, { merge: true }))); await chk('dokunulanlar sınırsız büyüyemez', H(setDoc(doc(D('a'), 'prefs/a'), { rd: Object.fromEntries(Array.from({ length: 401 }, (_, i) => ['k' + i, i])) }, { merge: true }))); await chk('başkasının dokunduğu yazılamaz', H(setDoc(doc(D('b'), 'prefs/a'), { rd: { x: 1 } }, { merge: true })));
  await chk('okundu bilgisi', E(setDoc(doc(D('a'), 'prefs/a'), { ns: Date.now(), ts: ST() }, { merge: true }))); await chk('okundu bilgisi sayı olmalı', H(setDoc(doc(D('a'), 'prefs/a'), { ns: 'x' }, { merge: true })));

  console.log('— 5. kullanıcı adları');
  const ara = (d, n) => getDocs(query(collection(d, 'usernames'), orderBy(documentId()), startAt('a'), ...(n ? [limit(n)] : []))), YOK = t.unauthenticatedContext().firestore();
  await chk('girişsiz tek ad sorulur', E(getDoc(doc(YOK, 'usernames/a')))); await chk('girişli arama', E(ara(D('a'), 10)));
  await chk('girişsiz liste yok', H(ara(YOK, 10))); await chk('sınırsız liste yok', H(ara(D('a'), 0)));
  const ad = (u, yeni, eski) => W(u, (b, d) => { if (eski) b.delete(doc(d, 'usernames/' + eski)); b.set(doc(d, 'usernames/' + yeni.toLowerCase()), { uid: u }); b.set(doc(d, 'users/' + u), { uname: yeni, updatedAt: ST() }, { merge: true }); });
  await chk('yeni hesap kaydı', E(setDoc(doc(D('z1'), 'users/z1'), { name: '', photo: '', age: 'adult', lang: 'tr', createdAt: ST(), updatedAt: ST() }, { merge: true })));
  await chk('ilk ad alınır', E(ad('z1', 'Olta Bir'))); await chk('ad değişir, eskisi bırakılır', E(ad('z1', 'oltaiki', 'olta bir')));
  await chk('yalnız harf büyüklüğü değişir', E(setDoc(doc(D('z1'), 'users/z1'), { uname: 'OltaIki', updatedAt: ST() }, { merge: true }))); await chk('dil/yaş kaydı', E(setDoc(doc(D('z1'), 'users/z1'), { age: 'adult', lang: 'en', updatedAt: ST() }, { merge: true })));
  await chk('eskisini bırakmadan ikinci ad yok', H(ad('z1', 'oltauc'))); await chk('profile yazmadan ad ayrılmaz', H(setDoc(doc(D('z1'), 'usernames/oltadort'), { uid: 'z1' })));
  await chk('adı boşaltıp yenisi alınamaz', H(setDoc(doc(D('z1'), 'users/z1'), { uname: '' }, { merge: true }))); await chk('adı bırakmadan hesap kaydı silinmez', H(deleteDoc(doc(D('z1'), 'users/z1'))));
  await chk('hesap silme', E(W('z1', (b, d) => { b.delete(doc(d, 'usernames/oltaiki')); b.delete(doc(d, 'users/z1')); }))); await chk('adsız hesap silme', E(deleteDoc(doc(D('y2'), 'users/y2'))));

  /* v90 */
  await chk('fotoğraf adresi oluştururken yazılamaz', H(setDoc(doc(D('y2'), 'pub/y2'), { ...P, uname: '', ph: 'https://x.y/z.jpg' }))); await chk('fotoğraf adresi istemciden yazılamaz', H(setDoc(doc(D('a'), 'pub/a'), { ...P, ph: 'https://x.y/z.jpg' }, { merge: true })));
  await chk('nk oluştururken yazılamaz', H(setDoc(doc(D('y2'), 'pub/y2'), { ...P, uname: '', nk: ['ab'] }))); await chk('nk istemciden yazılamaz', H(setDoc(doc(D('a'), 'pub/a'), { ...P, nk: ['ab'] }, { merge: true })));
  await t.withSecurityRulesDisabled(c => updateDoc(doc(c.firestore(), 'pub/a'), { nk: ['al', 'ali'], ph: 'https://x.y/z.jpg' })); await chk('nk ve fotoğraf varken profil güncellenir', E(setDoc(doc(D('a'), 'pub/a'), { ...P, k: 12 }, { merge: true })));
  await chk('ada göre arama', E(getDocs(query(collection(D('b'), 'pub'), where('nk', 'array-contains', 'al'), limit(50))))); await chk('girişsiz ada göre arama yok', H(getDocs(query(collection(YOK, 'pub'), where('nk', 'array-contains', 'al'), limit(50)))));
  await chk('e-posta izni kaydı', E(setDoc(doc(D('a'), 'prefs/a'), { em: true, ts: ST() }, { merge: true }))); await chk('e-posta izni açık/kapalı olmalı', H(setDoc(doc(D('a'), 'prefs/a'), { em: 'x' }, { merge: true }))); await chk('başkasının izni yazılamaz ve okunamaz', H(setDoc(doc(D('b'), 'prefs/a'), { em: false }, { merge: true }))); await chk('izin okunamaz', H(getDoc(doc(D('b'), 'prefs/a'))));
  await chk('deneme sayacı kapalı', H(setDoc(doc(D('a'), 'mailq/a'), { d: '', n: 0 }))); await chk('sayaç okunamaz', H(getDoc(doc(D('a'), 'mailq/a')))); await chk('sunucu kaydı kapalı', H(setDoc(doc(D('a'), 'srv/nk'), { n: 1 })));

  /* v93: meralar, ekipmanlar, kanca */
  const SU = (u, p, v) => setDoc(doc(D(u), p), v), me1 = o => ({ lat: 36.8, lon: 30, nm: 'Koy', nt: '', at: 5, up: 10, ...o }), ge = o => ({ k: 'rod', br: 'Daiwa', len: '420', up: 10, ...o });
  await chk('mera kaydı', E(SU('a', 'users/a/meras/m1', me1()))); await chk('mera değişir', E(SU('a', 'users/a/meras/m1', me1({ nm: 'Yeni', up: 20 })))); await chk('eski değişiklik yenisini ezemez', H(SU('a', 'users/a/meras/m1', me1({ up: 15 }))));
  await chk('başkasının merası okunmaz', H(getDoc(doc(D('b'), 'users/a/meras/m1')))); await chk('başkasına mera yazılmaz', H(SU('b', 'users/a/meras/m2', me1()))); await chk('girişsiz mera okunmaz', H(getDoc(doc(YOK, 'users/a/meras/m1'))));
  await chk('kendi meraları listelenir', E(getDocs(collection(D('a'), 'users/a/meras')))); await chk('başkasınınki listelenmez', H(getDocs(collection(D('b'), 'users/a/meras'))));
  for (const [ad, o] of [['fazla alan', { x: 1 }], ['uzun ad', { nm: 'x'.repeat(101) }], ['uzun not', { nt: 'x'.repeat(401) }], ['geçersiz konum', { lat: 91 }], ['konum yazı olamaz', { lon: '30' }], ['an yazı olamaz', { up: 'x' }]]) await chk('mera: ' + ad + ' yok', H(SU('a', 'users/a/meras/m3', me1({ up: 1, ...o }))));
  await chk('mera: uzun kimlik yok', H(SU('a', 'users/a/meras/' + 'm'.repeat(41), me1())));
  await chk('silindi işareti', E(SU('a', 'users/a/meras/m1', { del: true, up: 30 }))); await chk('silinen eski kayıtla geri gelmez', H(SU('a', 'users/a/meras/m1', me1({ up: 25 })))); await chk('silindi işaretine ek alan yok', H(SU('a', 'users/a/meras/m1', { del: true, up: 40, nm: 'x' }))); await chk('hesap silinirken kayıt silinir', E(deleteDoc(doc(D('a'), 'users/a/meras/m1'))));
  await chk('ekipman kaydı', E(SU('a', 'users/a/gear/rod_1', ge()))); await chk('yem kaydı', E(SU('a', 'users/a/gear/bait_x', { k: 'bait', v: 'Karides', up: 1 }))); await chk('set kaydı', E(SU('a', 'users/a/gear/set_1', { k: 'set', nm: 'Surf', rod: '1', reel: '2', line: '3', lid: '4', up: 1 }))); await chk('ekipman silindi işareti', E(SU('a', 'users/a/gear/rod_1', { del: true, up: 11 })));
  for (const [ad, o] of [['bilinmeyen tür', { k: 'x' }], ['fazla alan', { foto: 'x' }], ['uzun yazı', { br: 'x'.repeat(101) }], ['sayı yazılmaz', { len: 420 }]]) await chk('ekipman: ' + ad + ' yok', H(SU('a', 'users/a/gear/rod_9', ge(o))));
  await chk('başkasının ekipmanı okunmaz', H(getDoc(doc(D('b'), 'users/a/gear/rod_1')))); await chk('başkasına ekipman yazılmaz', H(SU('b', 'users/a/gear/rod_2', ge())));
  await t.withSecurityRulesDisabled(async c => { const d = c.firestore(); await setDoc(doc(d, 'wallet/a'), { b: 20, t: 20, d: '', n: 0 }); await setDoc(doc(d, 'wallet/a/aw/1'), { a: 10 }); await setDoc(doc(d, 'gift/x'), { neu: true }); await setDoc(doc(d, 'cfg/kanca'), { all: 10 }); });
  await chk('kendi cüzdanı okunur', E(getDoc(doc(D('a'), 'wallet/a')))); await chk('kendi ödül kaydı okunur', E(getDoc(doc(D('a'), 'wallet/a/aw/1')))); await chk('olmayan ödül kaydı sorulabilir', E(getDoc(doc(D('a'), 'wallet/a/aw/2'))));
  await chk('başkasının cüzdanı okunmaz', H(getDoc(doc(D('b'), 'wallet/a')))); await chk('başkasının ödülü okunmaz', H(getDoc(doc(D('b'), 'wallet/a/aw/1')))); await chk('cüzdan sahibi de yazamaz', H(SU('a', 'wallet/a', { b: 999, t: 999 }))); await chk('cüzdan değiştirilemez', H(updateDoc(doc(D('a'), 'wallet/a'), { b: 999 }))); await chk('cüzdan silinemez', H(deleteDoc(doc(D('a'), 'wallet/a')))); await chk('cüzdan açılamaz', H(SU('c', 'wallet/c', { b: 1, t: 1 }))); await chk('ödül kaydı yazılamaz', H(SU('a', 'wallet/a/aw/3', { a: 10 }))); await chk('ödül kaydı silinemez', H(deleteDoc(doc(D('a'), 'wallet/a/aw/1'))));
  await chk('hediye kaydı okunmaz', H(getDoc(doc(D('a'), 'gift/x')))); await chk('hediye kaydı yazılmaz', H(SU('a', 'gift/x', {}))); await chk('hediye kaydı silinmez', H(deleteDoc(doc(D('a'), 'gift/x')))); await chk('kanca ayarı okunur', E(getDoc(doc(D('a'), 'cfg/kanca')))); await chk('kanca ayarı yazılamaz', H(SU('a', 'cfg/kanca', { all: 1000 })));
  /* --- v97: gönderi mesajı ve "Haber ver" --- */
  await srv(async d => { await setDoc(doc(d, 'fposts/f97'), { uid: 'a', rd: ['a', 'b'] }); await setDoc(doc(d, 'fposts/f98'), { uid: 'c', rd: ['b', 'c'] }); });
  const po = o => ({ x: 'Levrek', k: 'post', pid: 'p', pc: 'posts', ...o }), mp = (ad, f, k, o) => chk(ad, f(addDoc(M(k), m(k, 'b', o))));
  await mp('gönderi mesajı', E, 'a', po()); await mp('kimliksiz gönderi mesajı yok', H, 'a', { k: 'post', pc: 'posts' }); await mp('koleksiyonsuz yok', H, 'a', { k: 'post', pid: 'p' }); await mp('bozuk kimlik yok', H, 'a', po({ pid: 'p/x' })); await mp('uydurma koleksiyon yok', H, 'a', po({ pc: 'users' }));
  await mp('özel gönderi, ikisi de görebiliyorsa gider', E, 'a', po({ pid: 'f97', pc: 'fposts' })); await chk('göremeyecek kişiye gitmez', H(addDoc(M('a'), m('a', 'c', po({ pid: 'f97', pc: 'fposts' }))))); await mp('göremediği gönderiyi gönderemez', H, 'a', po({ pid: 'f98', pc: 'fposts' })); await mp('olmayan özel gönderi gitmez', H, 'a', po({ pid: 'yok', pc: 'fposts' }));
  await mp('düz mesaja gönderi alanı eklenemez', H, 'a', { pid: 'p', pc: 'posts' }); await chk('18 yaş altına gönderi gitmez', H(addDoc(M('a'), m('a', 'k', po()))));
  const he = o => ({ f: 'Minekop', l: 57, u: 'cem', at: Date.now(), sc: 84, cx: { hr: 7.5, p: 1013, dp: -1, ws: 14, wh: .5, sst: 18, ph: .3 }, ...o }), HB = o => ({ pr: true, pu: 0, tz: 'Europe/Istanbul', lang: 'tr', up: 1, L: { a: he() }, ...o });
  const n5 = n => Object.fromEntries([...Array(n)].map((_, i) => ['e' + i, he()]));
  await chk('takip kaydı', E(setDoc(doc(D('a'), 'hab/a'), HB()))); await chk('beş av', E(updateDoc(doc(D('a'), 'hab/a'), HB({ L: n5(5) })))); await chk('altıncı av yok', H(updateDoc(doc(D('a'), 'hab/a'), { L: n5(6) })));
  await chk('kendi kaydını okur', E(getDoc(doc(D('a'), 'hab/a')))); await chk('başkası okuyamaz', H(getDoc(doc(D('b'), 'hab/a')))); await chk('başkası yazamaz', H(updateDoc(doc(D('b'), 'hab/a'), { L: {} }))); await chk('listelenemez', H(getDocs(collection(D('b'), 'hab'))));
  await chk('sonuç uyduramaz', H(updateDoc(doc(D('a'), 'hab/a'), { R: { L: [] } }))); await chk('sonuçla açamaz', H(setDoc(doc(D('b'), 'hab/b'), HB({ R: { L: [] } })))); await srv(d => updateDoc(doc(d, 'hab/a'), { R: { L: [{ e: 'a' }] } }));
  await chk('sonuç varken listeyi değiştirir', E(updateDoc(doc(D('a'), 'hab/a'), HB({ L: n5(2) })))); await chk('sonucu silemez', H(updateDoc(doc(D('a'), 'hab/a'), { R: deleteField() }))); await chk('beşinci bozuksa yok', H(updateDoc(doc(D('a'), 'hab/a'), { L: { ...n5(4), z: he({ cx: { hr: 'x' } }) } })));
  await chk('fazla alan yok', H(updateDoc(doc(D('a'), 'hab/a'), { L: { a: he({ z: 1 }) } }))); await chk('uzun yazı yok', H(updateDoc(doc(D('a'), 'hab/a'), { L: { a: he({ f: 'x'.repeat(41) }) } }))); await chk('ileri tarihli av yok', H(updateDoc(doc(D('a'), 'hab/a'), { L: { a: he({ at: Date.now() + 9e8 }) } })));
  await chk('sunucu kaydı kapalı', H(getDoc(doc(D('a'), 'habs/a')))); await chk('sunucu kaydı yazılmaz', H(setDoc(doc(D('a'), 'habs/a'), {}))); await chk('hesap silerken kendi kaydını siler', E(deleteDoc(doc(D('a'), 'hab/a'))));
  await t.cleanup(); console.log('SONUC', ok); process.exit(ok ? 0 : 1);
})();
