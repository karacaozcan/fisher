/* Bluehook bildirim sunucusu (v80, Node 22)
   - Uygulama kapalıyken telefon bildirimi (FCM, yalnız veri mesajı; APK kendi kanalında gösterir)
   - Sosyal: yeni mesaj, arkadaşlık isteği ve kabulü, yeni takipçi, gönderiye beğeni ve yorum, yorumuna cevap
   - Hikayeler: beğeni, yanıt (Mesajlar'a düşer), 24 saat sonunda silme
   - v88: etiket bildirimi, Bildirimler listesi kayıtları (ntf), mesaj isteği, arkadaş olunca karşılıklı takip, takipçi sayıları,
     asıl içerik silinince "Hikayene ekle" ile paylaşılanların silinmesi
   - v89: Bildirimler listesine düşen her şey ntf kaydıdır ve kullanıcı silene kadar kalır; gönderi düzenlenince yalnız yeni etiketlenene bildirim
   - v90: ada göre arama için kelime başları (pub.nk), tam e-postayla arama (findMail; adres hiçbir yere yazılmaz, yanıtta dönmez)
   - v91: profil fotoğrafının küçük kopyası (pub.ph, avatars/{uid}/), yalnız Google hesabındaki fotoğraftan
   - Sert hava uyarısı (herkese): bulunduğu yer ve ~30 km içindeki meralar; bir gün önce (yerel 19:00) ve aynı gün (yerel 07:00);
     birden fazla gün sürecekse süresi yazılır. Keşfet'e/topluluğa hiçbir şey yazılmaz.
   - v99: gönderinin ülke kodu (posts.cc, Keşfet'teki ülke filtresi); uygulama yazar, yazılmamışsa sunucu doldurur
   - v97: mesajda gönderi paylaşma; "Haber ver" (habAlerts): takip edilen avın şartları kullanıcının meralarında yeniden oluşunca bildirim */
const { onDocumentCreated, onDocumentUpdated, onDocumentDeleted } = require('firebase-functions/v2/firestore');
const { onSchedule } = require('firebase-functions/v2/scheduler');
const { onCall, HttpsError } = require('firebase-functions/v2/https');
const { setGlobalOptions } = require('firebase-functions/v2');
const admin = require('firebase-admin');
const crypto = require('crypto');
const SC = require('./score');
const UL = require('./ulke');

admin.initializeApp();
const db = admin.firestore();
const REGION = process.env.BH_REGION || 'europe-west3';
setGlobalOptions({ region: REGION, maxInstances: 5, memory: '256MiB' });

/* ---------- metinler ---------- */
const TX = {
  tr: {
    fr: 'Arkadaşlık isteği', frB: n => n + ' seni arkadaş olarak eklemek istiyor',
    fa: 'Arkadaşlık kabul edildi', faB: n => n + ' arkadaşlık isteğini kabul etti',
    fo: 'Yeni takipçi', foB: n => n + ' seni takip etmeye başladı',
    lk: 'Gönderin beğenildi', lkB: n => n + ' gönderini beğendi',
    cm: 'Gönderine yorum', cmB: (n, x) => n + ': ' + x,
    rp: 'Yorumuna cevap', rpB: (n, x) => n + ' yorumuna cevap verdi' + (x ? ': ' + x : ''),
    sl: 'Hikayen beğenildi', slB: n => n + ' hikayeni beğendi', srB: x => 'hikayene yanıt verdi: ' + x,
    mn: 'Yorumda senden bahsedildi', mnB: (n, x) => n + ' yorumunda senden bahsetti: ' + x,
    tp: 'Bir gönderide etiketlendin', tpB: n => n + ' seni bir gönderide etiketledi',
    ts: 'Bir hikayede etiketlendin', tsB: n => n + ' seni hikayesinde etiketledi',
    rq: 'Yeni mesaj isteği', rqB: n => n + ' sana mesaj göndermek istiyor',
    post: 'Gönderi paylaştı', mera: 'Mera paylaştı', someone: 'Bir kullanıcı',
    wx: 'Sert hava uyarısı', today: 'Bugün', tomorrow: 'Yarın',
    here: 'bulunduğun bölgede', atMera: m => m + ' merasında',
    expect: (w, where, what) => w + ' ' + where + ' ' + what + ' bekleniyor',
    cont: (where, what) => where + ' ' + what + ' bugün de sürüyor',
    wind: 'rüzgâr', gust: 'hamleler', thunder: 'gök gürültülü sağanak',
    lasts: (n, a, b) => n + ' gün sürecek (' + a + '–' + b + ')', atLeast: (n, a) => 'en az ' + n + ' gün sürecek (' + a + '’dan itibaren)',
    until: d => d + ' gününe kadar sürecek',
    care: 'Denize ve göle çıkmadan önce dikkatli ol.',
    days: ['Pazar', 'Pazartesi', 'Salı', 'Çarşamba', 'Perşembe', 'Cuma', 'Cumartesi'],
    lv: ['sakin', 'esinti', 'hafif rüzgâr', 'tatlı rüzgâr', 'orta şiddette rüzgâr', 'sert rüzgâr', 'kuvvetli rüzgâr', 'fırtınamsı rüzgâr', 'fırtına', 'kuvvetli fırtına', 'tam fırtına', 'şiddetli fırtına', 'kasırga'],
    bf: ' bofor',
    hb: 'Benzer şartlar', hb1: (n, d, s) => n + ': ' + d.toLocaleLowerCase('tr') + ' ' + s + ' benzer şartlar bekleniyor', hbN: (d, n) => d + ' ' + n + ' meranda benzer şartlar var',
    hx: 'Takip süresi doldu', hxB: e => (e.u ? e.u + ', ' : '') + e.f + ' avındaki şartlar 60 günde oluşmadı'
  },
  en: {
    fr: 'Friend request', frB: n => n + ' wants to add you as a friend',
    fa: 'Friend request accepted', faB: n => n + ' accepted your friend request',
    fo: 'New follower', foB: n => n + ' started following you',
    lk: 'Your post was liked', lkB: n => n + ' liked your post',
    cm: 'New comment', cmB: (n, x) => n + ': ' + x,
    rp: 'Reply to your comment', rpB: (n, x) => n + ' replied to your comment' + (x ? ': ' + x : ''),
    sl: 'Your story was liked', slB: n => n + ' liked your story', srB: x => 'replied to your story: ' + x,
    mn: 'You were mentioned', mnB: (n, x) => n + ' mentioned you in a comment: ' + x,
    tp: 'You were tagged in a post', tpB: n => n + ' tagged you in a post',
    ts: 'You were tagged in a story', tsB: n => n + ' tagged you in their story',
    rq: 'New message request', rqB: n => n + ' wants to send you a message',
    post: 'Shared a post', mera: 'Shared a spot', someone: 'Someone',
    wx: 'Severe weather warning', today: 'Today', tomorrow: 'Tomorrow',
    here: 'in your area', atMera: m => 'at ' + m,
    expect: (w, where, what) => w + ' ' + what + ' expected ' + where,
    cont: (where, what) => what + ' continues today ' + where,
    wind: 'wind', gust: 'gusts', thunder: 'thunderstorms',
    lasts: (n, a, b) => 'lasting ' + n + ' days (' + a + '–' + b + ')', atLeast: (n, a) => 'lasting at least ' + n + ' days (from ' + a + ')',
    until: d => 'lasting until ' + d,
    care: 'Take care before going out on the water.',
    days: ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'],
    lv: ['calm', 'light air', 'light breeze', 'gentle breeze', 'moderate breeze', 'fresh breeze', 'strong breeze', 'near gale', 'gale', 'strong gale', 'storm', 'violent storm', 'hurricane'],
    bf: ' Bft',
    hb: 'Similar conditions', hb1: (n, d, s) => n + ': similar conditions expected ' + d.toLowerCase() + ' ' + s, hbN: (d, n) => d + ': similar conditions at ' + n + ' of your spots',
    hx: 'Tracking ended', hxB: e => 'The conditions of ' + (e.u ? e.u + '’s catch' : 'your catch') + ' didn’t occur within 60 days'
  }
};
const L = lang => TX[lang === 'en' ? 'en' : 'tr'];
const cut = (s, n) => { s = String(s || '').replace(/\s+/g, ' ').trim(); return s.length > n ? s.slice(0, n - 1) + '…' : s; };

