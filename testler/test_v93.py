# v93: meralar ve ekipmanlar hesapta, kanca sunucuda (iki telefon, tek sahte sunucu): python3 testler/test_v93.py [bölüm…]
import os, re, sys, json, time, functools, http.server, threading
from playwright.sync_api import sync_playwright
BU=os.path.dirname(os.path.abspath(__file__));KOK=os.path.join(BU,'..','deneme');EK=os.environ.get('EK','/tmp/v93');os.makedirs(EK,exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
    def do_POST(self):
        # sahte sunucu düz HTTP ile: Playwright'ın tek sırasını doldurmaz
        q=json.loads(self.rfile.read(int(self.headers['content-length'])))
        with KIL:o=json.dumps(sunucu(*q)).encode()
        self.send_response(200);self.send_header('content-length',str(len(o)));self.end_headers();self.wfile.write(o)
KIL=threading.Lock()
http.server.ThreadingHTTPServer.handle_error=lambda *a:None # kapanan sayfanın yarım kalan isteği
http.server.ThreadingHTTPServer.request_queue_size=128 # varsayılan 5: makine doluyken bağlantı reddediliyor
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=KOK));threading.Thread(target=srv.serve_forever,daemon=True).start()
URL=f'http://127.0.0.1:{srv.server_port}/'
ok=True
def chk(c,m):
    global ok;print(('✅ ' if c else '❌ ')+m,flush=True);ok=ok and bool(c)
def chkB(pg,f,m,sn=15):
    # olması beklenen şey: sabit süre yerine olana kadar (en çok sn saniye) beklenir, makine doluyken de sonuç aynı çıkar
    s=time.time()+sn;c=False
    while not c and time.time()<s:
        try:c=f()
        except Exception:c=False
        if not c:pg.wait_for_timeout(100)
    chk(c,m)
# sahte Firebase: modüller sayfaya buradan gider, veriler D'de durur
D={};YZ=[]
def sunucu(op,p,v=None):
    if op=='set':
        o=D.get(p)
        if re.match(r'users/\w+/(meras|gear)/',p) and o and v['up']<o['up']:return {'e':'permission-denied'}
        if p.startswith(('wallet/','gift/','cfg/')):return {'e':'permission-denied'}
        D[p]=v;YZ.append(p);return {}
    if op=='mrg':D[p]={**D.get(p,{}),**v};return {}
    if op=='del':D.pop(p,None);return {}
    if op=='get':return {'v':D.get(p)}
    return {'v':[[k.split('/')[-1],D[k]] for k in sorted(list(D)) if k.startswith(p+'/') and '/' not in k[len(p)+1:]]}
