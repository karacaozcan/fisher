# v91: v90 sonrası düzeltmeler (yazı ekranı, yedek düğmesi, okundu, sohbetten profil, istekler, e-posta): python3 testler/test_v91.py [bölüm…]
import os, re, sys, functools, http.server, threading
from playwright.sync_api import sync_playwright
BU=os.path.dirname(os.path.abspath(__file__));KOK=os.path.join(BU,'..','deneme');EK=os.environ.get('EK','/tmp/v91');os.makedirs(EK,exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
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
GOR="(s=>[...document.querySelectorAll(s)].filter(n=>n.offsetWidth&&getComputedStyle(n).visibility==='visible').length)"
def yazi(yeni):
    pg=yeni(400,860);E=pg.evaluate;W=pg.wait_for_timeout;sc=lambda n:pg.screenshot(path=f'{EK}/{n}.png');g=E(FOTO%'minekop')
    for ad,ac,kok,dug in (('hikaye',"g=>__bh.stEdit({ph:g})",'#sted','#sted button'),('gonderi',"g=>__bh.poStart({img:g})",'#poed','#poed button')):
        a='#seA' if ad=='hikaye' else '#peA';pg.evaluate(ac,g);W(400);n0=E(f"{GOR}('{dug}')");chk(n0>=4,f'{ad}: düzenleme düğmeleri görünüyor ({n0})')
        pg.click(a);W(250);chk(E(f"{GOR}('{dug}')")==0,f'{ad}: yazı yazarken arkada hiç düğme yok');chk(E(f"{GOR}('#edTx button')")>=10 and E(f"getComputedStyle(document.querySelector('{kok} img')).visibility")=='visible','yazı ekranının düğmeleri ve fotoğraf duruyor');sc('y_'+ad)
        pg.set_viewport_size({'width':400,'height':520});W(250);chk(E(f"{GOR}('{dug}')")==0,'klavye açıkken de yok');sc('y_'+ad+'_klv');pg.set_viewport_size({'width':400,'height':860});W(150)
        pg.click('#etX');W(200);chk(E(f"{GOR}('{dug}')")==n0,'Vazgeç: geri geliyor');pg.click(a);W(150);pg.fill('#etT','Merhaba');pg.click('#etG');W(200);chk(E(f"{GOR}('{dug}')")==n0 and 'Merhaba' in E(f"document.querySelector('{kok}').innerText"),'Bitti: geri geliyor, yazı ekleniyor')
        pg.click(a);W(150);E("history.back()");W(400);chk(not E("!!document.querySelector('#edTx')") and E(f"!!document.querySelector('{kok}')") and E(f"{GOR}('{dug}')")==n0 and 'Merhaba' in E(f"document.querySelector('{kok}').innerText"),'telefonun geri tuşu yalnız yazı ekranını kapatıyor, hazırlanan duruyor')
        pg.click(a);W(150);E("document.querySelector('#edTx').remove()");chk(E(f"{GOR}('{dug}')")==n0,'yazı ekranı başka yoldan kapansa da geliyor');E(f"document.querySelector('{kok}').remove();document.body.style.overflow=''")
    chk(not pg.E,f'sayfa hatası yok {pg.E[:2]}')
def yedek(yeni):
    for w,dil in ((360,'tr'),(384,'tr'),(412,'tr'),(384,'en'),(360,'en')):
        pg=yeni(w,800,dil);E=pg.evaluate;E("__bh.openSet()");pg.wait_for_timeout(300);E("document.querySelector('#bkF').scrollIntoView({block:'center'})")
        r=E("""['#bkF','label[for=bkIn]'].map(s=>{const n=document.querySelector(s),b=n.getBoundingClientRect(),q=document.createRange();q.selectNodeContents(n);const c=[...q.getClientRects()].filter(x=>x.width),l=Math.min(...c.map(x=>x.left)),g=Math.max(...c.map(x=>x.right));return {t:n.innerText,s:new Set(c.map(x=>Math.round(x.top))).size,o:Math.abs((l+g)/2-(b.left+b.right)/2),tas:l<b.left||g>b.right,h:b.height,y:b.top}})""")
        chk(all(x['s']==1 and x['o']<1.5 and not x['tas'] for x in r) and r[0]['h']==r[1]['h'] and r[0]['y']==r[1]['y'],f"{w} {dil}: iki düğme tek satır, ortalı, aynı boy {[x['t'] for x in r]}");pg.screenshot(path=f'{EK}/d_{w}_{dil}.png')
        chk(E("(()=>{const i=document.querySelector('#bkIn');let k=0;i.addEventListener('click',e=>{k++;e.preventDefault()});document.querySelector('label[for=bkIn]').click();return k})()")==1,'dosya seçme açılıyor')
def okundu(yeni):
    pg=yeni();E=pg.evaluate;W=pg.wait_for_timeout;sc=lambda n:pg.screenshot(path=f'{EK}/{n}.png');t=lambda:E("document.querySelector('#ntv').innerText");Y=lambda:t().split('Daha önce')[0] if 'Yeni' in t() else ''
    ac=lambda:(E("document.querySelector('[data-bell]').click()"),W(300));kp=lambda:(pg.click('#ntv [data-x]'),W(200));nw=lambda k:E(f"document.querySelector('[data-k=\"{k}\"]').classList.contains('nw')")
    E("""(()=>{const F=__bh.FR,n=Date.now(),K=(id,k,f,nm,u,m,o)=>Object.assign({id,k,f,n:nm,u,ts:n-m*6e4,pid:'',col:'posts',sid:'',x:'',im:'',fr:false},o);window.__C=[];window.BluehookAndroid={clearNotes:t=>__C.push(...JSON.parse(t)),ver:()=>'1.8',plan:()=>'',notify(){},fcmToken:()=>''};
      F.nt=[K('lk_p4_cl','lk','cl','Claude','claude',2,{pid:'p4'}),K('cm_1','cm','ta','Tarık','tarik',5,{pid:'p4',x:'Helal'}),K('fo_de','fo','de','Deniz Akın','denizakin',8),K('mn_9','mn','ce','Cem Aydın','cemaydin',9,{pid:'p1',cid:'c9'}),K('eski','lk','ce','Cem Aydın','cemaydin',60*50,{pid:'p4'})];
      F.inM=[];F.acc=F.acc.map(a=>Object.assign(a,{ts:{toMillis:()=>n-30*864e5}}));localStorage.removeItem('bit_ntrb');localStorage.removeItem('bit_ntrd');__bh.store.set('bit_ntfs',n-864e5);__W.length=0})()""")
    ac();chk('gönderini beğendi' in Y() and 'takip etmeye' in Y() and not nw('eski'),'geçiş: v90’da okunmuş olan Daha önce altında');chk({'lkp4','cmp4'}<=set(E("__C")) or len(set(E("__C")))>=3,f'telefon çubuğu sayfa açılınca temizleniyor {sorted(set(E("__C")))}')
    kp();chk(E("[...document.querySelectorAll('[data-bell] .bdg')].every(b=>b.hidden)"),'zil sayısı sayfa açılınca sıfır');ac();chk(E("document.querySelectorAll('.ntW.nw .ntO').length")==4,'çıkıp girince dört satır da mavi noktalı');sc('o1')
    E("__W.length=0");pg.click('[data-ntg="n|lk_p4_cl"]');W(600);w=E("__W.filter(x=>x[1]==='prefs/me')");chk(len(w)>=1 and list(w[0][2]['rd'])==['lk_p4_cl'] and isinstance(w[0][2]['rb'],(int,float)),f'dokununca okundu hesaba yazılıyor {w[:1]}');ac();chk(not nw('lk_p4_cl') and nw('cm_1') and nw('fo_de'),'yalnız dokunulan Daha önce altında')
    r=E(KUTU('[data-k="fo_de"] .ntR'));pg.mouse.move(r['r']-40,r['cy']);pg.mouse.down();pg.mouse.move(r['r']-140,r['cy'],steps=5);pg.mouse.up();W(300);chk(nw('fo_de'),'kaydırmak okundu saymıyor');E("document.querySelector('.ntW.op')?.classList.remove('op')")
    kp();E("window.bhGo('cmt:p4')");W(700);E("document.querySelector('#cmtS')?.remove()");ac();chk(not nw('cm_1') and nw('mn_9'),'telefon bildirimine dokunmak o satırı okunmuş sayıyor')
    kp();E("window.bhGo('cmt:p1:c9')");W(500);E("document.querySelector('#cmtS')?.remove()");ac();chk(not nw('mn_9'),'etiket bildirimi de');kp()
    # aynı satır yeni hareketle yine Yeni olur
    E("__bh.FR.nt.find(n=>n.id==='lk_p4_cl').ts=Date.now()+12e4");ac();chk(nw('lk_p4_cl'),'aynı kayda yeni hareket gelince yine Yeni');kp()
    # yerel satır (hava)
    L=E("__bh.ntList().length");chk(L==5,'kayıtlar duruyor')
    # başka telefon
    E("(()=>{const n=Date.now();localStorage.removeItem('bit_ntrb');localStorage.removeItem('bit_ntrd');__bh.store.set('bit_ntfs',n);__W.length=0;__bh.ntRdIn({exists:()=>true},{ns:n,rb:n-864e5,rd:{cm_1:n}})})()");ac();chk(nw('fo_de') and not nw('cm_1') and not nw('eski'),'yeni telefonda hesaptaki okundu bilgisi geçerli');chk(E("!__W.some(x=>x[2]&&'rb' in x[2])"),'hesapta varsa yeniden yazılmıyor');kp()
    E("(()=>{localStorage.removeItem('bit_ntrb');localStorage.removeItem('bit_ntrd');__bh.store.set('bit_ntfs',5);__W.length=0;__bh.ntRdIn({exists:()=>true},{ns:5});__bh.ntRdIn({exists:()=>true},{ns:5})})()");chk(E("__W.filter(x=>x[2]&&x[2].rb===5).length")==1,'geçiş anı hesaba bir kez yazılıyor')
    # büyümesin
    E("(()=>{const o={},n=Date.now();for(let i=0;i<300;i++)o['k'+i]=n-1e6+i;__bh.store.set('bit_ntrd',o);__W.length=0})()");ac();pg.click('[data-ntg="n|cm_1"]');W(300);chk(E("Object.keys(__bh.store.get('bit_ntrd',{})).length")<=200 and E("__W.some(x=>x[0]==='upd'&&x[1]==='prefs/me')"),'okundu kaydı 200 satırda tutuluyor')
    E("__bh.FR.nt.push({id:'ms_cl_me',k:'ms',f:'cl',n:'Claude',u:'claude',ts:Date.now()+2e5,pid:'',x:'',im:''});__bh.FR.inM=[{id:'q',f:'cl',t:'me',x:'selam',ms:Date.now()+2e5}];document.querySelector('#cmtS')?.remove()");ac();chk(nw('ms_cl_me'),'mesaj Yeni');pg.click('[data-ntg="m|cl"]');W(300);E("__bh.chShut()");ac();chk(not nw('ms_cl_me'),'sohbeti açınca okunmuş');chk(not pg.E,f'sayfa hatası yok {pg.E[:2]}')
def hava(yeni):
    pg=yeni();E=pg.evaluate;W=pg.wait_for_timeout
    # yerel satır: hesap yokken de çalışır
    E("__bh.frStop();localStorage.removeItem('bit_ntrb');__bh.store.set('bit_ntseen',[]);__bh.WXN.A={s:0,date:'2026-12-28',line:'Bugün fırtına',det:'Rüzgâr 45 km/s.',dur:''};document.querySelector('[data-bell]').click()");W(400);k=E("[...document.querySelectorAll('#ntv .ntW.nw')].map(w=>w.dataset.k).filter(k=>k.startsWith('y|'))")
    chk(len(k)==1,f'hava uyarısı Yeni altında {k}')
    E("__bh.openNotif()");W(100);E("document.querySelector('#ntv [data-x]').click();document.querySelector('[data-bell]').click()");W(300);chk(pg.evaluate("k=>[...document.querySelectorAll('.ntW.nw')].some(w=>w.dataset.k===k)",k[0]),'yerel satır da dokunulana dek Yeni');pg.evaluate("k=>[...document.querySelectorAll('.ntW.nw')].find(w=>w.dataset.k===k).querySelector('.ntS').click()",k[0]);W(200);chk(not pg.evaluate("k=>[...document.querySelectorAll('.ntW.nw')].some(w=>w.dataset.k===k)",k[0]),'dokununca Daha önce altına geçiyor')
    chk(not pg.E,f'sayfa hatası yok {pg.E[:2]}')
def sohbet(yeni):
    pg=yeni();E=pg.evaluate;W=pg.wait_for_timeout;sc=lambda n:pg.screenshot(path=f'{EK}/{n}.png');UST="(()=>{const n=document.elementFromPoint(200,300);let e=n;while(e&&e.parentElement!==document.body)e=e.parentElement;return e&&e.id})()"
    E("document.querySelector('[data-msg]').click()");W(300);E("__bh.frChat('cl')");W(300);sc('s1');pg.click('.chU b');W(500);chk(E(UST)=='upv' and '@claude' in E("document.querySelector('#upv').innerText"),'ada dokununca profil açılıyor');sc('s2')
    E("history.back()");W(400);chk(E(UST)=='chv' and E("document.querySelector('#upv').hidden"),'telefonun geri tuşu sohbete dönüyor');pg.click('.chU .frAv');W(400);chk(E(UST)=='upv','resme dokununca da');pg.click('#upv [data-x]');W(300);chk(E(UST)=='chv','profildeki geri düğmesi sohbete dönüyor')
    pg.fill('#chv input,#chv textarea','deneme');pg.click('.chU');W(400);pg.click('#upv [data-x]');W(200);chk(E("document.querySelector('#chv input,#chv textarea').value")=='deneme','yarım mesaj silinmiyor')
    pg.click('.chU');W(400);pg.click('#upv [data-mw]');W(400);chk(E(UST)=='chv' and E("document.querySelectorAll('#chv').length")==1,'profilde "Mesaj yaz" aynı sohbete dönüyor');pg.click('.chBk');W(200);chk(E(UST)=='msgv','sonra geri Mesajlar’a dönüyor')
    E("__bh.frChat('cl')");W(200);pg.click('.chU');W(400);E("__bh.showTab('comm')");W(300);chk(not E("!!document.querySelector('#chv')") and E("document.querySelector('#msgv').hidden"),'profilden başka sekmeye geçince sohbet üstte kalmıyor');chk(not pg.E,f'sayfa hatası yok {pg.E[:2]}')
def istek(yeni):
    pg=yeni();E=pg.evaluate;W=pg.wait_for_timeout;sc=lambda n:pg.screenshot(path=f'{EK}/{n}.png');V=lambda i:E(f"(()=>{{const d=document.querySelector('#{i}');return !!d&&!d.hidden}})()")
    E("__bh.FR.inM.push({id:'z',f:'zz',t:'me',x:'selam',ms:Date.now()-9e4});document.querySelector('[data-msg]').click()");W(300);pg.click('#rqGo');W(300);n=E("document.querySelectorAll('#rqv [data-frc],#rqv .frRow,#rqv button:not([data-x])').length");chk(n>=2 and 'Merhaba' in E("document.querySelector('#rqv').innerText"),f'iki istek listede ({n})')
    E("__bh.frChat('de')");W(200);pg.click('#rqA');W(200);pg.click('.chBk');W(300);chk(V('rqv') and 'Merhaba' not in E("document.querySelector('#rqv').innerText") and 'selam' in E("document.querySelector('#rqv').innerText"),'kabul edilen satır kalkıyor, öteki istek duruyor');sc('i1')
    E("__bh.frChat('zz')");W(200);pg.click('#rqA');W(200);E("history.back()");W(400);chk(not V('chv') and not V('rqv') and V('msgv'),'son istekte telefonun geri tuşu doğrudan Mesajlar’a');chk('Merhaba' in E("document.querySelector('#msgv').innerText") and not E("!!document.querySelector('#rqGo')"),'sohbet Mesajlar’da, istek satırı yok');sc('i2');E("history.back()");W(300);chk(not V('msgv'),'bir geri daha Mesajlar’ı kapatıyor');chk(not pg.E,f'sayfa hatası yok {pg.E[:2]}')
def eposta(yeni):
    pg=yeni();E=pg.evaluate;E("""(()=>{__bh.FB.auth={currentUser:{emailVerified:true,getIdToken:async()=>'J'}};const f=window.fetch;window.__M=0;window.__ac=false;window.fetch=async(u,o)=>{if(!String(u).includes('findMail'))return f(u,o);__M++;return new Response(JSON.stringify({result:{r:__ac?{uid:'cl',u:'claude',n:'Claude'}:null}}))}})()""")
    A="__bh.frSearch('kisi@ornek.com').then(L=>L.length)";chk(E(A)==0,'ayar kapalı: bulunmuyor');E("__ac=true");chk(E(A)==1,'ayar açılınca sayfa yenilenmeden bulunuyor');E(A);chk(E("__M")==2,'bulunan kişi yeniden sorulmuyor')
AVK="""(()=>{__bh.AV.m={};__bh.AV.q.clear();const n=Date.now(),F=__bh.FR,D=__D,u=(x,h)=>'https://firebasestorage.googleapis.com/v0/b/x/o/avatars%2F'+x+'%2F'+h+'.jpg?alt=media&token=t';Object.assign(D,{'pub/cl':{uname:'claude',name:'Claude',ph:u('cl','a1b2c3d4e5f60718')},'pub/ta':{uname:'tarik',name:'Tarık',ph:u('ta','ffffffffffffffff')+'&yok'},'pub/me':{uname:'bluefisher',name:'Özcan',ph:u('me','0123456789abcdef')}});D['pub/ce'].ph=u('ce','1111111111111111');
 F.inM.push({id:'c',f:'ce',t:'me',x:'Sabah 5',ms:n});F.fi=[{id:'ce_me',f:'ce',t:'me',fn:'Cem Aydın',fu:'cemaydin',ts:{toMillis:()=>n}}];__bh.KSF.cm.p1=[{id:'c1',uid:'ce',u:'cemaydin',x:'Helal olsun, çok güzel bir av olmuş, eline sağlık abi',ts:n-9e5},{id:'c2',uid:'cl',u:'claude',x:'@cemaydin sağol',ts:n-8e5},{id:'c3',uid:'de',u:'denizakin',x:'Hangi yem?',ts:n-7e5},{id:'c4',uid:'me',u:'bluefisher',x:'Güzel',ts:n-6e5}];__bh.csRender();__bh.frRefresh()})()"""
def foto(yeni):
    pg=yeni();E=pg.evaluate;W=pg.wait_for_timeout;sc=lambda n:pg.screenshot(path=f'{EK}/{n}.png')
    pg.route('**/*yok',lambda r:r.fulfill(status=404,body=''));E("(()=>{const g=__bh.FB.m.Fs.getDoc;window.__G=[];__bh.FB.m.Fs.getDoc=r=>{__G.push(r.path);return g(r)}})()");E(AVK);W(900)
    I=lambda s:pg.evaluate("s=>[...document.querySelectorAll(s)].filter(n=>n.offsetWidth).map(n=>{const i=n.querySelector('.avI');return i&&i.naturalWidth>0?n.dataset.av:'-'+n.innerText.trim()})",s)
    k=I('#kpB .kpA');chk('cl' in k and '-DE' in k and 'me' in k and '-TA' in k,f'Keşfet: fotoğrafı olanda fotoğraf, olmayanda ve yüklenemeyende harf {k}');n=[x for x in E('__G') if x.startswith('pub/')];chk(n.count('pub/cl')==1 and n.count('pub/de')==1,f'kişi başına tek okuma {n}');chk(E("__G.filter(x=>x==='pub/ta').length")==2,'yüklenemeyen fotoğraf bir kez yeniden soruluyor');sc('f1_kesfet')
    E("__bh.cmtOpen('f:p1')");W(700);k=I('#cmtS .cmC .frAv');chk(k==['ce','cl','-D','me'] or k==['ce','cl','-DE','me'],f'yorumlar {k}');r=E("[...document.querySelectorAll('#cmtS .cmC')].map(c=>{const a=c.querySelector('.frAv').getBoundingClientRect(),b=c.querySelector('.cmBd').getBoundingClientRect();return [a.width,Math.round(b.left-a.right),b.right<=innerWidth]})");chk(all(x==[32,10,True] for x in r),f'yuvarlak 32px, yazının solunda {r[0]}');sc('f2_yorum')
    pg.click('#cmtS .cmC .frAv');W(700);chk('@cemaydin' in E("document.querySelector('#upv').innerText"),'yorumdaki fotoğraf profili açıyor');chk(I('#upv .pfV .frAv')==['ce'],'profil');sc('f3_profil');E("document.querySelector('#upv').hidden=true")
    E("__bh.cmtOpen('f:p1')");W(400);pg.click('#cmtS .cmBd > b');W(600);chk(E("!document.querySelector('#upv').hidden"),'yorumdaki ad da açıyor');E("document.querySelector('#upv').hidden=true")
    E("__bh.openMsgs()");W(400);k=I('#msgv .frAv');chk('cl' in k and 'ce' in k,f'Mesajlar {k}');sc('f4_mesaj');E("__bh.frChat('cl')");W(300);chk(I('#chv .chU .frAv')==['cl'],'sohbet başlığı');E("__bh.chShut();document.querySelector('#msgv').hidden=true")
    E("__bh.frOpen()");W(400);k=I('#frv .frAv');chk('cl' in k and 'ce' in k,f'Arkadaş bul {k}');E("document.querySelector('#frv').hidden=true;__bh.folOpen('fi')");W(400);chk(I('#folv .frAv')==['ce'],'Takipçiler');E("document.querySelector('#folv').hidden=true;__bh.openNotif()");W(400);k=I('#ntv .frAv');chk('cl' in k and 'ce' in k,f'Bildirimler {k}');sc('f5_bildirim');E("document.querySelector('#ntv').hidden=true")
    E("__bh.ST.view=__bh.stGroups();__bh.stView(__bh.stGroups().findIndex(g=>g.uid==='cl'))");W(500);chk(I('#stv .stHn [data-av]')==['cl'],'hikaye üst satırı');sc('f6_hikaye');pg.click('#stX')
    # şikâyet
    E("__W.length=0;__bh.cmComplain({u:'cemaydin',uid:'ce',fish:''})");W(200);b=pg.locator('#cmCp [data-ri]',has_text='Uygunsuz profil fotoğrafı');chk(b.count()==1,'şikâyette profil fotoğrafı seçeneği');sc('f7_sikayet');b.click();pg.click('#cpGo');W(300);w=E("__W.find(x=>x[0]==='add'&&x[1]==='reports')");chk(w and w[2]['r']=='Uygunsuz profil fotoğrafı' and w[2]['pk']=='ph:1111111111111111' and w[2]['tg']=='ce' and len(w[2])==6,f'o anki fotoğrafın kimliğiyle kaydoluyor {w and w[2]}')
    E("__bh.cmComplain({u:'denizakin',uid:'de',fish:''})");W(200);chk(pg.locator('#cmCp',has_text='Uygunsuz profil fotoğrafı').count()==0,'fotoğrafı olmayanda seçenek yok');E("document.querySelector('#cmCp').remove()")
    # değişince
    E("__bh.avSet('cl',__D['pub/cl'].ph.replace('a1b2c3d4e5f60718','2222222222222222'))");W(300);chk(E("[...document.querySelectorAll('[data-av=cl] .avI')].every(i=>i.src.includes('2222222222222222'))"),'fotoğraf değişince açık ekranda yenileniyor');E("__bh.avSet('cl','')");chk(E("document.querySelectorAll('[data-av=cl] .avI').length")==0,'silinince harfler geliyor')
    E("__bh.avSet('cl',__D['pub/cl'].ph)");E("__bh.FR.bo=[{id:'me_cl',f:'me',t:'cl'}];__bh.frRefresh()");W(200);chk(E("document.querySelectorAll('[data-av=cl] .avI').length")==0,'engellenince fotoğraf kalkıyor');E("__bh.FR.bo=[];__bh.FR.bi=['cl'];__bh.frRefresh()");chk(E("__bh.avU('cl')")=='','engelleyen kişide de');E("__bh.FR.bi=[]");chk(E("__bh.avU('cl')")!='','engel kalkınca geri geliyor')
    chk(E("(()=>{__bh.avSet('x9','javascript:alert(1)');return __bh.avU('x9')})()")=='','yalnız https adres');chk(not pg.E,f'sayfa hatası yok {pg.E[:2]}')
    pg=yeni(400,860,'en');E=pg.evaluate;E(AVK);pg.wait_for_timeout(700);E("__bh.cmComplain({u:'cemaydin',uid:'ce',fish:''})");pg.wait_for_timeout(300);chk('Inappropriate profile photo' in E("document.querySelector('#cmCp').innerText"),'İngilizcesi')
B={'foto':foto,'yazi':yazi,'yedek':yedek,'okundu':okundu,'hava':hava,'sohbet':sohbet,'istek':istek,'eposta':eposta}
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
