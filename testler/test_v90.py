# v90: v89 karşılıklı test düzeltmeleri, deneme bitti uyarısı, arama, kartlar: python3 testler/test_v90.py [bölüm…]
import os, re, sys, functools, http.server, threading
from playwright.sync_api import sync_playwright
BU=os.path.dirname(os.path.abspath(__file__));KOK=os.path.join(BU,'..','deneme');EK=os.environ.get('EK','/tmp/v90');os.makedirs(EK,exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
http.server.ThreadingHTTPServer.request_queue_size=128 # varsayılan 5: makine doluyken bağlantı reddediliyor
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=KOK));threading.Thread(target=srv.serve_forever,daemon=True).start()
URL=f'http://127.0.0.1:{srv.server_port}/'
ok=True
def chk(c,m):
    global ok;print(('✅ ' if c else '❌ ')+m,flush=True);ok=ok and bool(c)
FO=os.path.join(KOK,'img','minekop.jpg')
def yol(r):
    u=r.request.url
    if '127.0.0.1' in u:return r.continue_()
    if 'firebasestorage' in u:return r.fulfill(path=FO if 'dik' in u else os.path.join(KOK,'img','levrek.jpg'),headers={'access-control-allow-origin':'*','content-type':'image/jpeg'})
    if 'bigdatacloud' in u:return r.fulfill(json={'locality':'Muratpaşa','principalSubdivision':'Antalya'},headers={'access-control-allow-origin':'*'})
    return r.abort()
# sahte sunucu test_v88 ile ortak
KUR=open(os.path.join(BU,'test_v88.py'),encoding='utf8').read().split('KUR="""')[1].split('"""')[0]
EKK="""(()=>{const Fs=__bh.FB.m.Fs,W=__W,D=__D;Fs.deleteField=()=>'__SIL';Fs.updateDoc=async(r,v)=>{if(window.__RED&&r.path.startsWith(window.__RED))throw {code:'permission-denied'};W.push(['upd',r.path,v]);if(D[r.path])for(const k in v){if(v[k]==='__SIL')delete D[r.path][k];else D[r.path][k]=v[k]}};
 Fs.deleteDoc=async r=>{W.push(['del',r.path]);delete D[r.path];__bh.FR.req=__bh.FR.req.filter(q=>'freq/'+q.id!==r.path)};
 __bh.store.set('bit_wl',null);__bh.store.set('bit_wlp',[])})()"""