FS="""const S=async(o,p,v)=>{if(window.__kes)throw {code:'unavailable'};const r=await (await fetch('/__srv',{method:'POST',body:JSON.stringify([o,p,v===undefined?null:v])})).json();if(r.e)throw {code:r.e};return r.v};
const T=v=>{if(!v)return v;const o={...v};for(const k of ['ts','ex'])if(typeof o[k]==='number'){const m=o[k];o[k]={toMillis:()=>m}}return o};
const ds=(id,v)=>({id,exists:()=>!!v,data:()=>T(v)||undefined,metadata:{fromCache:false}});
const qs=L=>({docs:L.map(([i,v])=>ds(i,v)),size:L.length,metadata:{fromCache:false},forEach(f){this.docs.forEach(f)}});
export const getFirestore=()=>({}),doc=(a,...p)=>a.path&&!p.length?{path:a.path+'/y'+Date.now()+Math.floor(Math.random()*1e6),id:''}:{path:(a.path?[a.path]:[]).concat(p).join('/'),id:p[p.length-1],doc:1},collection=(a,...p)=>({path:(a.path?[a.path]:[]).concat(p).join('/')});
export const query=(c,...w)=>({path:c.path,w}),where=(f,o,v)=>({f,o,v}),limit=n=>({n}),orderBy=()=>({}),documentId=()=>'id',startAt=()=>({}),endAt=()=>({}),serverTimestamp=()=>Date.now(),increment=n=>n,deleteField=()=>null,Timestamp={fromMillis:m=>m};
export const getDoc=async r=>ds(r.path.split('/').pop(),await S('get',r.path)),getDocsFromServer=async q=>qs((await S('list',q.path)).filter(([i,v])=>(q.w||[]).every(w=>!w.f||(w.o==='array-contains'?(v[w.f]||[]).includes(w.v):w.o==='in'?w.v.includes(v[w.f]):v[w.f]===w.v))));
/* gerçek kütüphane gibi: bağlantı yokken önbellekten boş liste döner */
export const getDocs=async q=>window.__kes?{docs:[],size:0,metadata:{fromCache:true},forEach(){}}:getDocsFromServer(q);
export const setDoc=(r,v,o)=>S(o&&o.merge?'mrg':'set',r.path,v),updateDoc=(r,v)=>S('mrg',r.path,v),deleteDoc=r=>S('del',r.path),addDoc=(c,v)=>S('set',c.path+'/y'+Date.now(),v);
export const writeBatch=()=>{const L=[];return {set(r,v){L.push(['set',r.path,v])},update(r,v){L.push(['mrg',r.path,v])},delete(r){L.push(['del',r.path])},commit:async()=>{for(const x of L)await S(...x)}}};
export const onSnapshot=(q,cb,er)=>{if(localStorage.getItem('t_dizin')&&q.path==='posts'&&(q.w||[]).some(w=>w.f)){setTimeout(()=>er({code:'failed-precondition'}),20);return ()=>{}}let l='',dur=0;/* bir sorgu bitmeden yenisi açılmaz: yavaş makinede yığılıp yazmaları geciktirmesin */const f=async()=>{if(dur)return;try{const x=q.doc?await getDoc(q):await getDocsFromServer(q),j=JSON.stringify(q.doc?[x.data()]:x.docs.map(d=>[d.id,d.data()]));if(j!==l){l=j;cb(x)}}catch(e){}setTimeout(f,250)};f();return ()=>{dur=1}};"""
MOD={'app':'export const initializeApp=()=>({})','firestore':FS,
 'storage':"export const getStorage=()=>({}),ref=(a,p)=>({p}),listAll=async()=>({items:[]}),uploadString=async()=>{},getDownloadURL=async r=>'https://firebasestorage.googleapis.com/v0/b/x/o/'+encodeURIComponent(r.p),deleteObject=async()=>{},getBytes=async()=>{throw {code:'storage/object-not-found'}}",
 'auth':"""const A={get currentUser(){const u=JSON.parse(localStorage.getItem('t_user')||'null');return u&&{...u,displayName:u.uid,email:u.uid+'@ornek.com',emailVerified:true,providerData:[],metadata:{lastSignInTime:new Date().toISOString()}}}};window.__giris=async u=>{localStorage.setItem('t_user',JSON.stringify(u&&{uid:u}));await window.__acb(A.currentUser)};
export const getAuth=()=>A,onAuthStateChanged=(a,cb)=>{window.__acb=cb;setTimeout(()=>cb(A.currentUser),30)},signOut=async()=>{await window.__giris(null)},deleteUser=async()=>{localStorage.setItem('t_user','null')},getRedirectResult=async()=>null;export class GoogleAuthProvider{}"""}
def yol(r):
    u=r.request.url;m=re.search(r'firebase-(\w+)\.js',u)
    if m:return r.fulfill(body=MOD[m[1]],headers={'content-type':'text/javascript','access-control-allow-origin':'*'})
    return r.abort()
def hazir(pg):
    # hesap bağlandı ve ilk eşitleme bitti (makine doluyken de)
    try:pg.wait_for_function("window.__bh&&(!localStorage.getItem('t_user')||localStorage.getItem('t_user')==='null'||(__bh.FB.user&&__bh.store.get('bit_hsv_'+__bh.FB.user.uid,null)&&!__bh.HS.busy))",timeout=20000)
    except Exception:
        print('❌ açılış takıldı',pg.evaluate("(()=>{const F=window.__bh&&__bh.FB;return JSON.stringify([!!F,F&&F.ready,F&&F.user&&F.user.uid,window.__bh&&__bh.HS.busy,window.__bh&&__bh.CS.busy,localStorage.getItem('bit_owner'),localStorage.getItem('bit_fb'),localStorage.getItem('t_user'),localStorage.getItem('bit_hsv_me'),document.readyState])})()"),pg.K[-8:],pg.E[:3],flush=True);raise
    pg.wait_for_timeout(500)
def tel(b,uid='me',ek=None,dil='tr',w=400):
    cx=b.new_context(viewport={'width':w,'height':860},device_scale_factor=2,has_touch=True,service_workers='block');pg=cx.new_page();pg.set_default_timeout(8000);pg.E=[];pg.K=[];pg.on('console',lambda m:pg.K.append(m.text[:140]))
    pg.on('pageerror',lambda e:pg.E.append(str(e)));pg.route(re.compile(r'^https?://(?!127\.0\.0\.1)'),yol)
    k={'bit_onb':1,'bit_accq':1,'bit_set':{'age':'adult','lang':dil},'bit_lastgps':{'lat':36.88,'lon':30.7},**({'bit_owner':uid,'bit_fb':1,'bit_fbu':{'uid':uid,'uname':uid,'name':uid.upper()},'t_user':{'uid':uid}} if uid else {}),**(ek or {})}
    pg.add_init_script("if(!localStorage.getItem('t_ok')){localStorage.setItem('t_ok',1);const k=%s;for(const x in k)localStorage.setItem(x,JSON.stringify(k[x]))}"%json.dumps(k))
    pg.goto(URL);hazir(pg);return pg
def hesap(*U):
    D.clear()
    for u in U:D.update({'users/'+u:{'age':'adult','lang':'tr','uname':u},'usernames/'+u:{'uid':u},'pub/'+u:{'uname':u,'name':u.upper()}})
