# v92: yaş/dil kaydı, boş fotoğraf yanıtı, yorum sayısı, İspanya–Fransa bölgeleri: python3 testler/test_v92.py [bölüm…]
import os, re, sys, functools, http.server, threading
from playwright.sync_api import sync_playwright
BU=os.path.dirname(os.path.abspath(__file__));KOK=os.path.join(BU,'..','deneme');EK=os.environ.get('EK','/tmp/v92');os.makedirs(EK,exist_ok=True)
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
def yas(yeni):
    pg=yeni(400,860);E=pg.evaluate;W=pg.wait_for_timeout
    # sunucudaki hesap kaydı: 18 altı; telefon henüz bağlanmamışken 18 üstü seçiliyor
    E("""(()=>{const F=__bh.FB;__D['users/me']={age:'minor',lang:'tr',uname:'bluefisher'};__bh.store.set('bit_owner','me');__bh.store.set('bit_fb',1);__bh.store.set('bit_fbu',{uid:'me',uname:'bluefisher'});__bh.U.age='minor';__bh.store.set('bit_set',__bh.U);
     const s=F.m.Fs.setDoc;window.__KES=0;F.m.Fs.setDoc=async(r,v,o)=>{if(window.__KES)throw {code:'unavailable'};__W.push(['set',r.path,v]);__D[r.path]=Object.assign({},o&&o.merge?__D[r.path]:{},v)};F.ready=false;F.user=null})()""")
    sec=lambda k,v:(E("__bh.openSet()"),W(200),E(f"document.querySelector('#setv [data-k={k}][data-v={v}]').click()"),W(150))
    BAG="(async()=>{__bh.FB.ready=true;__W.length=0;await __bh.fbOnUser0({uid:'me',providerData:[],emailVerified:true})})()"
    sec('age','adult');chk(E("__bh.U.age")=='adult','bağlantı yokken 18 üstü seçildi')
    E(BAG);W(300);chk(E("__bh.U.age")=='adult','bağlanınca seçim eski yaşla ezilmiyor');chk(E("__D['users/me'].age")=='adult','bekleyen yaş sunucuya gidiyor')
    n=E("__W.filter(x=>x[1]==='users/me').length");E(BAG);W(200);chk(E("__W.filter(x=>x[1]==='users/me').length")==0,f'gönderilen değişiklik yeniden gönderilmiyor ({n})')
    # başka telefonda değişen yaş yine gelir
    E("__D['users/me'].age='minor'");E(BAG);W(200);chk(E("__bh.U.age")=='minor','bekleyen değişiklik yoksa sunucudaki yaş geliyor')
    # gönderilemezse saklı kalır, uygulama kapanıp açılsa da
    E("window.__KES=1");sec('age','adult');chk('adult' in E("localStorage.getItem('bit_prp')||''"),'gönderilemeyen değişiklik telefonda saklanıyor')
    E(BAG);W(200);chk(E("__bh.U.age")=='adult' and E("__D['users/me'].age")=='minor','hâlâ gönderilemiyorsa seçim duruyor');E("window.__KES=0");E(BAG);W(200);chk(E("__D['users/me'].age")=='adult' and 'adult' not in E("localStorage.getItem('bit_prp')||''"),'bağlantı gelince gidiyor')
    # dil: yaşa dokunmadan
    E("__bh.FB.ready=false;__D['users/me'].age='minor'");sec('lang','en');E(BAG);W(200);chk(E("__D['users/me'].lang")=='en','bekleyen dil gidiyor');chk(E("__D['users/me'].age")=='minor' and E("__bh.U.age")=='minor','dil değişikliği eski yaşı sunucuya yazmıyor');sec('lang','tr')
    # başka hesabın bekleyeni karışmaz
    E("__bh.FB.ready=false");sec('age','adult');E("__D['users/x']={age:'minor',lang:'tr'};__bh.store.set('bit_owner','x');__bh.FB.ready=true");E("__bh.fbOnUser0({uid:'x',providerData:[]})");W(200);chk(E("__D['users/x'].age")=='minor' and E("__bh.U.age")=='minor','bekleyen değişiklik başka hesaba yazılmıyor')
    chk(not pg.E,f'sayfa hatası yok {pg.E[:2]}')