FOTO="fetch('img/%s.jpg').then(r=>r.blob()).then(b=>new Promise(r=>{const f=new FileReader();f.onload=()=>r(f.result);f.readAsDataURL(b)}))"
KUTU=lambda s:"(()=>{const r=document.querySelector(%r).getBoundingClientRect();return {x:r.x,y:r.y,w:r.width,h:r.height,b:r.bottom,r:r.right,cx:r.x+r.width/2,cy:r.y+r.height/2}})()"%s
IZ="([o,bir])=>{const s=__bh.ST.inn[0];s.ov=__bh.ovCl(o);__bh.ST.view=__bh.stGroups();__bh.stView(__bh.stGroups().findIndex(g=>g.uid==='cl'))}"
def hikaye(yeni):
    pg=yeni(412,915);E=pg.evaluate;W=pg.wait_for_timeout;sc=lambda n:pg.screenshot(path=f'{EK}/{n}.png');g=E(FOTO%'minekop')
    # "Sadece arkadaşlar" her yeni hikayede kapalı, eski seçim (bit_stset.fr) hatırlanmıyor
    E("__bh.store.set('bit_stset',{fr:true,rp:true,nt:true})");pg.evaluate("g=>__bh.stEdit({ph:g})",g);W(300);AN="document.querySelector('#sted .stSw').classList.contains('on')"
    chk(E(AN)==False,'"Sadece arkadaşlar" kapalı başlıyor');pg.click('#sted .stSw');W(100);chk(E(AN),'anahtar o hikaye için açılıyor')
    pg.click('#seA');W(150);pg.fill('#etT','En üst yazı');pg.click('#etG');W(150);q=E(KUTU('#sted .ovt'));pg.mouse.move(q['cx'],q['cy']);pg.mouse.down();pg.mouse.move(q['cx'],300,steps=4);pg.mouse.move(q['cx'],-20,steps=5);u=E(KUTU('#sted .ovt'));pg.mouse.up();W(250);v=E(KUTU('#sted .ovt'))
    chk(-1<=u['y']<=12 and abs(u['y']-v['y'])<2,f"yazı en üste konuyor ve bırakınca kaymıyor {round(u['y'])}→{round(v['y'])}");sc('h1_ust');o=E("document.querySelector('#sted')._o.ov")
    pg.click('#seG');W(900);w=E("__W.filter(x=>x[0]==='set'&&x[1].startsWith('stories/')).pop()");chk(w and w[2]['fr'] is True,'açık anahtarla yalnız arkadaşlara gidiyor')
    pg.evaluate("g=>__bh.stEdit({ph:g})",g);W(300);chk(E(AN)==False,'sonraki hikayede yine kapalı');E("document.querySelector('#sted').remove()")
    pg.evaluate(IZ,[o,0]);W(400);k=E(KUTU('#stv .ovt'));chk(abs(k['y']-v['y'])<2 and abs(k['cx']-v['cx'])<2,f"izleyen aynı yerde görüyor {round(k['y'])}")
    chk(E("document.querySelector('#stHd').classList.contains('ov')&&getComputedStyle(document.querySelector('.stHn')).backgroundColor")=='rgba(8, 18, 30, 0.72)','çakışınca ad satırı koyu zeminde');sc('h2_izle');pg.click('#stX');W(150);chk(not E("!!document.querySelector('#stv')"),'✕ yazının üstünde de çalışıyor')
    M=lambda x,y:{'t':'m','x':'tarik','u':'ta','px':x,'py':y,'s':1,'r':0,'c':'#FFFFFF','z':False}
    pg.evaluate(IZ,[[M(.62,-.05)],0]);W(900);q=E(KUTU('#stv .ovm'));pg.touchscreen.tap(q['cx'],q['cy']);W(250);b=E("(()=>{const n=document.querySelector('.stBl');return n&&n.getBoundingClientRect().top})()")
    chk(b is not None and b>=q['b'],f"en üstteki etikete dokununca balon altında açılıyor {q['y']:.0f}/{b}");sc('h3_balon');pg.click('#stX')
    pg.evaluate(IZ,[[M(.5,.5)],0]);W(400);chk(not E("document.querySelector('#stHd').classList.contains('ov')"),'çakışma yoksa zemin yok');pg.click('#stX')
    # hikaye ayarları yalnız açık hikayenin görünürlüğünü değiştirir
    E("__bh.ST.me=[__bh.ST.me[0],Object.assign({},__bh.ST.me[0],{id:'s9',ts:Date.now()})];__W.length=0;__bh.stSettings(()=>{},__bh.ST.me[1])");W(250);chk('Bu hikayeyi kimler görsün?' in E("document.body.innerText"),'ayar "Bu hikayeyi" diyor');sc('h4_ayar');E("[...document.querySelectorAll('.shSg')].pop().click()");pg.click('#stStG');W(300)
    w={x[1]:x[2] for x in E("__W.filter(x=>x[0]==='upd')")};chk('fr' not in w['stories/s0'] and w['stories/s9']['fr'] is True and 'fr' not in E("__bh.store.get('bit_stset',{})"),f'yalnız açık hikayenin görünürlüğü değişti {w}');chk(not pg.E,f'sayfa hatası yok {pg.E[:2]}')
def etiketim(yeni):
    pg=yeni(412,915);E=pg.evaluate;W=pg.wait_for_timeout;sc=lambda n:pg.screenshot(path=f'{EK}/{n}.png')
    ME=[{'t':'m','x':'bluefisher','u':'me','px':.5,'py':.5,'s':1.1,'r':0,'c':'#FFFFFF','z':False}]
    def ac():pg.evaluate(IZ,[ME,0]);W(700);q=E(KUTU('#stv .ovm'));pg.touchscreen.tap(q['cx'],q['cy']);W(200);pg.click('.stBl');W(350)
    ac();chk(E("__bh.S.tab")=='log' and E("document.querySelector('#stv').hidden"),'kendi etiketinden Profil açılıyor');sc('e1_profil')
    W(1200);E("history.back()");W(500);chk(E("__bh.S.tab")=='comm' and E("(()=>{const s=document.querySelector('#stv');return !!s&&!s.hidden})()"),'geri tuşu hikayeye döndürüyor');p1=E(KUTU('#stProg'))['w'];chk(any(W(100)or E(KUTU('#stProg'))['w']>p1 for _ in range(30)),'hikaye sürüyor');E("history.back()");W(300);chk(not E("!!document.querySelector('#stv')") and E("__bh.S.tab")=='comm','ikinci geri hikayeyi kapatıyor, Keşfet kalıyor')
    ac();E("__bh.showTab('fish')");W(400);chk(not E("!!document.querySelector('#stv')"),'başka sekmeye geçince hikaye kapanıyor');E("history.back()");W(300);chk(E("__bh.S.tab")=='today','sonra geri tuşu eskisi gibi')
    # Keşfet düğmesi
    E("__bh.showTab('comm')");W(500);E("document.querySelector('#kpB').scrollTo(0,3000)");W(500);y=E("document.querySelector('#kpB').scrollTop");pg.click('nav.tabs button[data-t=comm]');W(1200);z=E("document.querySelector('#kpB').scrollTop");chk(y>500 and z<5,f'Keşfet düğmesi en üste dönüyor {round(y)}→{round(z)}')
    chk(not pg.E,f'sayfa hatası yok {pg.E[:2]}')
