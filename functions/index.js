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
     birden fazla gün sürecekse süresi yazılır. Keşfet'e/topluluğa hiçbir şey yazılmaz. */
const { onDocumentCreated, onDocumentUpdated, onDocumentDeleted } = require('firebase-functions/v2/firestore');
const { onSchedule } = require('firebase-functions/v2/scheduler');
const { onCall, HttpsError } = require('firebase-functions/v2/https');
const { setGlobalOptions } = require('firebase-functions/v2');
const admin = require('firebase-admin');
const crypto = require('crypto');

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
    mera: 'Mera paylaştı', photo: 'Fotoğraf gönderdi', someone: 'Bir kullanıcı',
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
    bf: ' bofor'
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
    mera: 'Shared a spot', photo: 'Sent a photo', someone: 'Someone',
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
    bf: ' Bft'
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
  const body = m.k === 'st' ? T.srB(m.x) : m.k ? T.mera + (m.x ? ' · ' + m.x : '') : m.p ? T.photo : m.x;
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