def git(pg,js):
    try:pg.evaluate(js)
    except Exception:pass
    pg.wait_for_load_state('load');pg.wait_for_timeout(400);hazir(pg)
MR=lambda pg:sorted(pg.evaluate("__bh.meraList().map(m=>m.nm)"));GR=lambda pg,k:pg.evaluate("k=>__bh.gear()[k].map(x=>x.md||x.nm||x)",k)
ES=lambda pg:(pg.evaluate("(async()=>{while(__bh.HS.busy)await new Promise(r=>setTimeout(r,20));return __bh.hsSync().catch(e=>e&&e.code)})()"),pg.wait_for_timeout(150))[0]
EKLE="([id,nm])=>__bh.meraSave(__bh.meraList().concat([{id,lat:36.8,lon:30.6,nm,nt:'',at:Date.now()}]))"
AD="([id,nm])=>{const L=__bh.meraList();L.find(m=>m.id===id).nm=nm;__bh.meraSave(L)}";SIL="id=>__bh.meraSave(__bh.meraList().filter(m=>m.id!==id))"
GE="([k,x])=>{const G=__bh.gear();G[k].push(x);__bh.gearSave(G)}"
def esitle(b):
    hesap('me')
    eski={'bit_meras':[{'id':'m1','lat':36.8,'lon':30.6,'nm':'Koy','nt':'kayalık','at':5}],'bit_gear':{'rod':[{'id':'1','br':'Daiwa','md':'Emblem','len':'420','use':''}],'bait':['Karides'],'own':['Boru / kurdu'],'set':[{'id':'2','nm':'Surf','rod':'1','reel':'','line':'','lid':''}]},'bit_kanca':{'k':340}}
    A=tel(b,ek=eski);chk(D.get('users/me/meras/m1',{}).get('nm')=='Koy' and len([k for k in D if '/gear/' in k])==4,'ilk girişte telefondaki meralar ve ekipmanlar yükleniyor');chk(MR(A)==['Koy'] and GR(A,'rod')==['Emblem'],'telefondakiler yerinde')
    chk(A.evaluate("localStorage.getItem('bit_kanca')")is None and A.evaluate("__bh.ACC.k+__bh.ACC.b")==0,'örnek 340 kanca taşınmıyor, 0\'dan başlıyor')
    YZ.clear();ES(A);chk(not YZ,'değişiklik yoksa yeniden yazılmıyor')
    B=tel(b);chk(MR(B)==['Koy'] and GR(B,'rod')==['Emblem'] and GR(B,'bait')==['Karides'] and GR(B,'own')==['Boru / kurdu'] and GR(B,'set')==['Surf'],'yeni telefonda hepsi geliyor');chk(B.evaluate("__bh.meraList()[0].nt")=='kayalık' and B.evaluate("__bh.gear().set[0].rod")=='1','not ve set içeriği tam')
    # internetsiz ekle / değiştir / sil
    A.evaluate("__kes=1");A.evaluate(EKLE,['m2','İskele']);A.evaluate(AD,['m1','Koy A']);A.wait_for_timeout(800);chk(MR(A)==['Koy A','İskele'] and 'users/me/meras/m2' not in D,'internetsiz değişiklik telefonda duruyor')
    chk(ES(A)=='unavailable' and MR(A)==['Koy A','İskele'] and GR(A,'rod')==['Emblem'],'bağlantı yokken eşitleme hiçbir şey silmiyor')
    A.reload();A.wait_for_timeout(300);A.evaluate("__kes=1");A.wait_for_timeout(2500);chk(MR(A)==['Koy A','İskele'],'uygulama kapanıp açılınca duruyor')
    A.evaluate("__kes=0;window.dispatchEvent(new Event('online'))");chkB(A,lambda:D['users/me/meras/m2']['nm']=='İskele' and D['users/me/meras/m1']['nm']=='Koy A','bağlanınca kendiliğinden gidiyor');chkB(A,lambda:A.evaluate("Object.keys(__bh.store.get('bit_hsu',{})).length")==0,'bekleyen kalmıyor')
    ES(B);chk(MR(B)==['Koy A','İskele'],'öteki telefona geliyor')
    # aynı kayıt iki telefonda: son değişen kalır
    A.evaluate("__kes=1");B.evaluate("__kes=1");B.evaluate(AD,['m1','B eski']);A.wait_for_timeout(30);A.evaluate(AD,['m1','A yeni']);A.evaluate("__kes=0");ES(A);B.evaluate("__kes=0");ES(B);chk(MR(B)==['A yeni','İskele'] and D['users/me/meras/m1']['nm']=='A yeni','iki telefonda değişince son değişen kalıyor (geç bağlanan ezmiyor)')
    A.evaluate("__kes=1");A.evaluate(AD,['m1','A eski']);B.wait_for_timeout(30);B.evaluate(AD,['m1','B yeni']);ES(B);A.evaluate("__kes=0");ES(A);chk(MR(A)==['B yeni','İskele'],'ters yönde de')
    # silme
    B.evaluate("__kes=1");A.evaluate(SIL,'m2');ES(A);chk(D['users/me/meras/m2'].get('del')is True,'silinen mera sunucuda işaretli');B.evaluate(AD,['m2','B değişti']);B.evaluate("__kes=0");ES(B);ES(A);chk(MR(B)==['B yeni']and MR(A)==['B yeni'],'silinen, öteki telefonda değiştirilmiş olsa da geri gelmiyor')
    B.evaluate("__kes=1");B.evaluate(SIL,'m1');A.wait_for_timeout(30);A.evaluate(AD,['m1','A son']);ES(A);B.evaluate("__kes=0");ES(B);ES(A);chk(MR(A)==[]and MR(B)==[],'internetsiz silinen de bağlanınca kalkıyor')
    # ekipman: silinen kamış setten de çıkar, yem işareti açılıp kapanır
    A.evaluate("(()=>{const G=__bh.gear();G.rod=[];G.set[0].rod='';G.bait=[];__bh.gearSave(G)})()");A.evaluate(GE,['reel',{'id':'7','br':'Shimano','md':'Ultegra','sz':'14000'}]);ES(A);ES(B);chk(GR(B,'rod')==[] and B.evaluate("__bh.gear().set[0].rod||''")=='' and GR(B,'reel')==['Ultegra'] and GR(B,'bait')==[],'ekipman silme, set ve yem öteki telefona geçiyor')
    B.evaluate(GE,['bait','Karides']);ES(B);ES(A);chk(GR(A,'bait')==['Karides'],'kaldırılan yem yeniden seçilince dönüyor')
    # aynı anda iki parça
    A.evaluate("__kes=1");B.evaluate("__kes=1");A.evaluate(EKLE,['m8','A8']);B.evaluate(EKLE,['m9','B9']);A.evaluate(GE,['line',{'id':'a1','md':'Kairiki'}]);B.evaluate(GE,['line',{'id':'b1','md':'J-Braid'}]);A.evaluate("__kes=0");B.evaluate("__kes=0");ES(A);ES(B);ES(A);chk(MR(A)==MR(B)==['A8','B9'] and sorted(GR(A,'line'))==sorted(GR(B,'line'))==['J-Braid','Kairiki'],'iki telefonda ayrı ayrı eklenenler birleşiyor')
    # ekrandan ekleme de aynı yoldan
    A.evaluate("__bh.showTab('log');__bh.meraEdit('',36.7,30.5)");A.fill('#mrN','Elle');A.click('#mrS');chkB(A,lambda:any(v.get('nm')=='Elle' for k,v in list(D.items()) if '/meras/' in k),'ekrandan eklenen mera hesaba gidiyor')
    chk(all('/gear/' not in k or v.get('del') or v['k'] in('rod','reel','line','set','bait','own') for k,v in D.items()),'kayıt biçimi doğru');chk(not A.E and not B.E,f'sayfa hatası yok {A.E[:2]}{B.E[:2]}')