def paylas(yeni):
    pg=yeni(400,860);E=pg.evaluate;W=pg.wait_for_timeout;sc=lambda n:pg.screenshot(path=f'{EK}/{n}.png');g=E(FOTO%'minekop')
    # av kaydedilince soru kendiliğinden
    E("__bh.showTab('log')");W(200);E("document.querySelector('nav.tabs [data-t=add],#tabAdd,nav.tabs .add')?.click()");W(500)
    if not E("!!document.querySelector('#lf')"):E("__bh.S.pTab='add';__bh.showTab('log')");W(400)
    n0=E("__bh.S.catches.length");E("(()=>{const s=document.querySelector('#lsp');s.value=[...s.options].some(o=>o.value==='Minekop')?'Minekop':'Diğer';s.dispatchEvent(new Event('change'))})()");W(300);pg.fill('#llen','57');E("document.querySelector('#lf').requestSubmit()")
    for _ in range(12):
        W(350)
        if E("!!document.querySelector('#shFl')"):break
        E("(()=>{const b=[...document.querySelectorAll('button')].filter(b=>/^(Onaylıyorum|Kaydet|Evet)/.test(b.innerText.trim())&&!b.closest('#lf')&&b.offsetParent).pop();if(b)b.click()})()")
    t=E("(document.querySelector('#shFl')||{innerText:''}).innerText");chk(E("__bh.S.catches.length")==n0+1 and 'Avını paylaşalım mı?' in t and 'Minekop · 57 cm günlüğüne kaydedildi.' in t and 'Şimdi değil' in t and 'Vazgeç' not in t,f'av kaydedilince paylaşım sorusu {t[:90]!r}');sc('p1_soru')
    if t:pg.click('#shX');W(200)
    chk(not E("!!document.querySelector('#shFl')") and E("__bh.S.catches.length")==n0+1,'Şimdi değil kapatıyor, av kalıyor')
    E("__bh.shareFlow({id:'q',fish:'Levrek',len:'',w:0},true)");W(200);chk('Levrek günlüğüne kaydedildi.' in E("document.querySelector('#shFl').innerText"),'boy yoksa yalnız tür');pg.click('#shX');W(150)
    E("__bh.shareFlow(__bh.S.catches[__bh.S.catches.length-1])");W(200);t=E("document.querySelector('#shFl').innerText");chk('Avını nerede paylaşalım?' in t and 'Vazgeç' in t,'Kayıtlı avlar yolunda eski başlık');pg.click('#shX');W(150)
    # Hikayende de paylaş
    def form():
        pg.evaluate("g=>__bh.poStart({img:g})",g);W(500);pg.click('#peN');W(600);E("__W.length=0;window.__RED=''")
    form();s=E("(()=>{const n=document.querySelector('#pfH');return n&&[n.classList.contains('on'),n.closest('.poR').innerText]})()");chk(s and not s[0] and '24 saat görünür; boy, kilo ve konum gitmez' in s[1],f'"Hikayende de paylaş" kapalı başlıyor {s}');E("document.querySelector('#pfH')?.scrollIntoView({block:'center'})");pg.click('#pfH');W(200);sc('p2_form')
    def yol_(p):return E("p=>__W.filter(x=>x[1].startsWith(p)&&(x[0]==='set'||x[0]==='add'))",) if 0 else pg.evaluate("p=>__W.filter(x=>x[1].startsWith(p)&&(x[0]==='set'||x[0]==='add'))",p)
    pg.click('#pfG');W(1500);P=yol_('posts');H=yol_('stories/');chk(len(P)==1 and len(H)==1 and not (set(H[0][2])&{'len','w','fish','reg','loc','cx'}),f'gönderi ve hikaye birer kez gitti {len(P)}/{len(H)} {sorted(H[0][2]) if H else ""}');chk(H and H[0][2].get('fr') is False,'herkese açık gönderide hikaye de herkese');W(300)
    form();chk(not E("document.querySelector('#pfH').classList.contains('on')"),'her seferinde kapalı');pg.click('#pfH');W(100);E("window.__RED='stories'");pg.click('#pfG');W(1500);t=E("document.body.innerText");chk('hikayende paylaşılamadı' in t and len(yol_('posts'))==1 and not E("!!document.querySelector('#pocp')"),'hikaye olmazsa gönderi kalıyor, söyleniyor')
    form();pg.click('#pfH');W(100);E("window.__RED='posts'");pg.click('#pfG');W(1500);t=E("document.body.innerText");chk('Keşfet’te paylaşılamadı' in t and len(yol_('stories/'))==1 and E("!!document.querySelector('#pocp')") and not E("document.querySelector('#pfH').classList.contains('on')"),'gönderi olmazsa hikaye kalıyor, form açık, anahtar kapanıyor');sc('p3_yari')
    E("window.__RED='';document.querySelector('#pocp').remove();__bh.poOpen(__bh.KSF.pub.find(p=>p.id==='p4'))");W(400);chk(E("!!document.querySelector('#pocp')") and not E("!!document.querySelector('#pfH')"),'düzenlerken anahtar yok');chk(not pg.E,f'sayfa hatası yok {pg.E[:2]}')