def bosfoto(yeni):
    pg=yeni(400,860);E=pg.evaluate;W=pg.wait_for_timeout
    E("(()=>{const g=__bh.FB.m.Fs.getDoc;window.__G=[];__bh.FB.m.Fs.getDoc=r=>{__G.push(r.path);return g(r)};__D['pub/cl']={uname:'claude',name:'Claude'};__bh.AV.m={};__bh.AV.q.clear();__bh.showTab('comm');__bh.renderComm();__bh.frRefresh()})()");W(500)
    n=lambda:E("__G.filter(x=>x==='pub/cl').length");a=n();chk(a==1 and E("__bh.AV.m.cl[0]")=='','fotoğrafı olmayan kişi soruldu')
    yas=lambda dk:E(f"(()=>{{__bh.AV.m.cl[1]=Date.now()-{dk}*6e4;__bh.AV.q.clear();__bh.renderComm()}})()")
    yas(1);W(300);chk(n()==a,'boş yanıt bir dakika sonra yeniden sorulmuyor')
    E("__D['pub/cl'].ph='https://firebasestorage.googleapis.com/v0/b/x/o/avatars%2Fcl%2Fa1b2c3d4e5f60718.jpg?alt=media&token=t'");yas(3);W(600)
    chk(n()==a+1 and E("!!document.querySelector('#kpB [data-av=cl] .avI')"),'üç dakika sonra yeniden sorulup Keşfet\'te fotoğraf çıkıyor')
    yas(30);W(300);chk(n()==a+1,'dolu yanıt bir saat geçerli kalıyor');yas(61);W(300);chk(n()==a+2,'bir saat sonra yenileniyor')
def yorum(yeni):
    pg=yeni(400,860);E=pg.evaluate;W=pg.wait_for_timeout
    E("__bh.showTab('comm');__bh.cmtOpen('f:p1')");W(500);E("__W.length=0");pg.fill('#cmtS .cmIn','Eline sağlık');pg.click('#cmtS .cmGo');W(400)
    w=E("__W.filter(x=>x[0]==='set'||x[0]==='upd').map(x=>[x[0],x[1],x[2]])");u=[x for x in w if x[0]=='upd' and 'cm' in x[2]];c=[x for x in w if '/cmts/' in x[1]]
    chk(len(u)==1 and len(c)==1 and u[0][2]['cm']==1 and u[0][2].get('lc')==c[0][1].split('/')[-1],f'yorumla birlikte kimliği de yazılıyor {u}')
    sil=lambda:(E("""(()=>{__bh.KSF.cm.p1=[{id:'b1',uid:'me',u:'bluefisher',x:'Sil beni',ts:Date.now()}];document.querySelector('#cmtS')&&document.querySelector('#cmtS').remove();__W.length=0;__bh.cmtOpen('f:p1')})()"""),W(400),pg.click('#cmtS [data-cmdel]'),W(100),pg.click('#cmtS [data-cmdel]'),W(400))
    sil();w=E("__W.filter(x=>x[1].startsWith('posts/')).map(x=>[x[0],x[1],x[2]||{}])");chk([x[0] for x in w]==['del','upd'] and w[0][1].endswith('/cmts/b1') and w[1][2]=={'cm':-1,'lc':'b1'},f'silme ve sayı düşürme tek işlemde {w}')
    E("(()=>{const Fs=__bh.FB.m.Fs,o=Fs.writeBatch;Fs.writeBatch=()=>{const b=o();return Object.assign({},b,{delete(){},update(){},commit:async()=>{throw {code:window.__kod}}})};window.__kod='permission-denied'})()")
    sil();chk(E("__W.filter(x=>x[1].startsWith('posts/')).map(x=>x[0]+x[1]).join()").endswith('/cmts/b1') and 'Yorum silindi.' in E("document.body.innerText"),'sayı tutmayan eski kayıtta yorum yine silinebiliyor')
    W(3500);E("window.__kod='unavailable'");sil();chk(E("__W.filter(x=>x[1].startsWith('posts/')).length")==0 and 'Olmadı.' in E("document.body.innerText"),'bağlantı yoksa uyarı çıkıyor');chk(not pg.E,f'sayfa hatası yok {pg.E[:2]}')