/* ---------- yardımcılar ---------- */
async function tokenOf(uid) {
  if (!uid) return null;
  const d = await db.doc('tokens/' + uid).get();
  return d.exists && d.data().t ? d.data() : null;
}
async function blocked(a, b) {
  if (!a || !b) return false;
  const [x, y] = await Promise.all([db.doc('blocks/' + a + '_' + b).get(), db.doc('blocks/' + b + '_' + a).get()]);
  return x.exists || y.exists;
}
async function nameOf(uid) {
  try { const d = await db.doc('pub/' + uid).get(); if (d.exists) { const p = d.data(); return p.uname || p.name || ''; } } catch (e) {}
  return '';
}
/* data-only mesaj: APK (FirebaseMessagingService) bildirimi kendi simgesi ve kanalıyla gösterir */
async function push(uid, title, body, tag, go) {
  const tk = await tokenOf(uid);
  if (!tk) return false;
  try {
    await admin.messaging().send({
      token: tk.t,
      data: { t: cut(title, 80), b: cut(body, 240), tag: String(tag || 'bh').slice(0, 60), go: String(go || '') },
      android: { priority: 'high', ttl: 24 * 3600 * 1000 }
    });
    return true;
  } catch (e) {
    const c = e && (e.code || (e.errorInfo && e.errorInfo.code)) || '';
    if (/registration-token-not-registered|invalid-registration-token|invalid-argument/.test(c)) {
      try { await db.doc('tokens/' + uid).update({ t: admin.firestore.FieldValue.delete() }); } catch (x) {}
    }
    console.warn('push', uid, c);
    return false;
  }
}
async function social(to, from, title, body, tag, go) {
  if (!to || to === from) return;
  if (await blocked(to, from)) return;
  await push(to, title, body, tag, go);
}

const now = () => admin.firestore.FieldValue.serverTimestamp();
/* Bildirimler listesine kayıt (uygulama içi). id sabit: olay iki kez gelse de tek kayıt */
async function note(id, t, f, k, extra) {
  if (!t || !f || t === f || await blocked(t, f)) return;
  const p = await db.doc('pub/' + f).get(), a = p.exists ? p.data() : {};
  await db.doc('ntf/' + id).set({ t, f, u: a.uname || '', n: a.name || '', k, ts: now(), ...extra });
}
async function areFr(a, b) {
  const [x, y] = await Promise.all([db.doc('freq/' + a + '_' + b).get(), db.doc('freq/' + b + '_' + a).get()]);
  return (x.exists && x.data().st === 'a') || (y.exists && y.data().st === 'a');
}
/* f'nin t'ye yazdığı mesaj istek mi? (uygulamadaki chReq ile aynı: arkadaş değil, t onu takip etmiyor, kabul etmemiş, ona hiç yazmamış; hikaye yanıtı doğrudan Mesajlar'a düşer) */
async function isReq(f, t) {
  if (await areFr(f, t)) return false;
  const [fo, pr, bk] = await Promise.all([db.doc('follows/' + t + '_' + f).get(), db.doc('prefs/' + t).get(),
    db.collection('msgs').where('p', '==', f < t ? f + '_' + t : t + '_' + f).limit(300).get()]);
  if (fo.exists || (pr.exists && (pr.data().acp || []).includes(f))) return false;
  return !bk.docs.some(d => d.data().f === t || d.data().k === 'st');
}

/* ---------- sosyal tetikleyiciler ---------- */
exports.onMsg = onDocumentCreated('msgs/{id}', async ev => {
  const m = ev.data && ev.data.data(); if (!m) return;
  /* kişi başına tek satır: yeni mesaj gelince aynı satır tazelenir */
  await note('ms_' + m.f + '_' + m.t, m.t, m.f, 'ms', m.k === 'st' ? { s: 1, x: cut(m.x, 140), im: m.si || '' } : {});
  if (m.q) return; /* q: hikaye sahibi telefon bildirimini kapatmış */
  const tk = await tokenOf(m.t); if (!tk) return; const T = L(tk.lang);
  const who = await nameOf(m.f) || T.someone;
  if (m.k !== 'st' && await isReq(m.f, m.t)) { await social(m.t, m.f, T.rq, T.rqB(who), 'msg' + m.f, 'msg:' + m.f); return; }
  const body = m.k === 'st' ? T.srB(m.x) : m.k ? (m.k === 'post' ? T.post : T.mera) + (m.x ? ' · ' + m.x : '') : m.x;
  await social(m.t, m.f, who, body, 'msg' + m.f, 'msg:' + m.f);
});

exports.onFreqNew = onDocumentCreated('freq/{id}', async ev => {
  const r = ev.data && ev.data.data(); if (!r || r.st !== 'p') return;
  await note('fr_' + ev.params.id, r.t, r.f, 'fr');
  const tk = await tokenOf(r.t); const T = L(tk && tk.lang);
  await social(r.t, r.f, T.fr, T.frB(r.fn || r.fu || T.someone), 'fr' + ev.params.id, 'fr');
});

/* istek geri alınınca ya da reddedilince satırı da kalkar */
exports.onFreqDel = onDocumentDeleted('freq/{id}', async ev => {
  const r = ev.data && ev.data.data(); if (r && r.st === 'p') await db.doc('ntf/fr_' + ev.params.id).delete();
});

exports.onFreqAcc = onDocumentUpdated('freq/{id}', async ev => {
  const a = ev.data.before.data(), b = ev.data.after.data();
  if (!a || !b || a.st === 'a' || b.st !== 'a') return;
  await note('fa_' + ev.params.id, b.f, b.t, 'fa');
  const tk = await tokenOf(b.f); const T = L(tk && tk.lang);
  await social(b.f, b.t, T.fa, T.faB(b.tn || b.tu || T.someone), 'fa' + ev.params.id, 'fr');
  /* arkadaş olunca karşılıklı takip (a: otomatik, "yeni takipçi" bildirimi gitmez) */
  const A = { f: b.f, t: b.t, fn: b.fn || '', fu: b.fu || '', tn: b.tn || '', tu: b.tu || '', ts: now(), a: 1 };
  const B = { f: b.t, t: b.f, fn: b.tn || '', fu: b.tu || '', tn: b.fn || '', tu: b.fu || '', ts: now(), a: 1 };
  await Promise.all([A, B].map(x => db.doc('follows/' + x.f + '_' + x.t).create(x).catch(e => { if (e.code !== 6) console.warn('takip', e.code); })));
});

/* takipçi ve takip sayısı: pub/{uid}.fi, fo (profilde görünür) */
async function cntFo(uid) {
  if (!uid) return;
  const C = db.collection('follows'), [a, b] = await Promise.all([C.where('t', '==', uid).count().get(), C.where('f', '==', uid).count().get()]);
  await db.doc('pub/' + uid).update({ fi: a.data().count, fo: b.data().count }).catch(() => {});
}
/* ada göre arama: adın kelimelerinin 2-12 harflik başları (uygulamadaki unameNorm/nmW ile aynı sadeleştirme) */
const nkNorm = x => String(x || '').replace(/[İIı]/g, 'i').replace(/[Şş]/g, 's').replace(/[Ğğ]/g, 'g').replace(/[Üü]/g, 'u').replace(/[Öö]/g, 'o').replace(/[Çç]/g, 'c')
  .toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g, '');
const nkOf = name => { const o = new Set(); for (const w of nkNorm(name).split(/[^\p{L}\p{N}]+/u)) { const c = Array.from(w); for (let i = 2; i <= Math.min(12, c.length); i++) o.add(c.slice(0, i).join('')); } return [...o].slice(0, 60); };
exports.nkOf = nkOf;
/* değişmediyse yazılmaz; yoksa kendi yazdığı kayıt işlevi yeniden tetikler */
async function setNk(uid, d) { const nk = nkOf(d && d.name); if (d && JSON.stringify(d.nk || null) !== JSON.stringify(nk)) await db.doc('pub/' + uid).update({ nk }).catch(e => { if (e && e.code !== 5) throw e; }); }
/* profil fotoğrafı: Google hesabındaki fotoğrafın 192 px kopyası. Kaynak hesabın kendi Google kaydıdır; uygulamadan yazılan adres kullanılmaz.
   Dosya adı kaynağa bağlıdır: fotoğraf değişince yeni ad yazılır, eskisi silinir. */