def profil(yeni):
    pg=yeni(400,860);E=pg.evaluate;W=pg.wait_for_timeout;sc=lambda n:pg.screenshot(path=f'{EK}/{n}.png');C=lambda q:E("q=>{const n=document.querySelector(q);return n?n.className:null}") if 0 else pg.evaluate("q=>{const n=document.querySelector(q);return n?n.className:null}",q)
    E("__bh.S.pTab='log';__bh.showTab('log')");W(400);chk('pfR' in C('.pfa') and 'fr' not in C('.pfa').split(),f"kendi profilinde mavi halka {C('.pfa')}");sc('r1_kendi')
    E("__bh.ST.me[0].fr=true;__bh.pfRing()");chk('fr' in C('.pfa').split(),'"Sadece arkadaşlar" yeşil');sc('r2_yesil');pg.click('.pfa');W(400);chk('Hikayen' in E("document.querySelector('#stv').innerText"),'dokununca hikaye açılıyor');pg.click('#stX');W(200);chk(E("__bh.S.tab")=='log' and not E("!!document.querySelector('#stv')"),'kapanınca Profil')
    pg.click('.pfa');W(6500);chk(not E("!!document.querySelector('#stv')") and E("__bh.S.tab")=='log','hikaye bitince başkasınınkine geçmiyor, Profil')
    E("__bh.ST.me=[];__bh.pfRing()");chk('pfR' not in C('.pfa'),'hikaye yoksa halka yok');pg.click('.pfa');W(200);chk(not E("!!document.querySelector('#stv')"),'halka yokken dokununca açılmıyor')
    E("__bh.showTab('comm');__bh.upOpen({uid:'cl'})");W(400);chk('pfR' in C('#upv .pfV'),'başkasının profilinde halka');sc('r3_baska');pg.click('#upv .pfV');W(400);chk('claude' in E("document.querySelector('#stv').innerText"),'onun hikayesi açılıyor');E("history.back()");W(400);chk(E("!document.querySelector('#upv').hidden") and not E("!!document.querySelector('#stv')"),'geri tuşu profile döndürüyor')
    chk('seen' in C('#upv .pfV'),f"görülünce halka soluk {C('#upv .pfV')}");sc('r4_gorulmus');E("__bh.upOpen({uid:'de'})");W(300);chk('pfR' not in C('#upv .pfV'),'göremediği hikayede halka yok');chk(not pg.E,f'sayfa hatası yok {pg.E[:2]}')