import json
VERI=json.load(open(os.path.join(BU,'..','notlar','ispanya-fransa-bolgeler.json'),encoding='utf8'))
def bolge(yeni):
    pg=yeni(400,860);E=pg.evaluate
    chk(E("[__bh.BANS.filter(b=>b.cc&&b.cc!=='FR').length>=295,__bh.BANS.filter(b=>b.cc==='FR').length,new Set(__bh.BANS.map(b=>b.id||b.n)).size===__bh.BANS.length,__bh.BNOTES.length,__bh.BNOTES.filter(n=>!n.x).length]")==[True,sum(z['cc']=='FR' for z in VERI['zones']),True,57,29],'eski bölge ve notlar duruyor, yenileri eklendi, kimlikler tek')
    r=pg.evaluate("""V=>V.zones.map(z=>{const B=__bh.BANS.find(b=>b.id===z.id);if(!B)return z.id+' yok';/* içeride bir nokta: ızgarada ara */const la=z.poly.map(p=>p[0]),lo=z.poly.map(p=>p[1]),a=Math.min(...la),b=Math.max(...la),c=Math.min(...lo),d=Math.max(...lo);let ic=null;for(let i=1;i<60&&!ic;i++)for(let j=1;j<60&&!ic;j++){const x=a+(b-a)*i/60,y=c+(d-c)*j/60;if(__bh.banIn(B,x,y))ic=[x,y]}
      if(!ic)return z.id+' içi bulunamadı';const s=__bh.banAt(...ic);if(!s||(s!==B&&s.rod&&!z.rod))return z.id+' içeride çıkmıyor';if(__bh.banIn(B,b+.02,d+.02)||__bh.banIn(B,a-.02,c-.02))return z.id+' dışarıda çıkıyor';
      for(const h of z.ho||[]){const m=[h.reduce((t,p)=>t+p[0],0)/h.length,h.reduce((t,p)=>t+p[1],0)/h.length];if(h.length===4&&__bh.banIn(B,...m))return z.id+' ada boşluğu'}return ''}).filter(Boolean)""",VERI)
    chk(r==[],f'38 bölgenin hepsi içeride çıkıyor, dışarıda çıkmıyor {r}')
    r=pg.evaluate("V=>V.notes.filter(n=>{const a=__bh.noteAt(...n.c),b=__bh.noteAt(n.c[0]+n.r*1.05/110540,n.c[1]);return !a||!a.x||(b&&b.n===n.n)}).map(n=>n.n)",VERI);chk(r==[],f'28 notun hepsi yalnız kendi dairesinde {r}')
    i=pg.evaluate("V=>{const z=V.zones.find(z=>!z.rod),B=__bh.BANS.find(b=>b.id===z.id);__bh.banIn(B,0,0);for(let i=1;i<60;i++)for(let j=1;j<60;j++){const x=B.bb[0]+(B.bb[2]-B.bb[0])*i/60,y=B.bb[1]+(B.bb[3]-B.bb[1])*j/60;if(__bh.banIn(B,x,y))return !!__bh.catchBan({lat:x,lon:y})}}",VERI);chk(i and not E("!!__bh.catchBan({lat:42.31,lon:3.31})"),'"olabilir" notu av kaydını ve paylaşımı engellemiyor')
    chk(not pg.E,f'sayfa hatası yok {pg.E[:2]}')