const BUCKET = 'kanca-62393.firebasestorage.app';
const avDrop = async (uid, keep) => { const [L] = await admin.storage().bucket(BUCKET).getFiles({ prefix: 'avatars/' + uid + '/' }); await Promise.all(L.filter(f => f.name !== keep).map(f => f.delete({ ignoreNotFound: true }))); };
const avSrc = u => { const g = u && (u.providerData || []).find(p => p.providerId === 'google.com'), s = String(g && g.photoURL || '');
  if (!/^https:\/\/lh\d+\.googleusercontent\.com\/[\w\-./=]+$/.test(s)) return '';
  return /\/s\d+-c\//.test(s) ? s.replace(/\/s\d+-c\//, '/s192-c/') : s.replace(/=[\w-]*$/, '') + '=s192-c'; };
exports.avSrc = avSrc;
async function setAv(uid, d) {
  const [u, us] = await Promise.all([admin.auth().getUser(uid).catch(e => { if (e && e.code === 'auth/user-not-found') return null; throw e; }), db.doc('users/' + uid).get()]);
  /* 18 yaş altının (ve yaşı bilinmeyenin) fotoğrafı yayınlanmaz, varsa silinir */
  const src = us.exists && us.data().age === 'adult' ? avSrc(u) : '', cur = d && d.ph || '', ref = db.doc('pub/' + uid);
  const h = src ? crypto.createHash('sha256').update(src).digest('hex') : '', name = 'avatars/' + uid + '/' + h.slice(0, 16) + '.jpg';
  if (h && cur.includes(encodeURIComponent(name))) return;
  let buf = null, type = '';
  if (src) {
    const r = await fetch(src, { signal: AbortSignal.timeout(15e3) });
    type = String(r.headers.get('content-type') || '');
    if (r.ok) { buf = Buffer.from(await r.arrayBuffer()); if (!/^image\/(jpeg|png|webp)/.test(type) || !buf.length || buf.length > 1048576) buf = null; }
    else if (r.status !== 404 && r.status !== 403 && r.status !== 410) throw new Error('foto ' + r.status); /* geçici hata: eskisi kalır, sonraki açılışta yeniden denenir */
  }
  /* önce dosya, sonra adres silinir: yarıda kalırsa yeniden denemede yapılacak iş görünür kalır */
  if (!buf) { await avDrop(uid); if (cur) await ref.update({ ph: admin.firestore.FieldValue.delete() }).catch(e => { if (e && e.code !== 5) throw e; }); return; }
  const tok = crypto.createHash('sha256').update('t' + src).digest('hex').slice(0, 32);
  await admin.storage().bucket(BUCKET).file(name).save(buf, { resumable: false, metadata: { contentType: type, cacheControl: 'private, max-age=3600', metadata: { firebaseStorageDownloadTokens: tok } } });
  /* indirirken yaş değişmiş olabilir: yayınlarken yeniden bakılır */
  const ok = await db.runTransaction(async t => {
    const [a, p] = [await t.get(db.doc('users/' + uid)), await t.get(ref)]; if (!p.exists) return false;
    const y = a.exists && a.data().age === 'adult';
    t.update(ref, { ph: y ? 'https://firebasestorage.googleapis.com/v0/b/' + BUCKET + '/o/' + encodeURIComponent(name) + '?alt=media&token=' + tok : admin.firestore.FieldValue.delete() });
    return y;
  });
  await avDrop(uid, ok ? name : '');
}
const av = (uid, d) => setAv(uid, d).catch(e => console.error('foto', uid, e && (e.code || e.message)));
const tms = d => d && d.ts && d.ts.toMillis ? d.ts.toMillis() : d && d.ts || 0;
/* v91'den önceki profiller bir kez doldurulur (stClean içinden) */
async function avFill() {
  const m = await db.doc('srv/av').get(); if (m.exists) return;
  const q = await db.collection('pub').get();
  for (const d of q.docs) await av(d.id, d.data());
  await db.doc('srv/av').set({ n: q.docs.length, ts: admin.firestore.FieldValue.serverTimestamp() });
}
/* yaş kaydı oluşunca ya da değişince fotoğraf da açılır ya da silinir */
const avAge = async uid => { const p = await db.doc('pub/' + uid).get(); if (p.exists) await setAv(uid, p.data()); else await avDrop(uid); };
/* ---------- kanca (v93) ----------
   wallet/{uid}: b bakiye, t toplam kazanılan (unvan buna göre), d gün (UTC), n o gün kanca kazandıran paylaşım.
   wallet/{uid}/aw/{cid}: o avın ödülü verildi (a: miktar; günlük sınır dolduysa 0). gift/{özet}: hediye verildi.
   Bütün değerler cfg/kanca kaydındadır (konsoldan değişir, uygulama güncellemesi gerekmez); kayıt yoksa KN geçerlidir. */
const KN = { all: 10, fr: 5, day: 3, neu: 20, pro: 40, proOn: false };
async function knCfg() {
  const s = await db.doc('cfg/kanca').get(), x = s.exists ? s.data() : {}, o = { ...KN };
  for (const k of ['all', 'fr', 'day', 'neu', 'pro']) if (Number.isInteger(x[k]) && x[k] >= 0 && x[k] <= 1000) o[k] = x[k];
  o.proOn = x.proOn === true; return o;
}
const utcDay = () => new Date().toISOString().slice(0, 10);
const wOf = s => { const w = s.exists ? s.data() : {}, d = utcDay(); return { b: w.b || 0, t: w.t || 0, d, n: w.d === d ? w.n || 0 : 0 }; };
/* herkesin gördüğü unvan (pub.k) cüzdandan gelir; uygulamadan yazılan değer düzeltilir */
async function setK(uid, d) {
  const w = await db.doc('wallet/' + uid).get(), k = w.exists ? w.data().t || 0 : 0;
  if (d === undefined) { const p = await db.doc('pub/' + uid).get(); d = p.exists ? p.data() : null; }
  if (d && d.k !== k) await db.doc('pub/' + uid).update({ k }).catch(e => { if (e && e.code !== 5) throw e; });
}
/* paylaşım ödülü: aynı av bir kez, günde ilk KN.day; olay iki kez gelse de tek ödül */
async function shareGain(col, d) {
  if (!d || d.k !== 'c' || typeof d.uid !== 'string' || typeof d.cid !== 'string' || !/^[\w-]{1,40}$/.test(d.cid) || /^__.*__$/.test(d.cid)) return; /* __x__ Firestore'da ayrılmış ad: yazılamaz, boşuna yeniden denenir */
  const c = await knCfg(), wr = db.doc('wallet/' + d.uid), ar = db.doc('wallet/' + d.uid + '/aw/' + d.cid);
  await db.runTransaction(async t => {
    const [u, a, s] = [await t.get(db.doc('users/' + d.uid)), await t.get(ar), await t.get(wr)];
    if (!u.exists || a.exists) return; /* silinen hesaba cüzdan açılmaz */
    const w = wOf(s), g = w.n < c.day ? (col === 'fposts' ? c.fr : c.all) : 0;
    t.set(ar, { a: g, ts: now() });
    t.set(wr, { b: w.b + g, t: w.t + g, d: w.d, n: w.n + (g ? 1 : 0), ts: now() });
  });
  await setK(d.uid);
}
exports.onGainP = onDocumentCreated({ document: 'posts/{pid}', retry: true }, ev => shareGain('posts', ev.data && ev.data.data()));
exports.onGainF = onDocumentCreated({ document: 'fposts/{pid}', retry: true }, ev => shareGain('fposts', ev.data && ev.data.data()));
/* hediye: hesap başına bir kez. Hesap silinip aynı adresle yeniden açılınca tekrar verilmez; adresin kendisi değil yalnız özeti saklanır.
   'pro' yalnız Google Play'de doğrulanmış satın almada çağrılacak; ödeme sistemi gelene kadar cfg/kanca proOn kapalıdır. */
const giftKeys = (uid, mail) => {
  let [a, b] = String(mail || '').toLowerCase().split('@');
  if (b === 'gmail.com' || b === 'googlemail.com') { a = a.split('+')[0].replace(/\./g, ''); b = 'gmail.com'; }
  return ['u:' + uid].concat(b ? ['e:' + a + '@' + b] : []).map(x => crypto.createHash('sha256').update('kanca-hediye|' + x).digest('hex'));
};
async function giveGift(uid, kind) {
  const c = await knCfg(), g = kind === 'pro' ? (c.proOn ? c.pro : 0) : kind === 'neu' ? c.neu : 0; if (!g) return 0;
  const u = await admin.auth().getUser(uid).catch(e => { if (e && e.code === 'auth/user-not-found') return null; throw e; }); if (!u) return 0;
  const R = giftKeys(uid, u.email).map(k => db.doc('gift/' + k)), wr = db.doc('wallet/' + uid);
  /* doğrulanmamış adres: başkasının adresiyle açılan hesap onun hediyesini yakmasın. Bekler, doğrulanınca giftWait verir */
  if (!u.emailVerified) { if (kind === 'neu') { const s = await R[0].get(); await R[0].set({ ...(s.exists ? s.data() : {}), wait: true }); } return 0; }
  const ok = await db.runTransaction(async t => {
    const us = await t.get(db.doc('users/' + uid)), s = await t.get(wr), G = []; for (const r of R) G.push(await t.get(r));
    if (!us.exists || G.some(x => x.exists && x.data()[kind])) return false;
    const w = wOf(s); t.set(wr, { ...w, b: w.b + g, t: w.t + g, ts: now() });
    R.forEach((r, i) => t.set(r, { ...(G[i].exists ? G[i].data() : {}), [kind]: true }));
    return true;
  });
  await setK(uid);
  return ok ? g : 0;
}
exports.giveGift = giveGift;
/* uygulama açılışında: adresi sonradan doğrulanan yeni üyenin bekleyen hediyesi */
async function giftWait(uid) {
  const r = db.doc('gift/' + giftKeys(uid)[0]), s = await r.get(); if (!s.exists || s.data().wait !== true) return;
  const u = await admin.auth().getUser(uid).catch(() => null); if (!u || !u.emailVerified) return;
  await giveGift(uid, 'neu'); await r.update({ wait: false });
}
exports.onUserNew = onDocumentCreated({ document: 'users/{uid}', retry: true }, async ev => { await giveGift(ev.params.uid, 'neu'); await avAge(ev.params.uid); });
exports.onUserUpd = onDocumentUpdated({ document: 'users/{uid}', retry: true }, async ev => { const a = ev.data.before.data(), b = ev.data.after.data(); if (a && b && a.age !== b.age) await avAge(ev.params.uid); });
exports.onPub = onDocumentCreated('pub/{uid}', ev => { const d = ev.data && ev.data.data(); return Promise.all([cntFo(ev.params.uid), setNk(ev.params.uid, d), setK(ev.params.uid, d), av(ev.params.uid, d)]); });
exports.onPubUpd = onDocumentUpdated('pub/{uid}', async ev => { const d = ev.data.after.data(), o = ev.data.before && ev.data.before.data(); if (!d) return; await setNk(ev.params.uid, d); await setK(ev.params.uid, d); if (d.fi == null) await cntFo(ev.params.uid);
  /* uygulama her açılışta ts yazar; sunucunun kendi yazdıkları ts'yi değiştirmez */
  if (tms(d) !== tms(o)) { await giftWait(ev.params.uid).catch(e => console.error('hediye', e && e.code)); await av(ev.params.uid, d); } });
/* v90'dan önceki profiller bir kez doldurulur (stClean içinden) */
async function nkFill() {
  const m = await db.doc('srv/nk').get(); if (m.exists) return;
  const q = await db.collection('pub').get();
  for (const d of q.docs) await setNk(d.id, d.data()).catch(e => console.error('nk', d.id, e && e.code)); // bozuk bir kayıt diğerlerini durdurmaz
  await db.doc('srv/nk').set({ n: q.docs.length, ts: admin.firestore.FieldValue.serverTimestamp() });
}

/* tam e-posta ile kişi bulma. Yalnız "e-posta adresimle bulunabileyim" (prefs.em) açık ve e-postası doğrulanmış kişi döner.
   Bulunamadı, kapalı ve engelli aynı yanıtı verir; adres ne yazılır, ne loglanır, ne döner. Günde en çok 20 deneme (mailq, yalnız sunucu). */
const MAIL_N = 20;
exports.findMail = onCall({ cors: ['https://karacaozcan.github.io'] }, async rq => {
  const me = rq.auth && rq.auth.uid; if (!me) throw new HttpsError('unauthenticated', 'giriş');
  if (!rq.auth.token || !rq.auth.token.email_verified) throw new HttpsError('failed-precondition', 'doğrulama');
  const e = String(rq.data && rq.data.e || '').trim().toLowerCase();
  if (e.length > 200 || !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(e)) throw new HttpsError('invalid-argument', 'adres');
  const day = new Date().toISOString().slice(0, 10), ref = db.doc('mailq/' + me);
  await db.runTransaction(async t => {
    const s = await t.get(ref), q = s.exists ? s.data() : {}, n = q.d === day ? q.n : 0;
    if (n >= MAIL_N) throw new HttpsError('resource-exhausted', 'günlük sınır');
    t.set(ref, { d: day, n: n + 1 });
  });
  const u = await admin.auth().getUserByEmail(e).catch(x => { if (x && x.code === 'auth/user-not-found') return null; throw new HttpsError('internal', 'arama'); });
  if (!u || u.uid === me || !u.emailVerified || u.disabled) return { r: null };
  const [pr, a, b, pb] = await Promise.all(['prefs/' + u.uid, 'blocks/' + me + '_' + u.uid, 'blocks/' + u.uid + '_' + me, 'pub/' + u.uid].map(k => db.doc(k).get()));
  if (!pr.exists || pr.data().em !== true || a.exists || b.exists || !pb.exists) return { r: null };
  return { r: { uid: u.uid, u: pb.data().uname || '', n: pb.data().name || '' } };
});
exports.onFollowDel = onDocumentDeleted('follows/{id}', async ev => { const r = ev.data && ev.data.data(); if (r) await Promise.all([cntFo(r.f), cntFo(r.t)]); });

exports.onFollow = onDocumentCreated('follows/{id}', async ev => {
  const r = ev.data && ev.data.data(); if (!r) return;
  await Promise.all([cntFo(r.f), cntFo(r.t)]);
  if (r.a) return;
  await note('fo_' + ev.params.id, r.t, r.f, 'fo');
  const tk = await tokenOf(r.t); const T = L(tk && tk.lang);
  await social(r.t, r.f, T.fo, T.foB(r.fn || r.fu || T.someone), 'fo' + r.f, 'fol');
});

async function onLike(col, pid, liker) {
  const p = await db.doc(col + '/' + pid).get(); if (!p.exists) return;
  const owner = p.data().uid; if (!owner || owner === liker) return;
  await note('lk_' + col + '_' + pid + '_' + liker, owner, liker, 'lk', { pid, col, im: p.data().ph || p.data().card || '' });
  const tk = await tokenOf(owner); const T = L(tk && tk.lang);
  await social(owner, liker, T.lk, T.lkB(await nameOf(liker) || T.someone), 'lk' + pid, 'post:' + pid);
}
exports.onLikeP = onDocumentCreated('posts/{pid}/likes/{uid}', ev => onLike('posts', ev.params.pid, ev.params.uid));
exports.onLikeF = onDocumentCreated('fposts/{pid}/likes/{uid}', ev => onLike('fposts', ev.params.pid, ev.params.uid));

/* "@kullanıcıadı ..." ile başlayan yorum kime cevap? Uygulamadaki cmThread ile aynı eşleme: gönderiye yorum yazmış adlar içinde
   en uzun eşleşen (adlarda boşluk olabilir). list: yeniden eskiye [{uid, u}]. Bulunamazsa null. */
function replyTo(x, list) {
  x = String(x || ''); if (x[0] !== '@') return null;
  const lx = x.toLowerCase(); let best = null;
  for (const c of list) {
    const u = String(c.u || '').replace(/[^a-z0-9_ ]/gi, '').slice(0, 20), la = '@' + u.toLowerCase();
    if (!c.uid || !u || (best && u.length <= best.u.length)) continue;
    if (lx === la || lx.startsWith(la + ' ')) best = { uid: c.uid, u };
  }
  return best && { uid: best.uid, text: x.slice(best.u.length + 1).trim() };
}

/* yorumdaki @kullanıcıadı'lar (adlarda boşluk olabilir, en uzun eşleşen): yalnız yazanın arkadaşı sayılır, en çok 5 kişi */
async function mentions(x, from) {
  const out = [], R = /(^|[^a-z0-9_@.])@([a-z0-9_]+(?: [a-z0-9_]+){0,5})/gi; let m, n = 0;
  while ((m = R.exec(String(x || ''))) && n++ < 5) {
    const w = m[2].toLowerCase().split(' '); R.lastIndex = m.index + m[1].length + 1 + w[0].length;
    for (let i = w.length; i > 0; i--) {
      const u = w.slice(0, i).join(' '); if (u.length < 3 || u.length > 20) continue;
      const d = await db.doc('usernames/' + u).get(), uid = d.exists && d.data().uid; if (!uid) continue;
      if (uid !== from && !out.includes(uid) && await areFr(uid, from)) out.push(uid);
      break;
    }
  }
  return out;
}

async function onCmt(col, pid, cid, c) {
  if (!c) return;
  const p = await db.doc(col + '/' + pid).get(); if (!p.exists) return;
  const owner = p.data().uid, who = c.u || await nameOf(c.uid);
  /* cevap: yalnız cevap verilen kişiye */
  let re = null;
  if (String(c.x || '')[0] === '@') {
    const prev = await db.collection(col + '/' + pid + '/cmts').orderBy('ts', 'desc').limit(200).get();
    re = replyTo(c.x, prev.docs.filter(d => d.id !== cid).map(d => d.data()));
  }
  if (re && re.uid !== c.uid) {
    const tk = await tokenOf(re.uid); const T = L(tk && tk.lang);
    await social(re.uid, c.uid, T.rp, T.rpB(who || T.someone, cut(re.text, 140)), 'rp' + pid, 'cmt:' + pid);
    await note('rp_' + col + '_' + pid + '_' + cid, re.uid, c.uid, 'rp', { pid, col, cid, x: cut(re.text, 140), im: p.data().ph || '' });
  }
  /* yorumda etiketlenen arkadaşlara: bir yorumda kişiye tek bildirim; "Sadece arkadaşlar" gönderisini göremeyene ve gönderi sahibiyle engelli olana gitmez */
  const men = [], rd = p.data().rd;
  for (const u of await mentions(c.x, c.uid)) {
    if ((re && re.uid === u) || (col === 'fposts' && u !== owner && !(Array.isArray(rd) && rd.includes(u))) || (u !== owner && await blocked(u, owner))) continue;
    men.push(u);
    const tk = await tokenOf(u); const T = L(tk && tk.lang);
    await social(u, c.uid, T.mn, T.mnB(who || T.someone, cut(c.x, 140)), 'mn' + pid, 'cmt:' + pid + ':' + cid);
    await note('mn_' + col + '_' + pid + '_' + cid + '_' + u, u, c.uid, 'mn', { pid, col, cid, x: cut(c.x, 140), im: p.data().ph || '' });
  }
  /* gönderi sahibine yorum bildirimi (cevap ya da etiket zaten ona gittiyse ikinci kez gitmez) */
  if (owner && owner !== c.uid && !(re && re.uid === owner) && !men.includes(owner)) {
    const tk = await tokenOf(owner); const T = L(tk && tk.lang);
    await social(owner, c.uid, T.cm, T.cmB(who || T.someone, cut(c.x, 140)), 'cm' + pid, 'cmt:' + pid);
    await note('cm_' + col + '_' + pid + '_' + cid, owner, c.uid, 'cm', { pid, col, cid, x: cut(c.x, 140), im: p.data().ph || '' });
  }
}
exports.onCmtP = onDocumentCreated('posts/{pid}/cmts/{cid}', ev => onCmt('posts', ev.params.pid, ev.params.cid, ev.data && ev.data.data()));
exports.onCmtF = onDocumentCreated('fposts/{pid}/cmts/{cid}', ev => onCmt('fposts', ev.params.pid, ev.params.cid, ev.data && ev.data.data()));

/* ---------- etiketler (v88) ---------- */
/* gönderide aynı kişiye bir kez, bir gönderiden en çok 20 kişiye etiket bildirimi gider: etiketi kaldırıp yeniden eklemek bildirim yağdıramaz.
   Kayıt tagd koleksiyonunda; uygulama okuyamaz ve yazamaz (kurallarda yok, yani kapalı). */
async function firstTag(col, pid, uid) {
  const n = (await db.collection('tagd').where('pid', '==', pid).where('col', '==', col).count().get()).data().count;
  if (n >= 20) return false;
  try { await db.doc('tagd/' + col + '_' + pid + '_' + uid).create({ col, pid, t: uid }); return true; }
  catch (e) { if (e.code === 6) return false; throw e; }
}
async function tagNote(k, id, d, extra) {
  const go = k === 'tp' ? 'post:' + id : 'sto:' + id;
  for (const uid of [...new Set(Array.isArray(d.tg) ? d.tg : [])].slice(0, 10)) {
    if (typeof uid !== 'string' || uid === d.uid) continue;
    /* "Sadece arkadaşlar" ve hikaye: içeriği göremeyene bildirim gitmez */
    if (Array.isArray(d.rd) && !d.rd.includes(uid)) continue;
    if (k === 'tp' && !(await firstTag(extra.col, id, uid))) continue;
    const tk = await tokenOf(uid); const T = L(tk && tk.lang), n = d.u || await nameOf(d.uid) || T.someone;
    await note(k + '_' + (extra.col ? extra.col + '_' : '') + id + '_' + uid, uid, d.uid, k, extra);
    await social(uid, d.uid, T[k], T[k + 'B'](n), k + id, go);
  }
}
/* v99: ülke kodu. Yalnız iki harf yazılır; şehir, bölge ya da koordinat yazılmaz. Sıra: gönderideki yer, günlükteki avın yeri, Türkiye bölgesi, kişinin son konumu. Bulunamazsa yazılmaz (yalnız "Tüm dünya"da görünür) */
const ccOk = c => typeof c === 'string' && /^[A-Z]{2}$/.test(c);
async function ccSet(pid, d) {
  if (!d || ccOk(d.cc) || typeof d.uid !== 'string' || !d.uid) return;
  const at = x => x && typeof x.lat === 'number' && typeof x.lon === 'number' ? UL.ccOf(x.lat, x.lon) : '';
  const rd = async p => { const g = await db.doc(p).get(); return g.exists ? g.data() : null; };
  let c = at(d);
  if (!c && typeof d.cid === 'string' && /^[\w-]{1,40}$/.test(d.cid) && !/^__.*__$/.test(d.cid)) { const k = await rd('users/' + d.uid + '/catches/' + d.cid); if (k && !k.noloc) c = at(k); }
  if (!c && d.rg) c = 'TR';
  if (!c) c = at(await rd('tokens/' + d.uid));
  if (c) await db.doc('posts/' + pid).update({ cc: c }).catch(e => { if (!e || e.code !== 5) throw e; });
}
exports.onPostCc = onDocumentCreated('posts/{pid}', ev => ccSet(ev.params.pid, ev.data && ev.data.data()));
/* v99'dan önceki gönderiler bir kez doldurulur (stClean içinden); hata olanlar için en çok 5 kez denenir */
async function ccFill() {
  const m = await db.doc('srv/cc').get(), o = m.exists ? m.data() : { k: 0, e: 1 }; if (!o.e || o.k >= 5) return;
  const q = await db.collection('posts').get(); let e = 0;
  for (const d of q.docs) await ccSet(d.id, d.data()).catch(x => { e++; console.error('ülke', d.id, x && (x.code || x.message)); });
  await db.doc('srv/cc').set({ n: q.docs.length, e, k: o.k + 1, ts: admin.firestore.FieldValue.serverTimestamp() });
}
const onPostNew = (col, pid, d) => d && tagNote('tp', pid, d, { pid, col, im: d.ph || '' });
exports.onPostNewP = onDocumentCreated('posts/{pid}', ev => onPostNew('posts', ev.params.pid, ev.data && ev.data.data()));
exports.onPostNewF = onDocumentCreated('fposts/{pid}', ev => onPostNew('fposts', ev.params.pid, ev.data && ev.data.data()));
exports.onStNew = onDocumentCreated('stories/{sid}', async ev => {
  const d = ev.data && ev.data.data(); if (d) await tagNote('ts', ev.params.sid, d, { sid: ev.params.sid, fr: d.fr === true, im: d.ph || '' });
});
/* gönderi düzenlenince: yalnız yeni etiketlenene bildirim gider, etiketi kaldırılanın satırı silinir (beğeni/yorum sayısı değişince iş yapılmaz) */
async function onPostUpd(col, pid, ev) {
  const T0 = d => [...new Set(d && Array.isArray(d.tg) ? d.tg : [])].filter(u => typeof u === 'string' && u);
  const d = ev.data.after.data(), a = T0(ev.data.before.data()), b = T0(d); if (!d) return;
  await Promise.all(a.filter(u => !b.includes(u)).map(u => dropAll(db.collection('ntf').where('pid', '==', pid).where('col', '==', col).where('t', '==', u).where('k', '==', 'tp'))));
  const add = b.filter(u => !a.includes(u));
  if (add.length) await tagNote('tp', pid, { ...d, tg: add }, { pid, col, im: d.ph || '' });
}
exports.onPostUpdP = onDocumentUpdated('posts/{pid}', ev => onPostUpd('posts', ev.params.pid, ev));
exports.onPostUpdF = onDocumentUpdated('fposts/{pid}', ev => onPostUpd('fposts', ev.params.pid, ev));
async function dropAll(q) {
  for (let i = 0; i < 50; i++) {
    const sn = await q.limit(400).get(); if (!sn.docs.length) return;
    const b = db.batch(); sn.docs.forEach(d => b.delete(d.ref)); await b.commit();
  }
}
/* asıl gönderi ya da hikaye silinince: ondan paylaşılan hikayeler ve bildirim kayıtları da silinir */
/* kimlikleri kullanıcı seçebildiği için yalnız silinen kaydın koleksiyonuna ait satırlar silinir (aynı kimlikli başka kayıt etkilenmesin) */
const dropStories = (k, id) => dropAll(db.collection('stories').where('sh.id', '==', id).where('sh.k', '==', k));
async function onPostDel(col, pid) {
  if (col === 'posts') await dropStories('p', pid); /* "Sadece arkadaşlar" gönderisi hikayeye eklenemez */
  for (const c of ['ntf', 'tagd']) await dropAll(db.collection(c).where('pid', '==', pid).where('col', '==', col));
}
/* hesap silinince: kendi listesi ve başkalarının listesindeki satırları da silinir (kayıtlar artık kendiliğinden silinmiyor) */
exports.onUserDel = onDocumentDeleted('users/{uid}', async ev => {
  /* meralar ve ekipmanlar uygulamada da silinir; burada kalan olursa o da gider */
  for (const k of ['meras', 'gear']) await dropAll(db.collection('users/' + ev.params.uid + '/' + k));
  await db.recursiveDelete(db.doc('wallet/' + ev.params.uid)); await db.doc('wallet/' + ev.params.uid).delete();
  for (const k of ['hab', 'habs']) await db.doc(k + '/' + ev.params.uid).delete();
  for (const k of ['t', 'f']) await dropAll(db.collection('ntf').where(k, '==', ev.params.uid));
  await dropAll(db.collection('tagd').where('t', '==', ev.params.uid));
  await db.doc('pub/' + ev.params.uid).update({ ph: admin.firestore.FieldValue.delete() }).catch(() => {});
  await avDrop(ev.params.uid);
});
exports.onPostDelP = onDocumentDeleted('posts/{pid}', ev => onPostDel('posts', ev.params.pid));
exports.onPostDelF = onDocumentDeleted('fposts/{pid}', ev => onPostDel('fposts', ev.params.pid));

/* ---------- hikayeler ----------
   stories/{sid}: {uid, u, ts, ex (24 saat sonra), fr, rd: [görebilenler], rp: yanıt açık, nt: bildirim açık, ph: foto}
   v/{uid} görenler, l/{uid} beğenenler, r/{id} yanıtlar. Fotoğraf: stories/{uid}/{sid}.jpg */

exports.onStLike = onDocumentCreated('stories/{sid}/l/{uid}', async ev => {
  const { sid, uid } = ev.params, d = await db.doc('stories/' + sid).get(); if (!d.exists) return;
  const s = d.data();
  await note('sl_' + sid + '_' + uid, s.uid, uid, 'sl', { sid, im: s.ph || '' });
  if (s.nt === false) return;
  const tk = await tokenOf(s.uid); const T = L(tk && tk.lang);
  await social(s.uid, uid, T.sl, T.slB(await nameOf(uid) || T.someone), 'sl' + sid + uid, 'st');
});

/* yanıt: hikaye sahibinin Mesajlar'ına düşer; telefon bildirimini onMsg gönderir */
exports.onStReply = onDocumentCreated('stories/{sid}/r/{rid}', async ev => {
  const { sid, rid } = ev.params, r = ev.data && ev.data.data(); if (!r) return;
  const d = await db.doc('stories/' + sid).get(), s = d.exists ? d.data() : null;
  const x = String(r.x || '').trim().slice(0, 1000), f = r.uid, t = s && s.uid;
  const ok = s && x && f && f !== t && s.rp !== false && s.ex.toMillis() > Date.now() && (s.rd || []).includes(f) && !(await blocked(f, t));
  if (ok) {
    const [a, b] = await Promise.all([f, t].map(async u => { const p = await db.doc('pub/' + u).get(); return p.exists ? p.data() : {}; }));
    const m = { f, t, p: f < t ? f + '_' + t : t + '_' + f, k: 'st', x, sid, si: s.ph || '', ts: r.ts || admin.firestore.FieldValue.serverTimestamp(),
      fn: a.name || '', fu: a.uname || '', tn: b.name || '', tu: b.uname || '' };
    if (s.nt === false) m.q = true;
    await db.doc('msgs/st_' + rid).set(m); /* sabit ad: olay iki kez gelse de tek mesaj */
  }
  await ev.data.ref.delete();
});

/* hikaye silinince (elle ya da süresi dolunca) alt kayıtları ve fotoğrafı da silinir */
exports.onStDel = onDocumentDeleted({ document: 'stories/{sid}', retry: true }, async ev => {
  const s = ev.data && ev.data.data();
  await db.recursiveDelete(db.doc('stories/' + ev.params.sid));
  /* süresi dolmadan silindiyse: bu hikayeden "Hikayene ekle" ile paylaşılanlar da kalkar */
  if (s && s.ex && s.ex.toMillis() > Date.now()) { await dropStories('s', ev.params.sid); await dropAll(db.collection('ntf').where('sid', '==', ev.params.sid)); }
  if (s && s.uid) await admin.storage().bucket(BUCKET).file('stories/' + s.uid + '/' + ev.params.sid + '.jpg').delete({ ignoreNotFound: true });
});

/* saatte bir: süresi dolan hikayeler */
exports.stClean = onSchedule({ schedule: '17 * * * *', timeZone: 'Etc/UTC', timeoutSeconds: 300 }, async () => {
  await nkFill().catch(e => console.error('nk', e && e.code));
  await avFill().catch(e => console.error('foto', e && e.code));
  await ccFill().catch(e => console.error('ülke', e && e.code));
  /* kanca ayarları kaydı yoksa bir kez oluşturulur; sonra konsoldan değiştirilebilir */
  await db.doc('cfg/kanca').create({ ...KN }).catch(e => { if (e && e.code !== 6) console.error('cfg', e.code); });
  /* e-posta arama sayacı hesap kaydı silinince değil, günü geçince silinir; yoksa kayıt silinip sınır sıfırlanabilirdi */
  await dropAll(db.collection('mailq').where('d', '<', new Date().toISOString().slice(0, 10))).catch(e => console.error('mailq', e && e.code));
  for (let i = 0; i < 20; i++) {
    const q = await db.collection('stories').where('ex', '<=', new Date()).limit(400).get();
    if (!q.docs.length) return;
    const b = db.batch(); q.docs.forEach(d => b.delete(d.ref)); await b.commit();
  }
});

/* ---------- sert hava uyarısı ---------- */
/* Uygulamadaki bofor tablosuyla aynı eşikler (const BF). Kuvvetli rüzgâr = 39 km/s ve üstü, fırtına = 62 km/s ve üstü. */
const BF = [1, 6, 12, 20, 29, 39, 50, 62, 75, 89, 103, 118];
const bft = k => { let b = 0; while (b < 12 && k >= BF[b]) b++; return b; };
const sevDay = d => d && ((d.ws != null && d.ws >= 39) || (d.wg != null && d.wg >= 62) || (d.wc != null && d.wc >= 95));
exports.sevDay = sevDay;

function fmtW(k, u, T) {
  if (u === 'kn') return Math.round(k / 1.852) + ' kn';
  if (u === 'ms') return (Math.round(k / 3.6 * 10) / 10).toString().replace('.', ',') + ' m/s';
  if (u === 'bf') return bft(k) + T.bf;
  return Math.round(k) + (T === TX.en ? ' km/h' : ' km/s');
}

/* days: [{date:'YYYY-MM-DD', ws, wg, wc}] yerel günler, 0 = bugün. kind: 'same' | 'pre'. Gönderilecek metni ya da null döner. */
function wxText(days, kind, place, lang, unit, cont) {
  const T = L(lang);
  const start = kind === 'same' ? 0 : 1;
  if (!sevDay(days[start])) return null;
  if (kind === 'pre' && sevDay(days[0])) return null; /* olay zaten bugün başladı: sabah bildirildi */
  let n = 0; while (start + n < days.length && sevDay(days[start + n])) n++;
  const ev = days.slice(start, start + n);
  const ws = Math.max(...ev.map(d => d.ws || 0)), wg = Math.max(...ev.map(d => d.wg || 0)), th = ev.some(d => d.wc >= 95);
  const lvl = T.lv[Math.max(6, bft(ws))];
  const what = th && bft(ws) < 6 ? T.thunder : lvl + (th ? ' + ' + T.thunder : '');
  const where = place ? T.atMera(place) : T.here;
  const dn = s => T.days[new Date(s + 'T12:00:00Z').getUTCDay()];
  let head;
  if (kind === 'same' && cont) head = T.cont(where, what);
  else head = T.expect(kind === 'same' ? T.today : T.tomorrow, where, what);
  head = head.charAt(0).toUpperCase() + head.slice(1);
  let body = head + ': ' + T.wind + ' ' + fmtW(ws, unit, T) + (wg ? ', ' + T.gust + ' ' + fmtW(wg, unit, T) : '') + '.';
  if (n >= 2) {
    const open = start + n >= days.length;
    const ls = open ? T.atLeast(n, dn(ev[0].date)) : T.lasts(n, dn(ev[0].date), dn(ev[n - 1].date));
    body += ' ' + ls.charAt(0).toUpperCase() + ls.slice(1) + '.';
  }
  body += ' ' + T.care;
  return { title: T.wx, body, key: days[start].date + '_' + kind };
}
exports.wxText = wxText;

async function forecast(points) {
  const lat = points.map(p => p.lat.toFixed(3)).join(','), lon = points.map(p => p.lon.toFixed(3)).join(',');
  const url = 'https://api.open-meteo.com/v1/forecast?latitude=' + lat + '&longitude=' + lon +
    '&daily=wind_speed_10m_max,wind_gusts_10m_max,weather_code&forecast_days=4&timezone=auto&wind_speed_unit=kmh';
  const r = await fetch(url); if (!r.ok) throw new Error('open-meteo ' + r.status);
  let j = await r.json(); if (!Array.isArray(j)) j = [j];
  return j.map(x => (x.daily && x.daily.time || []).map((t, i) => ({ date: t, ws: x.daily.wind_speed_10m_max[i], wg: x.daily.wind_gusts_10m_max[i], wc: x.daily.weather_code[i] })));
}

const km = (a, b) => { const R = 6371, r = Math.PI / 180, dl = (b.lat - a.lat) * r, dn = (b.lon - a.lon) * r;
  const h = Math.sin(dl / 2) ** 2 + Math.cos(a.lat * r) * Math.cos(b.lat * r) * Math.sin(dn / 2) ** 2; return 2 * R * Math.asin(Math.sqrt(h)); };
exports.km = km;

const yd = s => { const d = new Date(s + 'T12:00:00Z'); d.setUTCDate(d.getUTCDate() - 1); return d.toISOString().slice(0, 10); };
async function wxUser(doc, kind) {
  const u = doc.data();
  if (!u.t || typeof u.lat !== 'number' || typeof u.lon !== 'number') return;
  const me = { n: '', lat: u.lat, lon: u.lon };
  const pts = [me];
  (Array.isArray(u.mr) ? u.mr : []).forEach(m => {
    if (m && typeof m.lat === 'number' && typeof m.lon === 'number' && km(me, m) <= 30 && pts.every(p => km(p, m) > 8)) pts.push({ n: cut(m.n, 40), lat: m.lat, lon: m.lon });
  });
  const F = await forecast(pts.slice(0, 6));
  let best = null;
  F.forEach((days, i) => {
    const x = wxText(days, kind, pts[i].n, u.lang, u.wu, Object.keys(u.wxs || {}).some(k => k.startsWith(yd(days[0].date))));
    if (!x) return;
    const s = Math.max(...days.slice(kind === 'same' ? 0 : 1, 3).map(d => d.ws || 0));
    if (!best || s > best.s + 5 || (i === 0 && s >= best.s - 5)) best = { ...x, s };
  });
  if (!best) return;
  const sent = u.wxs || {};
  if (sent[best.key]) return;
  if (await push(doc.id, best.title, best.body, 'wx' + best.key, 'wx')) {
    const keep = {}; Object.keys(sent).sort().slice(-6).forEach(k => keep[k] = sent[k]); keep[best.key] = Date.now();
    await doc.ref.update({ wxs: keep });
  }
}

/* Her saat başı: yerel saati 07 olanlara "bugün", 19 olanlara "yarın" kontrolü. u7 / u19 = o yerel saatin UTC karşılığı (uygulama yazar). */
exports.wxAlerts = onSchedule({ schedule: '3 * * * *', timeZone: 'Etc/UTC', timeoutSeconds: 540 }, async () => {
  const h = new Date().getUTCHours();
  for (const [field, kind] of [['u7', 'same'], ['u19', 'pre']]) {
    const qs = await db.collection('tokens').where(field, '==', h).get();
    for (const d of qs.docs) { try { await wxUser(d, kind); } catch (e) { console.warn('wx', d.id, e.message); } }
  }
});

/* ---------- "Haber ver" (v97) ----------
   hab/{uid}: uygulama yazar {pr Pro, pu Pro bitişi (0 süresiz), tz, lang, up, L: {kimlik: {f balık, l boy, u paylaşan, at, sc, cx}}}; R yalnız sunucu
     R: {L: [oluşan aralıklar], x: [süresi dolanlar]}
   habs/{uid}: yalnız sunucu (kuralda yok, kapalı): c son bakış, s {gün: gönderilen aşama}, o {kimlik: 1 (en az bir kez oluştu)}, g {mera: kıyı yönü ya da göl açıklığı} */
const HR = 36e5, HB_DAY = 60;
/* Özcan'ın onayladığı sınırlar; kendiliğinden gevşetilmez */
const HB = { ws: 3, wh: .2, sst: 2, ta: 2, p: 2, moon: 3, hr: 1, sc: 10 };
const near = (a, b, d) => typeof a === 'number' && typeof b === 'number' && Math.abs(a - b) <= d + 1e-6;
const trend = d => d <= -.5 ? -1 : d >= .5 ? 1 : 0;
/* büyüyen ve küçülen aynı görünüm bir sayılır; 29,53 günlük devir */
const moonD = (a, b) => { const f = p => Math.min(p, 1 - p); return Math.abs(f(a) - f(b)) * 29.53; };
const hrD = (a, b) => { const d = Math.abs(a - b) % 24; return Math.min(d, 24 - d); };
/* e: takip edilen av, w: meradaki saat {hr, ws, wh, sst, ta, p, dp, ph, sc, sea}. Hepsi tutmalı. */
function hbMatch(e, w) {
  const x = e.cx || {}, sea = typeof x.sst === 'number';
  return sea === !!w.sea && hrD(Math.floor(x.hr), w.hr) <= HB.hr && near(x.ws, w.ws, HB.ws) && near(x.p, w.p, HB.p)
    && typeof x.dp === 'number' && typeof w.dp === 'number' && trend(x.dp) === trend(w.dp)
    && typeof x.ph === 'number' && moonD(x.ph, w.ph) <= HB.moon && near(e.sc, w.sc, HB.sc)
    && (sea ? near(x.wh, w.wh, HB.wh) && near(x.sst, w.sst, HB.sst) : near(x.ta, w.ta, HB.ta));
}
exports.hbMatch = hbMatch;

/* kullanıcının yerel saati (tz bozuksa UTC) */
function tzOff(tz, t) {
  try { const p = {}; new Intl.DateTimeFormat('en-US', { timeZone: tz || 'UTC', hourCycle: 'h23', year: 'numeric', month: 'numeric', day: 'numeric', hour: 'numeric', minute: 'numeric' }).formatToParts(new Date(t)).forEach(x => p[x.type] = +x.value);
    return Date.UTC(p.year, p.month - 1, p.day, p.hour, p.minute) - Math.floor(t / 6e4) * 6e4; } catch (e) { return 0; }
}
const mins = (t, tz) => { const l = t + tzOff(tz, t); return Math.floor((l % 864e5) / 6e4); };
const quiet = (t, tz) => { const m = mins(t, tz); return m >= 23 * 60 || m < 450; };
/* gece kuralı: 23:00-07:30 arasına denk gelen bildirim aynı akşam 21:00'e alınır */
function hbDue(t, tz) { if (!quiet(t, tz)) return t; const m = mins(t, tz), k = m < 450 ? m + 180 : m - 21 * 60; return Math.floor(t / 6e4) * 6e4 - k * 6e4; }
exports.hbDue = hbDue;

/* hava, uygulamadaki getData ile aynı kaynak ve aynı işlem. Yerler toplu sorulur; dönen sıra sorulan sıradır. */
async function hbJson(u) { const r = await fetch(u); if (!r.ok) throw new Error('open-meteo ' + r.status); const j = await r.json(); return Array.isArray(j) ? j : [j]; }
async function hbWeather(P) {
  const q = 'latitude=' + P.map(p => p.lat).join(',') + '&longitude=' + P.map(p => p.lon).join(',');
  const [F, S] = await Promise.all([
    hbJson('https://api.open-meteo.com/v1/forecast?' + q + '&hourly=pressure_msl,wind_speed_10m,wind_direction_10m,temperature_2m,cloud_cover&past_days=1&forecast_days=3&timezone=auto&wind_speed_unit=kmh'),
    hbJson('https://marine-api.open-meteo.com/v1/marine?' + q + '&hourly=wave_height,wave_direction,sea_surface_temperature,ocean_current_velocity,ocean_current_direction&past_days=1&forecast_days=3&timezone=auto')]);
  if (F.length !== P.length || S.length !== P.length) throw new Error('open-meteo eksik yanıt');
  /* bir yerin hatası yalnız o yeri düşürür */
  return Promise.all(P.map((p, i) => (async () => {
    const f = F[i].hourly, m = S[i] && S[i].hourly, H = {}; let sea = false; if (!f) throw new Error('open-meteo boş');
    f.time.forEach((t, k) => { H[t] = { p: f.pressure_msl[k], ws: f.wind_speed_10m[k], wd: f.wind_direction_10m[k], t: f.temperature_2m[k], cc: f.cloud_cover[k] }; });
    if (m) m.time.forEach((t, k) => { const o = H[t]; if (!o) return; o.wh = m.wave_height[k]; o.sst = m.sea_surface_temperature[k]; o.cv = m.ocean_current_velocity[k]; o.cd = m.ocean_current_direction[k]; o.wvd = m.wave_direction[k]; if (o.sst != null) sea = true; });
    const D = { H, sea, RD: {}, fetch: null, off: F[i].utc_offset_seconds || 0, times: f.time };
    if (!sea) {
      const la = [], lo = []; [-.05, 0, .05].forEach(a => [-.05, 0, .05].forEach(b => { la.push(Math.max(-90, Math.min(90, p.lat + a)).toFixed(3)); lo.push(((p.lon + b + 540) % 360 - 180).toFixed(3)); }));
      let bm = -1, bx = null; (await hbJson('https://flood-api.open-meteo.com/v1/flood?latitude=' + la.join(',') + '&longitude=' + lo.join(',') + '&daily=river_discharge&past_days=7&forecast_days=7')).forEach(x => {
        const v = (x && x.daily && x.daily.river_discharge || []).filter(y => y != null), mn = v.length ? v.reduce((a, b) => a + b, 0) / v.length : -1; if (mn > bm) { bm = mn; bx = x; } });
      if (bx && bx.daily) bx.daily.time.forEach((t, k) => { const v = bx.daily.river_discharge[k]; if (v != null) D.RD[t] = v; });
    }
    return D;
  })().catch(e => { console.warn('haber yer', e.message); return null; })));
}
/* toplu istek reddedilirse yerler tek tek denenir: bozuk bir yer ötekileri durdurmasın */
async function hbWeatherAll(P) {
  try { return await hbWeather(P); } catch (e) {
    console.warn('haber hava', e.message); if (P.length < 2 || /429|5\d\d/.test(e.message)) return P.map(() => null);
    const R = []; for (const p of P) R.push((await hbWeather([p]).catch(() => [null]))[0]); return R;
  }
}
const hbPt = m => m.lat.toFixed(4) + ',' + m.lon.toFixed(4);
/* kıyı yönü / göl açıklığı değişmez: mera başına bir kez sorulur, habs'ta saklanır */
async function hbGround(m, D, g) {
  const k = hbPt(m); let v = g[m.id]; if (!v || v.k !== k || v.sea !== D.sea) {
    v = { k, sea: D.sea }; if (D.sea) { const c = await SC.coastInfo(m.lat, m.lon); if (!c) throw new Error('kıyı'); v.n = c.n; } else v.f = await SC.lakeFetch(m.lat, m.lon);
    g[m.id] = v; }
  return v;
}
/* meradaki eşleşen aralıklar: şimdiden sonraki 36 saat; art arda saatler tek aralık olur */
function hbFind(E, m, D, gr, t0) {
  SC.zone(D.off); const H = {}; Object.keys(D.H).forEach(k => { H[k] = { ...D.H[k] }; if (D.sea) SC.curEst(H[k], { n: gr.n }); });
  const X = { ...D, H, fetch: gr.f || null }, out = [], open = {};
  for (const s of D.times) {
    const hr = +s.slice(11, 13), a = Date.parse(s + ':00Z') - D.off * 1000; if (a <= t0 || a > t0 + 36 * HR) continue;
    let w = null;
    for (const k of Object.keys(E)) {
      if (hrD(Math.floor((E[k].cx || {}).hr), hr) > HB.hr) continue;
      if (!w) { const d = new SC.LD(a), r = SC.hourScore(d, X, m.lat, m.lon), o = r.o, v = SC.WV(X, o); w = { hr, ws: o.ws, wh: D.sea ? o.wh : v && v.v, sst: o.sst, ta: o.t, p: o.p, dp: r.dp, ph: SC.solunar(d, m.lat, m.lon).ill.phase, sc: r.score, sea: D.sea }; }
      if (!hbMatch(E[k], w)) continue;
      const q = open[k], dst = hrD(Math.floor(E[k].cx.hr), hr), val = () => { const z = {}; ['ws', 'wh', 'sst', 'ta', 'p', 'dp'].forEach(n => { if (typeof w[n] === 'number') z[n] = Math.round(w[n] * 100) / 100; }); return { ...z, sc: w.sc }; };
      if (q && q.b === a) { q.b = a + HR; if (dst < q._d) { Object.assign(q, val()); q._d = dst; } }
      else out.push(open[k] = { e: k, m: m.id, nm: cut(m.nm, 60), a, b: a + HR, off: D.off, ...val(), _d: dst });
    }
  }
  return out.map(({ _d, ...w }) => w);
}
exports.hbFind = hbFind;
const hbDayOf = w => new Date(w.a + w.off * 1000).toISOString().slice(0, 10);
const hbWhen = (w, T, t) => { const n = Math.round((Date.parse(hbDayOf(w)) - Date.parse(new Date(t + w.off * 1000).toISOString().slice(0, 10))) / 864e5); return n <= 0 ? T.today : n === 1 ? T.tomorrow : T.days[new Date(w.a + w.off * 1000).getUTCDay()]; };
const hbSpan = w => [w.a, w.b].map(x => new Date(x + w.off * 1000).toISOString().slice(11, 16)).join('–');

/* bu saatte bakmak gerekiyor mu: son bakıştan beri bir bildirim zamanı geçtiyse, yeni av eklendiyse ya da gece ertelenen varsa */
function hbLook(E, M, st, tz, t) {
  const c = st.c || 0; if (!c || st.w && !quiet(t, tz) || Object.values(E).some(e => e.at > c)) return true;
  for (const m of M) for (const e of Object.values(E)) for (let d = 0; d < 3; d++) for (const h of [-1, 0, 1]) {
    const off = st.g && st.g[m.id] && st.g[m.id].off != null ? st.g[m.id].off * 1000 : tzOff(tz, t), l0 = Math.floor((t + off) / 864e5) * 864e5 - off, a = l0 + d * 864e5 + (Math.floor(e.cx.hr) + h) * HR;
    if (a > t) for (const q of [24, 12]) { const x = hbDue(a - q * HR, tz); if (x > c && x <= t) return true; }
  }
  return false;
}
exports.hbLook = hbLook;
/* iş sürerken hesap silindiyse kayıt yeniden oluşturulmaz (onUserDel ikisini de siler) */
const hbSave = (uid, st) => db.runTransaction(async x => { const g = await x.get(db.doc('hab/' + uid)); if (!g.exists) return false; x.set(db.doc('habs/' + uid), st); return true; });

/* t: şimdiki an. WX: aynı saatte aynı yer ikinci kez istenmesin diye bütün kullanıcılar için ortak */
async function habRun(t) {
  const q = await db.collection('hab').where('pr', '==', true).get(), J = [], WX = {};
  for (const d of q.docs) {
    try {
      const h = d.data(); if (h.pu && h.pu < t) continue; const uid = d.id, tz = h.tz, T = L(h.lang);
      let E = {}; Object.keys(h.L || {}).forEach(k => { const e = h.L[k]; if (e && e.cx && typeof e.cx.hr === 'number') E[k] = e; });
      const s0 = await db.doc('habs/' + uid).get(), st = s0.exists ? { ...s0.data() } : {}; st.g = { ...st.g }; st.s = { ...st.s }; st.o = { ...st.o };
      /* 60 gün dolunca kapanır; hiç oluşmadıysa haber verilir */
      const old = quiet(t, tz) ? [] : Object.keys(E).filter(k => E[k].at + HB_DAY * 864e5 <= t);
      if (old.length) {
        const no = old.filter(k => !st.o[k]), R = { L: ((h.R || {}).L || []).filter(w => !old.includes(w.e)), x: [...((h.R || {}).x || []), ...no.map(k => ({ k, f: String(E[k].f || '').slice(0, 40), u: String(E[k].u || '').slice(0, 20), t }))].slice(-5) };
        await db.runTransaction(async x => { const g = await x.get(db.doc('hab/' + uid)); if (!g.exists) return; const N = { ...(g.data().L || {}) }; old.forEach(k => delete N[k]); x.update(db.doc('hab/' + uid), { L: N, R }); });
        h.R = R; for (const k of no) await push(uid, T.hx, T.hxB(E[k]), 'hbx' + k, 'hb'); old.forEach(k => { delete E[k]; delete st.o[k]; }); if (!await hbSave(uid, st)) continue;
      }
      if (!Object.keys(E).length) { if (h.R && h.R.L && h.R.L.length) await db.doc('hab/' + uid).update({ R: { ...h.R, L: [] } }); continue; }
      const M = (await db.collection('users/' + uid + '/meras').get()).docs.map(x => ({ id: x.id, ...x.data() })).filter(m => !m.del && Math.abs(m.lat) <= 90 && Math.abs(m.lon) <= 180).slice(0, 60);
      if (!hbLook(E, M, st, tz, t)) continue;
      M.forEach(m => { WX[hbPt(m)] = null; }); J.push({ uid, h, tz, T, E, M, st });
    } catch (e) { console.warn('haber', d.id, e.message); }
  }
  const K = Object.keys(WX);
  for (let i = 0; i < K.length; i += 50) {
    const P = K.slice(i, i + 50).map(k => { const [a, b] = k.split(',').map(Number); return { lat: a, lon: b }; });
    (await hbWeatherAll(P)).forEach((x, n) => { WX[K[i + n]] = x; });
  }
  for (const { uid, h, tz, T, E, M, st } of J) {
    try {
      let W = [], bad = false; const g = {};
      for (const m of M) { const D = WX[hbPt(m)]; if (!D) { bad = true; continue; }
        try { const v = await hbGround(m, D, st.g); v.off = D.off; g[m.id] = v; W.push(...hbFind(E, m, D, v, t)); } catch (e) { bad = true; console.warn('haber mera', e.message); } }
      st.g = g;
      W.sort((a, b) => a.a - b.a); const Y = {}; W.forEach(w => (Y[hbDayOf(w)] = Y[hbDayOf(w)] || []).push(w));
      /* gün başına tek bildirim: aşama o günün ilk aralığına göre (1: bir gün önce, 2: 12 saat önce) */
      const vis = [], send = []; st.w = false;
      for (const y of Object.keys(Y)) {
        const a = Y[y][0].a, n = t >= hbDue(a - 12 * HR, tz) ? 2 : t >= hbDue(a - 24 * HR, tz) ? 1 : 0; if (!n) continue;
        vis.push(...Y[y]); Y[y].forEach(w => { st.o[w.e] = 1; }); if ((st.s[y] || 0) >= n) continue;
        if (quiet(t, tz)) { st.w = true; continue; } st.s[y] = n; send.push(Y[y]);
      }
      /* hava alınamayan mera varsa: o meranın eski aralıkları (saati geçmemişse) durur, bir saat sonra yeniden bakılır */
      const keep = bad ? ((h.R || {}).L || []).filter(w => w.b > t && E[w.e] && !g[w.m] && M.some(m => m.id === w.m)) : [];
      const RL = [...keep, ...vis].slice(0, 60), R0 = h.R || {}; if (JSON.stringify(R0.L || []) !== JSON.stringify(RL)) await db.doc('hab/' + uid).update({ R: { ...R0, L: RL } });
      const lim = new Date(t - 3 * 864e5).toISOString().slice(0, 10); Object.keys(st.s).forEach(y => { if (y < lim) delete st.s[y]; }); Object.keys(st.o).forEach(k => { if (!E[k]) delete st.o[k]; });
      if (!bad) st.c = t;
      if (!await hbSave(uid, st)) continue; /* önce kayıt: iş yarıda kesilirse aynı bildirim ikinci kez gitmesin */
      for (const D of send) { const n = new Set(D.map(w => w.m)).size, w = D[0], d = hbWhen(w, T, t);
        await push(uid, T.hb, n > 1 ? T.hbN(d, n) : T.hb1(w.nm || '⭐', d, hbSpan(w)), 'hb' + hbDayOf(w), n > 1 ? 'hb' : 'hb:' + w.m + ':' + w.a); }
    } catch (e) { console.warn('haber', uid, e.message); }
  }
}
exports.habRun = habRun;
exports.habAlerts = onSchedule({ schedule: '8 * * * *', timeZone: 'Etc/UTC', timeoutSeconds: 540, memory: '512MiB' }, () => habRun(Date.now()));