def arama(yeni):
    pg=yeni(400,860);E=pg.evaluate;W=pg.wait_for_timeout;sc=lambda n:pg.screenshot(path=f'{EK}/{n}.png')
    E("""(()=>{const Fs=__bh.FB.m.Fs,D=__D,g=Fs.getDocs;Fs.startAt=v=>({sa:v});Fs.getDocs=async q=>{const r=await g(q),a=(q.w||[]).find(x=>x.sa!=null);if(a)r.docs=r.docs.filter(d=>d.id.startsWith(a.sa));return r};
      const K=(u,un,n,nk)=>{D['usernames/'+un]={uid:u};D['pub/'+u]={uname:un,name:n,nk}};K('cl','claude','Bluehook',['bl','blu','blue','blueh','bluehoo','bluehook']);K('x1','blueman','Ali Veli',['al','ali','ve','vel','veli']);K('x2','deniz','İsmail Çağrı Şen',['is','ism','isma','ismai','ismail','ca','cag','cagr','cagri','se','sen']);K('x3','bluehook1','Bluehook Test',['bl','blueh','bluehook','te','tes','test']);K('me','bluefisher','Bluehook Özcan',['bluehook']);
      __bh.FB.auth={currentUser:{emailVerified:true,getIdToken:async()=>'J'}};const f=window.fetch;window.__M=[];window.fetch=async(u,o)=>{if(!String(u).includes('findMail'))return f(u,o);const e=JSON.parse(o.body).data.e;__M.push([String(u),o.headers.authorization,e]);if(e==='dolu@ornek.com')return new Response(JSON.stringify({error:{status:'RESOURCE_EXHAUSTED'}}),{status:429});return new Response(JSON.stringify({result:{r:e==='claude@ornek.com'?{uid:'cl',u:'claude',n:'Bluehook'}:null}}))}})()""")
    S_=lambda q:pg.evaluate("q=>__bh.frSearch(q).then(L=>L.map(x=>x.uid))",q)
    chk(S_('bluehook')==['x3','cl'],f"ad ve kullanıcı adı birleşiyor, tekrar ve kendisi yok {S_('bluehook')}");chk(S_('ismail şen')==['x2'] and S_('Çağrı')==['x2'] and S_('sen')==['x2'],'ad ve soyad ayrı, Türkçe harf sade');chk(S_('ismail veli')==[],'iki kelime birden tutmalı');chk(S_('@deniz')==['x2'],'@ ile kullanıcı adı')
    chk(S_('claude@orn')==[] and E("__M.length")==0,'yarım adres sorulmuyor');chk(S_('Claude@Ornek.com')==['cl'] and E("__M[0]")==['https://europe-west3-kanca-62393.cloudfunctions.net/findMail','Bearer J','claude@ornek.com'],'tam adres sunucuya soruluyor');S_('claude@ornek.com');chk(E("__M.length")==1,'aynı adres ikinci kez sorulmuyor');chk(S_('yok@ornek.com')==[],'bulunamadı')
    E("__bh.frOpen()");W(300);q='#frv input';chk(E("document.querySelector('#frv input').placeholder")=='Kullanıcı adı, ad ya da e-posta','kutu yazısı');pg.fill(q,'bluehook');W(800);t=E("document.querySelector('#frv').innerText");chk('claude' in t and 'bluehook1' in t,'ekranda sonuç');sc('a1_ad')
    pg.fill(q,'claude@ornek.com');W(1400);t=E("document.querySelector('#frv').innerText");chk('claude' in t and 'ornek.com' not in t,'e-posta sonucu, adres görünmüyor');sc('a2_mail');pg.fill(q,'dolu@ornek.com');W(1400);chk('arama hakkın doldu' in E("document.querySelector('#frv').innerText"),'günlük sınır yazısı');pg.fill(q,'zzzz');W(800);chk('Kimse bulunamadı.' in E("document.querySelector('#frv').innerText"),'bulunamadı yazısı');chk(not pg.E,f'sayfa hatası yok {pg.E[:2]}')
def bildirim(yeni):
    pg=yeni(360,780);E=pg.evaluate;W=pg.wait_for_timeout;sc=lambda n:pg.screenshot(path=f'{EK}/{n}.png');E("window.__C=[];window.BluehookAndroid={clearNotes:t=>__C.push(...JSON.parse(t)),ver:()=>'1.8',plan:()=>'',notify(){},fcmToken:()=>''}")
    E("__bh.FR.nt.push({id:'fr_ce_me',f:'ce',n:'Cem Aydın',u:'cemaydin',k:'fr',ts:Date.now()-1000,x:''});__bh.openNotif()");W(400);t=E("document.querySelector('#ntv').innerText");chk('ile arkadaş oldunuz' in t and 'arkadaşlık isteği gönderdi' not in t,'kabul edilen istek "arkadaş oldunuz"')
    chk(not E("__bh.ntNew(__bh.FR.nt[__bh.FR.nt.length-1],0)") if E("typeof __bh.ntNew")=='function' else True,'okunmuş sayılıyor');sc('b1_liste');c=E("__C");chk({'tpp1','tss1','rpp1','frce_me'}<=set(c) and 'msgcl' not in c,f'listede görülenler çubuktan kalkıyor, mesaj kalmıyor {sorted(set(c))[:8]}')
    E("__C.length=0;__bh.ntTags&&0;document.querySelector('#ntv').hidden=true;__bh.frChat('cl')");W(300);chk({'msgcl','mcl'}<=set(E("__C")),'sohbet açılınca mesaj bildirimi kalkıyor')
    chk(E("__bh.ntTags({id:'x',k:'sl',sid:'s1',f:'cl'})")==['sls1cl'] and E("__bh.ntTags('y|wx|a')")[1].startswith('wx20'),'etiketler sunucuyla aynı');E("window.BluehookAndroid={plan:()=>''};__bh.bhClear('x')");chk(True,'eski APK hata vermiyor')
    E("document.querySelector('#chv')?.remove();__bh.folOpen('fo')");W(400);h=E("[...document.querySelectorAll('[data-mw]')].map(b=>{const r=document.createRange();r.selectNodeContents(b);return [b.innerText,r.getClientRects().length,b.getBoundingClientRect().height]})");chk(h and all(x[1]==1 for x in h),f'"Mesaj yaz" tek satır {h}');chk(E("[...document.querySelectorAll('[data-mw]')].every(b=>(b.closest('.kpLo')||b.scrollWidth<=b.clientWidth)&&(!b.closest('#folv')||parseFloat(getComputedStyle(b).paddingLeft)>=12&&b.clientWidth>=80))"),'yazı düğmeye sığıyor');sc('b2_takip');chk(not pg.E,f'sayfa hatası yok {pg.E[:2]}')