def avlar(b):
    # bağlantı yokken gerçek kütüphane önbellekten boş liste döner; telefondaki avlar kaybolmamalı
    hesap('me');F='data:image/jpeg;base64,'+'A'*400;C=[{'id':'5','fish':'Levrek','date':'1 Ara','len':'50','photo':F},{'id':'6','fish':'Lüfer','date':'2 Ara','len':'30'},{'id':'7','fish':'Sargoz','date':'3 Ara','len':'25'}]
    A=tel(b,ek={'bit_catches':C});E=A.evaluate;W=A.wait_for_timeout;U=lambda i:D.get('users/me/catches/'+i);A.wait_for_function("!__bh.CS.busy&&__bh.store.get('bit_cs_me',null)");chk(all(U(i) for i in '567'),'avlar hesapta')
    ID=lambda:(E("__bh.S.catches.map(c=>c.id).join()"),E("__bh.store.get('bit_catches').map(c=>c.id).join()"),E("__bh.IDB.get('kv','catches').then(L=>L.map(c=>c.id).join())"))
    E("__kes=1");E("__bh.S.catches.push({id:'8',fish:'Çipura',date:'4 Ara'});__bh.saveCatches(true)");W(1000);chk(ID()==('5,6,7,8',)*3,f'bağlantı yokken yeni av kaydedilince eski avlar duruyor {ID()}')
    E("__bh.S.catches.find(c=>c.id==='6').len='44';__bh.saveCatches(false)");W(900);E("document.querySelector('#tab-log')&&__bh.showTab('log')");E("(()=>{const o=JSON.parse(localStorage.getItem('bit_cs_del')||'[]');o.push('7');localStorage.setItem('bit_cs_del',JSON.stringify(o));__bh.S.catches=__bh.S.catches.filter(c=>c.id!=='7');__bh.saveCatches(false)})()");W(900)
    chk(ID()==('5,6,8',)*3 and E("__bh.S.catches.find(c=>c.id==='6').len")=='44' and E("__bh.S.catches[0].photo.length")==len(F),'arka arkaya kayıtta da: değişiklik ve fotoğraf yerinde');chk(U('8')is None and U('7') and U('6')['len']=='30','bu sırada sunucudaki değişmedi')
    A.reload();A.wait_for_timeout(200);E("__kes=1");W(2500);chk(ID()==('5,6,8',)*3,'uygulama kapanıp açılınca da duruyor')
    E("__kes=1");E("__bh.CS.wait=400;__bh.saveCatches(false)");W(700);E("__kes=0");A.wait_for_function("!__bh.CS.busy&&__bh.store.get('bit_cs_me',{})['8']");chkB(A,lambda:U('8') and U('6')['len']=='44' and U('7')is None and ID()==('5,6,8',)*3,'bağlantı gelince kendiliğinden gidiyor: eklenen, değişen, silinen')
    # sunucu gerçekten yanıt verince eskisi gibi: öteki telefondaki silme ve ekleme gelir
    D.pop('users/me/catches/5');D['users/me/catches/9']={'id':'9','fish':'Mırmır','date':'5 Ara','hasPhoto':False};E("__bh.csSync()");chkB(A,lambda:ID()==('6,8,9',)*3,'bağlıyken öteki telefonun silmesi ve eklemesi geliyor');chk(not A.E,f'sayfa hatası yok {A.E[:2]}')