def harita(yeni):
    HR="""([la,lo,zm])=>{const M=__bh.MP;M.eng='l';let c=[la,lo],k=zm;M.map={latLngToContainerPoint:q=>({x:200+(q[1]-c[1])*k*Math.cos(c[0]*Math.PI/180),y:260-(q[0]-c[0])*k}),containerPointToLatLng:q=>({lat:c[0]+(260-q[1])/k,lng:c[1]+(q[0]-200)/k/Math.cos(c[0]*Math.PI/180)}),getZoom:()=>11,getBounds:()=>({getSouth:()=>c[0]-300/k,getNorth:()=>c[0]+300/k,getWest:()=>c[1]-300/k,getEast:()=>c[1]+300/k})};
      let d=document.querySelector('#dnm');if(!d){d=document.createElement('div');d.id='dnm';d.style.cssText='position:fixed;inset:0 0 auto 0;height:560px;z-index:9000;background:#3b6d92';d.innerHTML='<canvas width="800" height="1120" style="width:400px;height:560px"></canvas>';document.querySelectorAll('#mpban').forEach(x=>x.remove());const b=document.createElement('div');b.id='mpban';b.className='mpban';d.appendChild(b);document.body.appendChild(d)}
      const g=d.querySelector('canvas').getContext('2d');g.setTransform(2,0,0,2,0,0);g.clearRect(0,0,400,560);M.cx=g;__bh.S.pt={lat:la,lon:lo};__bh.S.banX=null;__bh.mpDraw();__bh.applyLang()}"""
    for dil in ('tr','en'):
        pg=yeni(400,860,dil);E=pg.evaluate;W=pg.wait_for_timeout;t=lambda:E("document.querySelector('#mpban').innerText");sc=lambda n:pg.screenshot(path=f'{EK}/{n}_{dil}.png',clip={'x':0,'y':0,'width':400,'height':560})
        E("(()=>{const o=CanvasRenderingContext2D.prototype,a=o.arc,s=o.setLineDash;window.__A=[];o.arc=function(x,y,r){__A.push(Math.round(r));return a.apply(this,arguments)};o.setLineDash=function(v){if(v.length)__A.push('kesik');return s.apply(this,arguments)}})()")
        say=lambda n:E("r=>__A.some((x,i)=>x===r&&__A[i+1]==='kesik')".replace('r=>','(r=>')+f")({n})")
        N=VERI['notes'][0];E("__A.length=0");pg.evaluate(HR,[N['c'][0],N['c'][1],2000]);W(200);r=round(N['r']/110540*2000);x=t();sc('not')
        if dil=='tr':
            chk(x.startswith('Yasak bölge olabilir. Cap de Creus: Resmî kaynaklardan kontrol edin.') and 'yerel av yasakları' not in x,f'not şeridi {x[:90]!r}');chk(say(r),'haritada kesik daire')
            pg.click('#mpban .mpbx');W(100);chk(t()=='ⓘ Yasak bölge olabilir','kapatınca küçük düğme');sc('kucuk');pg.click('#mpban');W(100);chk('Resmî' in t(),'dokununca yeniden açılıyor')
            E("__A.length=0;__bh.mlSt().ban=0;__bh.mpDraw()");chk(not say(r),'yasak alanlar kapalıyken daire yok');E("__bh.mlSt().ban=1")
            pg.evaluate(HR,[41.24,9.43,2000]);W(150);chk(t().startswith('Bu bölgede yerel av yasakları var. La Maddalena'),'eski not aynen duruyor');pg.click('#mpban .mpbx');W(100);chk(t()=='ⓘ Yerel yasak','eski notun küçük düğmesi aynı')
        else:
            chk(x.startswith('Possible restricted area.') and not re.search('[ğışŞİ]',x),f'İngilizce not {x!r}');pg.click('#mpban .mpbx');E("__bh.applyLang()");W(100);chk(t()=='ⓘ Possible restricted area',f'İngilizce küçük düğme {t()!r}')
        Z=next(z for z in VERI['zones'] if z['cc']=='FR' and not z.get('rod'));ic=pg.evaluate("z=>{const B=__bh.BANS.find(b=>b.id===z);__bh.banIn(B,0,0);for(let i=1;i<60;i++)for(let j=1;j<60;j++){const x=B.bb[0]+(B.bb[2]-B.bb[0])*i/60,y=B.bb[1]+(B.bb[3]-B.bb[1])*j/60;if(__bh.banIn(B,x,y))return [x,y]}}",Z['id'])
        pg.evaluate(HR,[ic[0],ic[1],6000]);W(200);x=t();sc('bolge');
        chk([pg.evaluate("t=>{__bh.U.th=t;__bh.applyTheme();return getComputedStyle(document.querySelector('#mpban .bsrc')).color}",x) for x in ('koyu','acik')]==['rgb(159, 182, 204)']*2,'şeritteki kaynak yazısı iki temada da gri-mavi')
        chk(pg.evaluate("()=>{const d=document.createElement('div');d.innerHTML='<p class=bsrc>x</p>';document.body.appendChild(d);const c=getComputedStyle(d.firstChild).color;d.remove();return c}")=='rgb(79, 106, 134)','açık zeminli kutuda yazı koyu kalıyor');sc('bolge');chk((Z['n'] in x and x.startswith('Seçtiğiniz bölge yasak avlanma')) if dil=='tr' else (VERI['en'][Z['n']] in x and not re.search('[ğışŞİ]',x)),f'{dil} bölge şeridi {x[:110]!r}')
        if dil=='en':
            k=pg.evaluate("""V=>{const d=document.createElement('div');document.body.appendChild(d);const T=[...new Set([...V.zones,...V.notes].flatMap(z=>[z.n,z.t,z.src]))];d.innerHTML=T.map(()=>'<p></p>').join('');[...d.children].forEach((p,i)=>p.textContent=T[i]);__bh.applyLang();const r=[...d.children].map((p,i)=>[T[i],p.textContent,V.en[T[i]]]).filter(x=>x[1]!==x[2]).map(x=>x.slice(0,2));d.remove();return r}""",VERI);chk(k==[],f'bütün bölge metinlerinin İngilizcesi {k[:3]}')
        chk(not pg.E,f'sayfa hatası yok {pg.E[:2]}')