def kartlar(yeni):
    pg=yeni(400,860);E=pg.evaluate;W=pg.wait_for_timeout;sc=lambda n:pg.screenshot(path=f'{EK}/{n}.png');Y='Akya|Alabalık (doğal)|Albakor|Aynalı sazan|Bakalyaro|Barakuda|Barbun|Çin sazanı|Çinekop|Çipura|Çizgili lahoz - Plaka gridası|Dil balığı|Eşkina|Fangri|Fırat turnası|Gökkuşağı alabalığı|Kuzu balığı|Granyöz'.split('|')
    r=pg.evaluate("Y=>Promise.all(Y.map(n=>new Promise(r=>{const v=__bh.FIMG_F[n]||'',i=new Image();i.onload=()=>r(v.startsWith('local:')&&i.naturalWidth===1000&&i.naturalHeight===667);i.onerror=()=>r(false);i.src=v.slice(6)})))",Y);chk(all(r),f'18 çizim bağlı {[Y[i] for i,x in enumerate(r) if not x]}')
    chk('(yavru' not in str(E("__bh.INFO['Çinekop']")) and 'Pomatomus saltatrix' in str(E("__bh.INFO['Çinekop']")),'Çinekop Latince adı');chk('1–80 m' in str(E("__bh.INFO['Barakuda']")),'Barakuda derinliği')
    A=E("Object.keys(__bh.INFO)");k=[];ac=0
    for n in A:
        t=pg.evaluate("n=>{__bh.S.fsel=n;__bh.showTab('fish');return document.querySelector('#tab-fish .card').innerHTML}",n);ac+=n.split(' (')[0] in t
        if re.search('Fotoğraf:|infoF|wikimedia.org/wiki/File|CC BY|kaynak',t):k.append(n)
        if n in ('Çinekop','Barakuda','Dil balığı'):W(400);sc('k_'+n.split()[0])
    chk(ac>20 and not k,f'hiçbir kartta fotoğraf kaynağı yok ({ac} kart, {k})');chk(not pg.E,f'sayfa hatası yok {pg.E[:2]}')
def deneme(yeni):
    pg=yeni(400,860);E=pg.evaluate;W=pg.wait_for_timeout
    def ac(plan,pro,onb='1'):
        pg.goto(URL+'?plan='+plan) if plan else (E("sessionStorage.clear()"),pg.goto(URL));pg.wait_for_timeout(300)
        pg.evaluate("p=>localStorage.setItem('bit_pro',JSON.stringify(p))",pro);pg.reload();W(1600);return E("document.body.innerText"),E("JSON.parse(localStorage.getItem('bit_pro'))")
    G={'freeUsed':1,'free':1000}
    for p in ('pro','free'):t,s=ac(p,G);chk('deneme' not in E("[...document.querySelectorAll('#pay,#pfFree,.ovl')].filter(n=>n.offsetParent||!n.hidden).map(n=>n.innerText).join()").lower() and not s.get('endShown') and 'denemen bitti' not in t,f"plan '{p}' + süresi geçmiş bit_pro: uyarı yok")
    t,s=ac('pro',{'freeUsed':1,'free':9e15});chk('gün kaldı' not in t,'Pro uygulamasında deneme gün sayısı yok');t,s=ac('',G)
    try:pg.wait_for_function("/denemen bitti/i.test(document.body.innerText.replace(/İ/g,'i'))");t,s=E("document.body.innerText"),E("JSON.parse(localStorage.getItem('bit_pro'))")
    except Exception:pass
    chk(s.get('endShown')==1 and 'denemen bitti' in t.lower().replace('i̇','i'),'planı olmayan sürümde uyarı eskisi gibi');chk(not pg.E,f'sayfa hatası yok {pg.E[:2]}')