def hesaplar(b):
    hesap('me','x');D['users/x/meras/mx']={'lat':1,'lon':2,'nm':'X merası','nt':'','up':5};D['wallet/me']={'b':60,'t':120,'d':'','n':0}
    A=tel(b,uid=None);A.evaluate(EKLE,['g1','Misafir merası']);A.evaluate(GE,['rod',{'id':'9','md':'Misafir kamışı'}]);A.evaluate("document.getElementById('accg')&&document.getElementById('accg').remove()")
    A.evaluate("__bh.FB.m||1");A.evaluate("localStorage.setItem('t_user',JSON.stringify({uid:'me'}));__bh.store.set('bit_fb',1);__bh.store.set('bit_fbu',{uid:'me',uname:'me'})");A.reload();A.wait_for_timeout(400);hazir(A)
    chk(D.get('users/me/meras/g1',{}).get('nm')=='Misafir merası' and D.get('users/me/gear/rod_9',{}).get('md')=='Misafir kamışı','misafirken eklenenler girince hesaba geçiyor')
    A.wait_for_function("__bh.ACC.k===120");chk(A.evaluate("__bh.ACC.k")==120 and A.evaluate("__bh.ACC.b")==60,'cüzdan geliyor: unvan toplama, sayı bakiyeye göre');A.evaluate("__bh.showTab('log')");A.wait_for_timeout(200);t=A.inner_text('.pft');chk('60' in t and 'Acemi Oltacı' in t,f'profilde bakiye ve unvan: {t!r}')
    chk('k' not in D['pub/me'],'uygulama unvanı kendisi yazmıyor')
    A.evaluate(EKLE,['g2','Bekleyen']);A.evaluate("__kes=1")
    git(A,"__giris('x')");chk(A.evaluate("__bh.store.get('bit_owner')")=='x' and MR(A)==['X merası'] and GR(A,'rod')==[] and A.evaluate("__bh.ACC.k")==0,'hesap değişince önceki hesabın merası, ekipmanı ve kancası görünmüyor');chk(not any(k.startswith('users/x/') and ('g1' in k or 'g2' in k or 'rod_9' in k) for k in D),'önceki hesabın kayıtları yeni hesaba yazılmıyor')
    git(A,"__giris('me')");chkB(A,lambda:MR(A)==['Bekleyen','Misafir merası'] and D.get('users/me/meras/g2',{}).get('nm')=='Bekleyen' and A.evaluate("__bh.ACC.b")==60,'geri dönünce hepsi yerinde, gönderilmemiş mera da gidiyor')
    # hesap silme
    A.evaluate("__bh.fbDelAsk()");A.click('#fbDelGo');chkB(A,lambda:not any(re.match(r'users/me(/|$)',k) for k in list(D)),'hesap silinince meralar ve ekipmanlar da siliniyor');chkB(A,lambda:len(MR(A))==2 and A.evaluate("__bh.ACC.b")==0,'telefondaki meralar kalıyor, kanca sıfırlanıyor');chk(not A.E,f'sayfa hatası yok {A.E[:2]}')