def resim(yeni):
    pg=yeni(400,860);E=pg.evaluate;W=pg.wait_for_timeout
    Y={'iskarmoz':'Iskarmoz','iskatarya':'İskatarya','iskorpit':'İskorpit','isparoz':'İsparoz','istavrit':'İstavrit','izmarit':'İzmarit','kalkan':'Kalkan balığı','karagoz':'Karagöz','kirlangic':'Kırlangıç','kolyoz':'Kolyoz','kum-gridasi':'Kum gridası','kupez':'Kupez','lambuka':'Lambuka'}
    r=pg.evaluate("Y=>Promise.all(Object.entries(Y).map(([f,n])=>new Promise(r=>{const i=new Image();i.onload=()=>r(__bh.FIMG_F[n].split('?')[0]==='local:img/'+f+'.jpg'&&i.naturalWidth===1000&&i.naturalHeight===667&&!!__bh.INFO[n]);i.onerror=()=>r(false);i.src='img/'+f+'.jpg'})))",Y);chk(len(r)==13 and all(r),f'13 yeni çizim doğru karta bağlı {r}')
    sw=open(os.path.join(BU,'..','deneme','sw.js'),encoding='utf8').read();chk(all(f"'img/{f}.jpg'" in sw for f in Y),'çizimler çevrimdışı da duruyor')
    W(2500);k=[]
    for f,n in Y.items():
        pg.evaluate("n=>{__bh.S.fsel=n;__bh.showTab('fish')}",n);W(250)
        if not E("[...document.querySelectorAll('#tab-fish .card img')].some(i=>i.naturalWidth===1000&&i.naturalHeight===667)"):k.append(n)
        if f in('kalkan','iskorpit'):pg.screenshot(path=f'{EK}/k_{f}.png')
    chk(k==[],f'kartlarda çizim görünüyor {k}');chk(not pg.E,f'sayfa hatası yok {pg.E[:2]}')
B={'yas':yas,'bosfoto':bosfoto,'yorum':yorum,'bolge':bolge,'harita':harita,'resim':resim}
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