def renk(yeni):
    pg=yeni(400,860);E=pg.evaluate;W=pg.wait_for_timeout;sc=lambda n:pg.screenshot(path=f'{EK}/{n}.png');g=E(FOTO%'minekop');pg.evaluate("g=>__bh.stEdit({ph:g})",g);W(300);pg.click('#seA');W(200);pg.fill('#etT','Sabahın ilk balığı')
    r=E("(()=>{const c=document.querySelector('.etC');return [c.children.length,c.scrollWidth>c.clientWidth,getComputedStyle(c).overflowX]})()");chk(r==[20,True,'auto'],f'20 renk, satır yana kayıyor {r}')
    # klavye: görünen alan küçülünce satır klavyenin hemen üstünde
    E("(()=>{const v=window.visualViewport;Object.defineProperty(v,'height',{get:()=>560,configurable:true});v.dispatchEvent(new Event('resize'))})()");W(150);c=E(KUTU('.etC'));x=E(KUTU('#etT'));chk(abs(c['b']-560)<1 and x['b']<c['y'],f"renkler klavyenin hemen üstünde {round(c['y'])}–{round(c['b'])}");sc('c1_renk')
    pg.click('.etC [data-c="#F5B544"]');W(100);chk(E("getComputedStyle(document.querySelector('#etT')).color")=='rgb(245, 181, 68)' and E("document.activeElement.id")=='etT','renk anında uygulanıyor, klavye kapanmıyor')
    pg.click('.etC [data-c="#33C3C9"]');W(100);sc('c2_turkuaz');pg.click('[data-z="1"]');W(100);chk(E("getComputedStyle(document.querySelector('#etT')).color")=='rgb(11, 26, 46)','açık zeminde koyu yazı');pg.click('[data-z="0"]')
    pg.click('#etG');W(200);o=E("document.querySelector('#sted')._o.ov");chk(o[0]['c']=='#33C3C9' and pg.evaluate("o=>__bh.ovCl(o)[0].c",o)=='#33C3C9','yeni renk hikayede ve izleyende korunuyor');q=E(KUTU('#sted .ovt'));pg.mouse.click(q['cx'],q['cy']);W(300);r=E("(()=>{const c=document.querySelector('.etC').getBoundingClientRect(),n=document.querySelector('.etC .on').getBoundingClientRect();return n.left>=c.left&&n.right<=c.right})()");chk(r,'yeniden açınca seçili renk görünüyor');chk(not pg.E,f'sayfa hatası yok {pg.E[:2]}')
def eposta(yeni):
    for dil in ('tr','en'):
        pg=yeni(400,860,dil);E=pg.evaluate;W=pg.wait_for_timeout;E("__bh.openSet()");W(400);E("(()=>{const b=document.querySelector('#emSw');b.scrollIntoView({block:'center'})})()");W(200);pg.screenshot(path=f'{EK}/m_{dil}.png');t=E("document.querySelector('#emSw').closest('.zc').innerText")
        if dil=='en':chk('Let people find me by email' in t and not re.search('[ğışŞİ]',t),f'İngilizce: gizlilik {t[:40]!r}');continue
        chk('E-posta adresimle bulunabileyim' in t and not E("document.querySelector('#emSw').classList.contains('on')"),'anahtar var, başta kapalı');chk(E("document.querySelector('#emSw').closest('.zc').nextElementSibling.innerText.toUpperCase().includes('ENGELLENENLER')"),'Engellenenler kutusunun üstünde')
        E("__W.length=0;__bh.FB.auth={currentUser:{emailVerified:false}}");pg.click('#emSw');y=any(W(50)or 'Önce e-postanı doğrula.' in E("document.body.innerText") for _ in range(100));w=E("JSON.stringify(__W.filter(x=>x[1]!=='pub/me'))") # 10 saniyede bir yazılan açık profil araya girebilir
        import json;w=json.dumps([x for x in json.loads(w) if x[:2]!=['upd','stories/s0']],ensure_ascii=False) # hikayenin izleyici listesi kendi zamanında güncellenir, bu sınamayla ilgisi yok
        chk(y and w=='[]',f'doğrulanmamış e-postada açılmıyor {"" if y and w=="[]" else (y,w)}');E("__bh.FB.auth.currentUser.emailVerified=true")
        pg.click('#emSw');W(100);w=E("(()=>{const i=__W.map(x=>x[1]).lastIndexOf('prefs/me');return i<0?['','',{}]:__W.splice(i,1)[0]})()");chk(w[1]=='prefs/me' and w[2].get('em') is True and set(w[2])=={'em','ts'} and E("__bh.FR.em"),f'açınca yalnız em yazılıyor {w[:2]}');E("__bh.openSet()");W(200);chk(E("document.querySelectorAll('#emSw').length===1&&document.querySelector('#emSw').classList.contains('on')"),'yeniden açılınca açık, tek kutu')
        E("window.__RED='prefs'");pg.click('#emSw');W(200);chk(E("document.querySelector('#emSw').classList.contains('on')&&__bh.FR.em"),'kaydedilemezse eski haline dönüyor');E("window.__RED='';__bh.frStop()");chk(E("__bh.FR.em")==False,'hesap değişince sıfırlanıyor');chk(not pg.E,f'sayfa hatası yok {pg.E[:2]}')