def kanca(b):
    hesap('me');bugun=time.strftime('%Y-%m-%d',time.gmtime());D['wallet/me']={'b':20,'t':20,'d':'','n':0};C=[{'id':f'10{i}','fish':'Levrek','len':'50','w':1000,'date':'1 Ara','time':'06:00','kn':0,'cx':{'t':'06:00'},'score':70} for i in range(6)]
    P=tel(b,ek={'bit_catches':C});E=P.evaluate;W=P.wait_for_timeout;P.wait_for_function("__bh.ACC.b===20");E("__bh.showTab('log')");W(200)
    chk(E("document.querySelectorAll('.pfw').length")==0 and '🪝' not in P.inner_text('#pfT') and E("!!document.querySelector('.pft svg.hk')"),'profilde uygulamanın kanca simgesi, bekleyen yokken satır yok')
    KA="([i,to])=>__bh.csKanca(to,__bh.S.catches[i])"
    chk(E(KA,[0,'all'])==10 and E(KA,[0,'all'])==0,'aynı av tek kez');E("__bh.wlDraw()");t=P.inner_text('.pfw');chk(t.strip()=='+10 kanca bekliyor · internete bağlanınca eklenecek',f'bekliyor satırı: {t!r}');chk('20' in P.inner_text('.pft b'),'sayı onaya kadar değişmiyor');P.screenshot(path=EK+'/bekliyor.png')
    st=E("(()=>{const r=document.querySelector('.pfw'),b=r.querySelector('b'),s=r.querySelector('svg');return [getComputedStyle(r).fontSize,s.getBoundingClientRect().width,getComputedStyle(b).fontWeight,r.getBoundingClientRect().height]})()");chk(st[0]=='12.5px' and st[1]==13 and st[2]=='700' and st[3]<22,f'12,5px, 13px simge, kalın sayı, tek satır {st}')
    E(KA,[1,'fr']);E("__bh.wlDraw()");chk('+15' in P.inner_text('.pfw'),'iki bekleyen toplanıyor')
    D['wallet/me/aw/100']={'a':10};D['wallet/me']={'b':30,'t':30,'d':bugun,'n':1};P.wait_for_function("__bh.wlP().length===1&&__bh.ACC.b===30",timeout=15000);W(100);chk('+5' in P.inner_text('.pfw') and '30' in P.inner_text('.pft b'),'onaylanan düşüyor, sayı güncelleniyor')
    chk(E("__bh.kncOk(__bh.S.catches[2])") and E(KA,[2,'all'])==10 and not E("__bh.kncOk(__bh.S.catches[3])") and E(KA,[3,'all'])==0,'günde ilk 3 (onaylanan + bekleyen)')
    D['wallet/me/aw/101']={'a':5};D['wallet/me/aw/102']={'a':0};D['wallet/me']={'b':35,'t':35,'d':bugun,'n':3};P.wait_for_function("!__bh.wlP().length&&__bh.ACC.b===35",timeout=15000);W(100);chk(P.query_selector('.pfw')is None and '35' in P.inner_text('.pft b'),'hepsi işlenince satır kalkıyor (sunucunun vermediği de)')
    D['wallet/me']={'b':35,'t':35,'d':'2000-01-01','n':3};P.wait_for_function("__bh.wl().d==='2000-01-01'",timeout=15000);chk(E("__bh.kncOk(__bh.S.catches[4])"),'gün değişince yeniden kazandırıyor')
    E("__bh.store.set('bit_wlp',[{id:'104',a:10,at:Date.now()-4*864e5}]);__bh.wlDraw()");chk(P.query_selector('.pfw')is None,'günlerdir onaylanmayan bekleyen düşüyor');E("__bh.store.set('bit_wlp',[])")
    # ayar sunucudan
    D['cfg/kanca']={'all':12,'fr':6,'day':1,'neu':20,'pro':40,'proOn':False};P.reload();W(400);hazir(P);P.wait_for_function("__bh.kcf('all')===12");D['wallet/me']={'b':35,'t':35,'d':'','n':0};P.wait_for_function("__bh.wl().b===35&&!__bh.wl().d",timeout=15000);E("__bh.shareFlow(__bh.S.catches[5])");W(400);t=P.inner_text('#shFl');chk('+12' in t and 'ilk 1 paylaşım' in t,'kanca değerleri uygulama güncellenmeden değişiyor');E("document.querySelector('#shFl').remove()")
    E("__bh.showTab('log')");P.click('#pfAcc');W(300);t=P.inner_text('#accv');chk('35' in t and '+12' in t and '+46' not in t and 'önizleme' not in t,'Hesabım gerçek kancayı gösteriyor');P.screenshot(path=EK+'/hesabim.png');chk(not P.E,f'sayfa hatası yok {P.E[:2]}')
    I=tel(b,dil='en',ek={'bit_catches':C,'bit_wlp':[{'id':'z','a':10,'at':int(time.time()*1000)}]},w=360);I.evaluate("__bh.showTab('log')");I.wait_for_timeout(300);t=I.inner_text('.pfw');chk('hooks pending' in t and 'online' in t and 'bek' not in t and I.evaluate("document.querySelector('.pfw').getBoundingClientRect().height")<22,f'İngilizce: {t!r}');I.screenshot(path=EK+'/en.png')