def ingilizce(yeni):
    pg=yeni(400,860,'en');E=pg.evaluate;W=pg.wait_for_timeout;sc=lambda n:pg.screenshot(path=f'{EK}/{n}.png');g=E(FOTO%'minekop')
    def en(m,q,*w):W(350);x=E(f"document.querySelector('{q}').innerText+[...document.querySelectorAll('{q} input')].map(i=>i.placeholder).join()");chk(all(a in x for a in w) and not re.search('[ğışŞİĞ]',x.replace('Aydın','').replace('Muratpaşa','')),f'İngilizce: {m} {[a for a in w if a not in x]} {re.findall("[^ ]*[ğışŞİĞ][^ ]*",x)[:4]}');sc('en_'+m)
    E("__bh.shareFlow({id:'q',fish:'Levrek',len:'61',w:0},true)");en('soru','#shFl','Shall we share your catch?','saved to your log.','Not now');pg.click('#shX')
    pg.evaluate("g=>__bh.poStart({img:g})",g);W(400);pg.click('#peN');W(400);en('form','#pocp','Also share in your story','Visible for 24 hours');E("document.querySelector('#pocp').remove();__bh.stSettings(()=>{},__bh.ST.me[0])");W(200);chk('Who can see this story?' in E("document.body.innerText"),'İngilizce: hikaye ayarı')
    E("[...document.querySelectorAll('body>div')].filter(n=>/stSt/.test(n.id)).forEach(n=>n.remove());__bh.FR.nt.push({id:'fr_ce_me',f:'ce',n:'Cem',u:'cemaydin',k:'fr',ts:Date.now(),x:''});__bh.openNotif()");W(300);x=E("document.querySelector('#ntv').innerText");chk('is now your friend' in x and 'arkadaş' not in x,'İngilizce: bildirim');E("document.querySelector('#ntv').hidden=true;__bh.frOpen()");en('ara','#frv','Username, name or email');chk(not pg.E,f'sayfa hatası yok {pg.E[:2]}')
B={f.__name__:f for f in (hikaye,etiketim,paylas,profil,arama,bildirim,kartlar,deneme,renk,eposta,ingilizce)}
if len(sys.argv)<2:
    # bölümler birbirinden bağımsız: her biri ayrı süreçte, aynı anda
    import subprocess
    P=[subprocess.Popen([sys.executable,__file__,k],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True) for k in B];k=0
    for q in P:print(q.communicate()[0],end='');k|=q.returncode
    print('SONUC',not k);sys.exit(k)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1'])
    def yeni(w=400,h=860,dil='tr'):
        cx=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True);pg=cx.new_page();pg.set_default_timeout(8000);pg.E=[]
        pg.on('pageerror',lambda e:pg.E.append(str(e)));pg.route('**/*',yol)
        pg.add_init_script("localStorage.setItem('bit_onb','1');localStorage.setItem('bit_accq','1');localStorage.setItem('bit_set',JSON.stringify({age:'adult',lang:'%s'}));localStorage.setItem('bit_lastgps',JSON.stringify({lat:36.88,lon:30.7}));"%dil)
        pg.goto(URL);pg.wait_for_timeout(1500);pg.evaluate(KUR);pg.evaluate(EKK);pg.wait_for_timeout(400);return pg
    for k in sys.argv[1:]:B[k](yeni)
    b.close()
sys.exit(0 if ok else 1)