def yedek(b):
    hesap('me');G={'bit_meras':[{'id':'m1','lat':36.8,'lon':30.6,'nm':'Koy','nt':'not','at':5}],'bit_gear':{'rod':[{'id':'1','md':'Emblem'}],'bait':['Karides'],'own':['Özel'],'set':[{'id':'2','nm':'Surf','rod':'1'}]},'bit_catches':[{'id':'5','fish':'Levrek','date':'1 Ara'}]}
    A=tel(b,ek=G);J=json.loads(A.evaluate("__bh.bkData()"));K=json.loads(A.evaluate("__bh.gdJson()"));chk(all(x['meras'][0]['nm']=='Koy' and x['gear']['rod'][0]['md']=='Emblem' and len(x['catches'])==1 for x in (J,K)),'iki yedekte de meralar ve ekipmanlar var')
    D.clear();hesap('me');B=tel(b);R=lambda o:(B.evaluate("o=>{__bh.GD.msg='';return __bh.bkRestoreFile(new Blob([JSON.stringify(o)]))}",o),B.wait_for_function("__bh.GD.msg",timeout=15000),B.wait_for_timeout(300),B.evaluate("__bh.GD.msg"))[-1]
    m=R(J);chk(m=='1 av, 1 mera, 4 ekipman yedekten geri yüklendi.' and MR(B)==['Koy'] and GR(B,'set')==['Surf'] and GR(B,'own')==['Özel'],f'yeni telefona geri yükleme: {m}');ES(B);chk('users/me/meras/m1' in D,'geri yüklenen hesaba da gidiyor')
    m=R(J);chk(m=='Yedekteki kayıtların hepsi zaten var.' and len(MR(B))==1 and len(GR(B,'rod'))==1,'ikinci kez yüklenince çoğalmıyor')
    B.evaluate(SIL,'m1');ES(B);R(J);ES(B);ES(B);chk(MR(B)==['Koy'] and not D['users/me/meras/m1'].get('del'),'silinen mera yedekten bilerek geri yüklenebiliyor')
    m=R({'app':'x','v':1,'catches':[{'id':'6','fish':'Sargoz','date':'2 Ara'}]});chk(m=='1 av yedekten geri yüklendi.' and MR(B)==['Koy'],'eski yedek (v1) okunuyor');m=R([{'id':'7','fish':'Sargoz','date':'2 Ara'}]);chk(m.startswith('1 av'),'en eski yedek (düz liste) okunuyor')
    R({'catches':[],'meras':[{'id':'"><img src=x>','lat':1,'lon':1,'nm':'k'},{'id':'m7','lat':'x','lon':1,'nm':'k'},None],'gear':{'rod':[{'id':'a b','md':'k'},None],'bait':[5]}});chk(MR(B)==['Koy'] and len(GR(B,'rod'))==1 and GR(B,'bait')==['Karides'],'bozuk kayıt alınmıyor');chk(not B.E,f'sayfa hatası yok {B.E[:2]}')
def resim(b):
    hesap('me');Y={'iskatarya': 'İskatarya', 'inci-kefali': 'İnci kefali', 'kadife': 'Kadife', 'karabalik': 'Karabalık', 'kasna': 'Kasna', 'lipsoz': 'Lipsöz', 'lokum': 'Lokum - Gümüş', 'lufer': 'Lüfer', 'mavi-yuzgecli-orkinos': 'Mavi yüzgeçli orkinos', 'maya': 'Maya', 'melanurya': 'Melanurya', 'mercan': 'Mercan', 'mezgit': 'Mezgit', 'mirmir': 'Mırmır', 'orfoz': 'Orfoz', 'palamut': 'Palamut', 'perch': 'Perch', 'pisi': 'Pisi', 'pullu-sazan': 'Pullu sazan', 'sargoz': 'Sargoz', 'sarpa': 'Sarpa'}
    # v92'den gelen telefon: eski İskatarya çizimi ve kırpılmış eski Lüfer fotoğrafı saklı
    P=tel(b,ek={'bit_fimg':{'İskatarya':{'file':'local:img/iskatarya.jpg','crop':'','a':'','l':'','local':1},'Lüfer':{'file':'Ist-Bogaz-Lufer-20210922.jpg','crop':'0.1,0,0.75,0.62','a':'','l':''}}});E=P.evaluate
    boy=lambda f,k:os.path.getsize(os.path.join(BU,'..',k,f+'.jpg'));eski=[f for f in Y if open(os.path.join(BU,'..','deneme/img',f+'.jpg'),'rb').read()!=open(os.path.join(BU,'..','cizim/onayli',f+'.jpg'),'rb').read()];chk(not eski,f'21 resim onaylı dosyanın aynısı {eski}')
    chkB(P,lambda:all(E("n=>__bh.IDB.get('img',n).then(b=>b?b.size:0)",n)==boy(f,'cizim/onayli') for f,n in Y.items()),'telefondaki eski resimlerin yerine yenisi geçiyor',90) # 130 resim sırayla iner; makine doluyken tanesi yarım saniye
    sw=open(os.path.join(BU,'..','deneme/sw.js'),encoding='utf8').read();chk(all(f"'img/{f}.jpg'" in sw for f in Y),'çizimler çevrimdışı da duruyor');k=[]
    for f,n in Y.items():
        E("n=>{__bh.S.fsel=n;__bh.showTab('fish')}",n);P.wait_for_timeout(200)
        if not E("n=>!!__bh.INFO[n]&&[...document.querySelectorAll('#tab-fish .card img')].some(i=>i.naturalWidth===1000&&i.naturalHeight===667)",n):k.append(n)
        if f in('iskatarya','lufer','karabalik','lipsoz'):P.screenshot(path=f'{EK}/k_{f}.png')
    r=E(r"""()=>{const L=c=>{const v=c.match(/[\d.]+/g).slice(0,3).map(x=>(x/=255)<=.03928?x/12.92:((x+.055)/1.055)**2.4);return .2126*v[0]+.7152*v[1]+.0722*v[2]};__bh.S.fsel='Karabalık';__bh.showTab('fish');
      return ['acik','gece','turkuaz','gunbatimi','zeytin','siyah'].map(t=>{__bh.U.th=t;__bh.applyTheme();const e=document.querySelector('.fwt'),c=getComputedStyle(e),a=L(c.color),b=L(c.backgroundColor);return [t,+((Math.max(a,b)+.05)/(Math.min(a,b)+.05)).toFixed(1),Math.round(e.getBoundingClientRect().width)]})}""")
    chk(all(x[1]>=4.5 and x[2]<100 for x in r),f'"Tatlı su" etiketi her temada okunuyor, satırı kaplamıyor {r}');E("__bh.U.th='acik';__bh.applyTheme()");P.screenshot(path=EK+'/tatli.png')
    chk(not k,f'21 kartta çizim kırpılmadan görünüyor {k}');chk(not P.E,f'sayfa hatası yok {P.E[:2]}')
def kucuk(b):
    hesap('me')
    for tema,dil in(('acik','tr'),('gece','en')):
        P=tel(b,ek={'bit_set':{'age':'adult','lang':dil,'th':tema}});E=P.evaluate;W=P.wait_for_timeout
        E("(()=>{__bh.FR.on=true;__bh.FR.uid='me';__bh.FR.acc=[{id:'me_cl',f:'me',t:'cl',fn:'',fu:'',tn:'Claude',tu:'claude',st:'a',ts:{toMillis:()=>1}}];__bh.frUserMenu({uid:'cl',n:'Claude',u:'claude'})})()");W(300)
        s=lambda:E("(()=>{const b=document.querySelector('#umUnf'),v=b.querySelector('svg');return [b.textContent.trim(),v&&v.getAttribute('stroke'),v&&v.getAttribute('stroke-width'),v&&v.getBoundingClientRect().width,getComputedStyle(b).color===getComputedStyle(document.querySelector('#umX')||b).color]})()")
        a=s();chk('👋' not in a[0] and a[1:]==['#E5533D','2.9',18,True],f'{dil}: arkadaşlıktan çıkar simgesi {a}');P.screenshot(path=f'{EK}/menu-{dil}.png');P.click('#umUnf');c=s();chk(c[0]!=a[0] and c[1]=='#E5533D' and '👋' not in c[0],f'{dil}: tekrar dokun halinde de aynı simge {c[0]!r}');E("document.querySelector('#frUm').remove()")
        E("__bh.showTab('map')");W(600);r=E("(()=>{const d=__bh.mpPop(200,300,'<b style=\"color:#FF9B7A;padding-right:18px;display:block\">⛔ Illes Medes</b><div>x</div>'),b=d.querySelector('b'),L=c=>{const v=c.match(/[\\d.]+/g).slice(0,3).map(x=>(x/=255)<=.03928?x/12.92:((x+.055)/1.055)**2.4);return .2126*v[0]+.7152*v[1]+.0722*v[2]},f=L(getComputedStyle(b).color),g=L(getComputedStyle(d).backgroundColor);return [(Math.max(f,g)+.05)/(Math.min(f,g)+.05),getComputedStyle(b).color]})()");chk(r[0]>=4.5 and (tema!='acik' or r[1]=='rgb(200, 69, 47)'),f'{tema}: bölge kutusu başlığı okunuyor {r[0]:.1f} {r[1]}');P.screenshot(path=f'{EK}/kutu-{tema}.png')
        chk(E("BH_V")>=93,'sürüm 93 ya da sonrası');chk(not P.E,f'sayfa hatası yok {P.E[:2]}')
B={'esitle':esitle,'avlar':avlar,'hesaplar':hesaplar,'kanca':kanca,'yedek':yedek,'resim':resim,'kucuk':kucuk}
if len(sys.argv)<2:
    import subprocess
    P=[subprocess.Popen([sys.executable,__file__,k],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True) for k in B];k=0
    for q in P:print(q.communicate()[0],end='');k|=q.returncode
    print('SONUC',not k);sys.exit(k)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1'])
    for k in sys.argv[1:]:B[k](b)
    b.close()
sys.exit(0 if ok else 1)
