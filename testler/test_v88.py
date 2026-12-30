# v88: hikaye/gönderi düzenleme, tek sayfa Keşfet, mesaj istekleri, otomatik takip, profil: python3 testler/test_v88.py
import os, sys, functools, http.server, threading
from playwright.sync_api import sync_playwright
BU=os.path.dirname(os.path.abspath(__file__));KOK=os.path.join(BU,'..','deneme');EK=os.environ.get('EK','/tmp/v88');os.makedirs(EK,exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=KOK));threading.Thread(target=srv.serve_forever,daemon=True).start()
URL=f'http://127.0.0.1:{srv.server_port}/'
ok=True
def chk(c,m):
    global ok;print(('✅ ' if c else '❌ ')+m);ok=ok and bool(c)
FO=os.environ.get('FOTO',os.path.join(KOK,'img','minekop.jpg'))
def yol(r):
    u=r.request.url
    if '127.0.0.1' in u:return r.continue_()
    if 'firebasestorage' in u:return r.fulfill(path=FO if 'dik' in u else os.path.join(KOK,'img','levrek.jpg'),headers={'access-control-allow-origin':'*','content-type':'image/jpeg'})
    if 'bigdatacloud' in u:return r.fulfill(json={'locality':'Muratpaşa','principalSubdivision':'Antalya'},headers={'access-control-allow-origin':'*'})
    return r.abort()
KUR="""(()=>{const F=__bh.FR,W=window.__W=[],D=window.__D={},DEL={};
 const Fs={doc:(a,...p)=>a&&a.path&&!p.length?{path:a.path+'/yeni'+(W.length+1),id:'yeni'+(W.length+1)}:{path:(a&&a.path?[a.path]:[]).concat(p).join('/'),id:p[p.length-1]},collection:(a,...p)=>({path:(a&&a.path?[a.path]:[]).concat(p).join('/')}),
  query:(c,...w)=>({path:c.path,w}),where:(f,o,v)=>({f,o,v}),limit:n=>({n}),orderBy:()=>({}),documentId:()=>'id',startAt:()=>({}),endAt:()=>({}),
  setDoc:async(r,v)=>{if(window.__RED&&r.path.startsWith(window.__RED))throw {code:'permission-denied'};W.push(['set',r.path,v]);D[r.path]=v},addDoc:async(c,v)=>{if(window.__RED&&c.path.startsWith(window.__RED))throw {code:'permission-denied'};W.push(['add',c.path,v])},updateDoc:async(r,v)=>{W.push(['upd',r.path,v])},deleteDoc:async r=>{W.push(['del',r.path]);delete D[r.path]},
  getDoc:async r=>({id:r.path.split('/').pop(),exists:()=>r.path in D,data:()=>D[r.path]}),
  getDocs:async q=>({docs:Object.keys(D).filter(k=>k.startsWith(q.path+'/')&&!k.slice(q.path.length+1).includes('/')&&(q.w||[]).every(w=>!w.f||(w.o==='array-contains'?(D[k][w.f]||[]).includes(w.v):D[k][w.f]===w.v))).map(k=>({id:k.split('/').pop(),data:()=>D[k]}))}),
  onSnapshot:()=>()=>{},serverTimestamp:()=>({toMillis:()=>Date.now()}),increment:n=>n,Timestamp:{fromMillis:m=>({toMillis:()=>m})},writeBatch:()=>({set(r,v){W.push(['set',r.path,v])},update(r,v){W.push(['upd',r.path,v])},delete(r){W.push(['del',r.path])},commit:async()=>{}})};
 const St={ref:(a,p)=>({p}),uploadString:async(r,d)=>{W.push(['foto',r.p,d.length]);window.__SON=d},getDownloadURL:async r=>'https://firebasestorage.googleapis.com/v0/b/x/o/dik'+encodeURIComponent(r.p),deleteObject:async()=>{},getBytes:async()=>{const b=await (await fetch('img/minekop.jpg')).arrayBuffer();return b}};
 __bh.FB.m={Fs,St,Au:{}};__bh.FB.db={};__bh.FB.ready=true;__bh.FB.user={uid:'me'};F.on=true;F.uid='me';F.first={r:false,m:false,q2:true,fi:false};F.foOk=true;
 __bh.store.set('bit_fbu',{uid:'me',uname:'bluefisher',name:'Özcan'});
 const n=Date.now(),ts=m=>({toMillis:()=>n-m*6e4});
 F.acc=[{id:'me_cl',f:'me',t:'cl',fn:'Özcan',fu:'bluefisher',tn:'Claude',tu:'claude',st:'a',ts:ts(60)},{id:'me_ce',f:'me',t:'ce',fn:'Özcan',fu:'bluefisher',tn:'Cem Aydın',tu:'cemaydin',st:'a',ts:ts(60)}];
 F.req=[];F.bo=[];F.bi=[];F.fo=[{id:'me_ta',f:'me',t:'ta',tn:'Tarık',tu:'tarik'}];F.fi=[];F.inM=[{id:'a',f:'cl',t:'me',x:'Bugün suya iniyor musun?',ms:n-6e4},{id:'b',f:'de',t:'me',x:'Merhaba, paylaştığın minekopu hangi yemle tuttun?',ms:n-3e4}];F.outM=[];
 D['pub/de']={uname:'denizakin',name:'Deniz Akın'};D['pub/ce']={uname:'cemaydin',name:'Cem Aydın',k:1200,ds:['surf','lrf'],fi:118,fo:96,st:[{n:'Surf seti',r:'Daiwa Emblem Surf 4,20 m',m:'Daiwa Emblem 45',i:'Daiwa Tournament 0,28 mm',l:''}]};
 const U=s=>'https://firebasestorage.googleapis.com/v0/b/x/o/'+s;window.__U=U;
 const P=window.__P=(id,uid,u,o)=>Object.assign({fs:1,id,col:'posts',uid,u,ini:u.slice(0,2).toUpperCase(),c:'#82B6E0',fish:'',len:0,w:0,bait:'—',reg:'Konyaaltı civarı',loc:'bolge',fr:true,fo:false,lk:3,cm:0,sc:'—',cx:{},photo:U('dik1'),ts:n-36e5,h:1,bg:['#2F6E8E','#123A52'],fc:'#B9C8D3',note:'',tg:[],tu:[],pbg:''},o);
 __bh.KSF.on=true;__bh.KSF.loaded=true;__bh.KSF.pub=[P('p1','cl','claude',{ts:n-9*6e4,tg:['me'],tu:['bluefisher'],note:'Kar manzarasında ilk deneme'}),P('p2','de','denizakin',{ts:n-2*36e5,lk:12}),P('p3','de','denizakin',{ts:n-3*36e5,fish:'Minekop',len:57,w:4200,bait:'Boru kurdu',sc:84,photo:U('yatay1'),cx:{t:'05:10'}}),P('p4','me','bluefisher',{ts:n-4*36e5,mine:1}),P('p5','ta','tarik',{ts:n-5*36e5,photo:'',fish:'Levrek',len:61,w:0,sc:70}),P('p6','ce','cemaydin',{ts:n-6*36e5,mera:1,mn:'Koy',card:U('dik2')})];
 const S=(id,uid,u,o)=>Object.assign({id,uid,u,ts:n-6e5,ex:n+7e7,fr:false,rp:true,nt:true,rd:['me'],ph:U('dik1'),ov:[],bg:'',tg:[],sh:null},o);
 __bh.ST.me=[S('s0','me','bluefisher',{ph:U('dik0')})];__bh.ST.inn=[S('s1','cl','claude',{ov:__bh.ovCl([{t:'t',x:'Sabahın ilk atışı',px:.5,py:.36,s:1,r:0,c:'#FFFFFF'},{t:'l',x:'Muratpaşa',px:.25,py:.7,s:1.1,r:-3},{t:'m',x:'bluefisher',u:'me',px:.62,py:.78,s:1.1}]),tg:['me']}),S('s2','ce','cemaydin',{ts:n-9e5,bg:'mavi',ph:U('yatay')})];
 F.nt=[{id:'tp_p1_me',f:'cl',n:'Claude',u:'claude',k:'tp',pid:'p1',col:'posts',im:U('dik1'),ts:n-12e4,x:''},{id:'ts_s1_me',f:'cl',n:'Claude',u:'claude',k:'ts',sid:'s1',fr:false,im:U('dik1'),ts:n-36e5,x:''},{id:'rp_c1',f:'ce',n:'Cem Aydın',u:'cemaydin',k:'rp',pid:'p1',col:'posts',im:'',ts:n-5e5,x:'sağol abi'}];
 window.__bekle=ms=>new Promise(r=>setTimeout(r,ms));__bh.showTab('comm')})()"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1'])
    def yeni(w=400,h=860,dil='tr',yas='adult'):
        cx=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True);pg=cx.new_page();pg.E=[]
        pg.on('pageerror',lambda e:pg.E.append(str(e)));pg.route('**/*',yol)
        pg.add_init_script("localStorage.setItem('bit_onb','1');localStorage.setItem('bit_accq','1');localStorage.setItem('bit_set',JSON.stringify({age:'%s',lang:'%s'}));localStorage.setItem('bit_lastgps',JSON.stringify({lat:36.88,lon:30.7}));"%(yas,dil))
        pg.goto(URL);pg.wait_for_timeout(1800);pg.evaluate(KUR);pg.wait_for_timeout(500);return pg
    pg=yeni();E=pg.evaluate;W=pg.wait_for_timeout;sc=lambda n:pg.screenshot(path=f'{EK}/{n}.png')
    # --- Keşfet
    for (w,h) in [(400,860),(320,568),(360,640),(412,915)]:
        pg.set_viewport_size({'width':w,'height':h});W(150);E("__bh.showTab('today');__bh.showTab('comm')");W(200)
        r=E("""(()=>{const b=document.querySelector('#kpB'),H=b.clientHeight,n=document.querySelector('nav.tabs').getBoundingClientRect().top;return {H,n,b:b.getBoundingClientRect().bottom,o:[...b.children].map(s=>{const a=s.querySelector('.kpBr').getBoundingClientRect(),i=s.querySelector('.kpI').getBoundingClientRect(),q=s.getBoundingClientRect();return [Math.round(q.height),Math.round(q.bottom-a.bottom),Math.round(i.height)]})}})()""")
        chk(all(x[0]==r['H'] for x in r['o']) and abs(r['b']-r['n'])<=1,f'{w}x{h}: her gönderi tam bir ekran, alt menünün üstünde bitiyor {r["H"]}')
        chk(all(x[1]>=0 and x[2]>=84 for x in r['o']),f'{w}x{h}: beğeni/yorum/av raporu aynı ekranda, fotoğraf alanı {[x[2] for x in r["o"]]}')
        sc(f'kesfet_{w}')
    pg.set_viewport_size({'width':400,'height':860});W(200);E("__bh.showTab('today');__bh.showTab('comm')");W(300)
    pg.mouse.move(200,400);pg.mouse.wheel(0,400);W(900)
    y=E("(()=>{const b=document.querySelector('#kpB');return [b.scrollTop,b.clientHeight]})()");chk(y[0]==y[1],f'bir kaydırma = bir gönderi {y}');sc('kesfet_2')
    chk(E("getComputedStyle(document.querySelector('#kpTp')).visibility")=='hidden','ikinci gönderide üst bölüm yok')
    E("__bh.KSF.pub[0].lk=9;__bh.csRender()");chk(E("document.querySelector('#kpB').scrollTop")==y[0] and '9' in E("document.querySelector('[data-kp=\"f:p1\"] .pcN').textContent"),'yeni beğeni gelince ekran zıplamıyor, sayı tazeleniyor')
    E("__bh.KSF.pub.unshift(__P('p0','de','denizakin',{ts:Date.now()}));__bh.csRender()");W(200);chk(E("__bh.KP.cur")=='f:p2' and E("(()=>{const b=document.querySelector('#kpB');return b.scrollTop/b.clientHeight})()")==2,'üste yeni gönderi gelince okunan gönderide kalıyor');E("__bh.KSF.pub.shift();__bh.csRender()")
    pg.mouse.wheel(0,400);W(900);sc('kesfet_3')
    t=lambda k:E(f"document.querySelector('[data-kp=\"f:{k}\"]').innerText")
    chk('Mesaj yaz' in t('p1') and 'Takip et' not in t('p1'),'arkadaşın gönderisinde Mesaj yaz var, Takip et yok');chk('Mesaj yaz' in t('p5'),'takip edilende Mesaj yaz');chk('Takip et' in t('p2'),'takip edilmeyende Takip et')
    chk('Rüzg' not in t('p3') and 'Dalga' not in t('p3') and 'Av raporu' in t('p3'),'kartta hava bilgisi yok, Av raporu düğmesi var')
    mn=lambda k:(pg.locator(f'[data-kp="f:{k}"] [data-pm]').click(),W(300),E("document.querySelector('#frUm').innerText"),E("document.querySelector('#frUm').remove()"))[2]
    chk('@bluefisher' in t('p1') and 'Hikayene ekle' in mn('p1') and 'Hikayene ekle' not in mn('p2'),'etiketlendiğim gönderide Hikayene ekle (üç nokta)')
    pg.locator('[data-kp="f:p3"] [data-rp]').click();W(300);chk(E("!!document.querySelector('#cmRp')"),'Av raporu açılıyor');E("document.querySelector('#cmRp').remove()")
    # yorum penceresi
    E("__bh.KSF.cm['p3']=[{id:'c1',uid:'cl',u:'claude',x:'Helal olsun',ts:Date.now()-6e4}];__bh.csRender()");pg.locator('[data-kp="f:p3"] [data-cmc]').click();W(400)
    chk('Helal olsun' in E("document.querySelector('#cmtS').innerText"),'yorumlar alttan açılıyor');sc('yorum');pg.fill('#cmtS .cmIn','Eline sağlık');pg.click('#cmtS .cmGo');W(300)
    chk(E("__W.some(w=>w[0]==='set'&&w[1].startsWith('posts/p3/cmts'))"),'yorum gönderiliyor');pg.click('#cmtS .shX')
    # --- hikaye görüntüleme
    E("document.querySelector('#kpB').scrollTop=0");W(600);pg.click('[data-stme]');W(500);chk('Hikayen' in E("document.querySelector('#stv').innerText"),'kendi hikayem açılıyor')
    W(5200);chk('claude' in E("(document.querySelector('#stv')||{}).innerText||''"),'kendi hikayem bitince ilk arkadaşın hikayesine geçiyor');sc('hikaye_gor')
    chk(all(x in E("document.querySelector('#stv').innerText") for x in ['Sabahın ilk atışı','Muratpaşa','@bluefisher','Hikayene ekle']),'yazı, konum, etiket ve Hikayene ekle görünüyor')
    pg.touchscreen.tap(60,430);W(400);chk('Hikayen' in E("document.querySelector('#stv').innerText") and 'claude' not in E("document.querySelector('#stv b[translate]').textContent"),'geri dokununca kendi hikayeme dönüyor')
    pg.touchscreen.tap(330,430);W(300);pg.touchscreen.tap(330,430);W(300);chk('cemaydin' in E("document.querySelector('#stv').innerText"),'arkadaştan arkadaşa geçiyor');sc('hikaye_mavi')
    pg.fill('#stMsg','Rastgele');pg.click('#stSend');W(300);chk('Gönderildi: cemaydin' in E("document.querySelector('.stToast').textContent"),'yanıt yazısı eksiz: Gönderildi: cemaydin');pg.click('#stX')
    # yerleşim her ekranda aynı
    yer=[]
    for w,h in [(360,640),(412,915)]:
        pg.set_viewport_size({'width':w,'height':h});W(100);E("__bh.ST.view=__bh.stGroups();__bh.stView(__bh.stGroups().findIndex(g=>g.uid==='cl'))");W(500)
        yer.append(E("(()=>{const x=document.querySelector('.sgX').getBoundingClientRect(),n=document.querySelector('.ovt').getBoundingClientRect(),i=document.querySelector('.stIn').getBoundingClientRect(),m=document.querySelector('.ovm').getBoundingClientRect();return [(n.x-x.x)/x.width,(n.y-x.y)/x.height,n.width/x.width,m.bottom<i.top]})()"));pg.click('#stX')
    chk(all(abs(yer[0][i]-yer[1][i])<.012 for i in range(3)) and yer[0][3] and yer[1][3],f'yazı iki farklı telefonda aynı yerde, alt kutunun altında kalmıyor');pg.set_viewport_size({'width':400,'height':860})
    # --- hikaye düzenleme
    FOTO=E("fetch('img/minekop.jpg').then(r=>r.blob()).then(b=>new Promise(r=>{const f=new FileReader();f.onload=()=>r(f.result);f.readAsDataURL(b)}))")
    DIK=E("(async()=>{const r=await fetch(__U('dik1')),b=await r.blob();return await new Promise(q=>{const f=new FileReader();f.onload=()=>q(f.result);f.readAsDataURL(b)})})()")
    pg.evaluate("g=>__bh.stEdit({ph:g})",DIK);W(400);sc('ed1')
    pg.click('#seA');W(200);pg.fill('#etT','siktir');pg.click('#etG');W(150);chk(E("!!document.querySelector('#edTx')"),'uygunsuz yazı eklenmiyor')
    pg.fill('#etT','Sabahın ilk atışı');sc('ed_yazi');pg.click('#etG');W(200)
    pg.click('#seL');W(500);chk('Muratpaşa' in E("document.querySelector('#edLo').innerText"),'konum: bölge adı öneriliyor');sc('ed_konum');pg.click('#edLo [data-r="Muratpaşa"]')
    pg.click('#seM');W(300);chk(E("document.querySelectorAll('#tgL [data-tu]').length")==2,'etiketlemede arkadaşlar listeleniyor');pg.click('[data-tu="cl"]');sc('ed_etiket');pg.click('#tgG');W(200)
    pg.click('#seB');W(300);pg.click('#edBg [data-b="mavi"]');sc('ed_fon');pg.click('#edBg .edOk');W(200);sc('ed2')
    q=E("(()=>{const r=document.querySelector('#sted .ovt').getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]})()")
    pg.mouse.move(*q);pg.mouse.down();pg.mouse.move(q[0]+30,q[1]+120,steps=5);chk(E("!document.querySelector('.seD').hidden"),'sürüklerken çöp kutusu çıkıyor');pg.mouse.up()
    l=E("document.querySelector('#sted')._o.ov.find(l=>l.t==='t')");chk(l['py']>.45 and l['px']>.52,f"yazı sürüklenince yeri değişiyor {round(l['px'],2)},{round(l['py'],2)}")
    E("""(()=>{const d=document.querySelector('#sted'),n=d.querySelector('.ovt'),r=n.getBoundingClientRect(),x=r.x+r.width/2,y=r.y+r.height/2,f=(t,i,a,b,el)=>(el||d).dispatchEvent(new PointerEvent(t,{pointerId:i,clientX:a,clientY:b,bubbles:true}));d.setPointerCapture=()=>{};f('pointerdown',1,x-30,y,n);f('pointerdown',2,x+30,y,n);f('pointermove',1,x-60,y);f('pointermove',2,x+60,y);f('pointermove',2,x+45,y+45);f('pointerup',1,x-60,y);f('pointerup',2,x+45,y+45)})()""");W(100)
    l=E("document.querySelector('#sted')._o.ov.find(l=>l.t==='t')");chk(l['s']>1.5 and 10<l['r']<40,f"iki parmakla büyüyor ve dönüyor {round(l['s'],2)} {round(l['r'])}°")
    q=E("(()=>{const r=document.querySelector('#sted .ovl').getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]})()");c=E("(()=>{const e=document.querySelector('.seD');e.hidden=false;const r=e.getBoundingClientRect();e.hidden=true;return [r.x+28,r.y+28]})()")
    pg.mouse.move(*q);pg.mouse.down();pg.mouse.move(*c,steps=6);pg.mouse.up();W(100);chk(not E("document.querySelector('#sted')._o.ov.some(l=>l.t==='l')"),'çöpe sürükleyince siliniyor')
    q=E("(()=>{const r=document.querySelector('#sted .ovt').getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]})()");pg.mouse.click(*q);W(200);chk(E("(document.querySelector('#etT')||{}).value")=='Sabahın ilk atışı','yazıya dokununca yeniden düzenleniyor');pg.click('#etX')
    E("__W.length=0");pg.click('#seG');W(600);w=E("__W.find(w=>w[0]==='set'&&w[1].startsWith('stories/'))")
    chk(w and w[2]['bg']=='mavi' and w[2]['tg']==['cl'] and len(w[2]['ov'])==2 and not E("!!document.querySelector('#sted')"),'hikaye katmanlarıyla paylaşılıyor')
    # --- gönderi
    pg.evaluate("g=>__bh.poStart({img:g})",DIK);W(500);sc('po1');pg.click('#peC');W(150);pg.click('[data-rt="k"]');pg.click('#pcG');W(150);r=E("(()=>{const r=document.querySelector('#peW').getBoundingClientRect();return r.width/r.height})()");chk(abs(r-1)<.01,'Kare kırpma')
    pg.click('#peA');W(150);pg.fill('#etT','Sabahın ilk atışı');pg.click('#etG');W(150);sc('po2');pg.click('#peN');W(400)
    d=E("(()=>{const i=document.querySelector('#pocp .poN img');return [i.naturalWidth,i.naturalHeight]})()");chk(d[0]==d[1],f'kırpılmış fotoğraf {d}')
    chk(all(x in E("document.querySelector('#pocp').innerText") for x in ['Yeni gönderi','Kişileri etiketle','Konum ekle','Av bilgisi','Kimler görsün?','Önizleme','Paylaş']),'Yeni gönderi ekranı tam')
    pg.fill('#pfN','Su buz gibi ama keyif yerinde 🎣');pg.click('#pfT');W(200);pg.click('[data-tu="cl"]');pg.click('#tgG');W(150);pg.click('#pfL');W(400);pg.click('#edLo [data-r="Muratpaşa"]');W(150);sc('po3')
    pg.click('#pfV');W(400);chk('Muratpaşa' in E("document.querySelector('#pvv').innerText") and '@claude' in E("document.querySelector('#pvv').innerText"),'Önizleme kartı aynı');sc('po4');pg.click('#pvX')
    pg.click('#pfB');W(200);chk(E("!!document.querySelector('#poed .ovt')"),'Geri: düzenleme duruyor');pg.click('#peN');W(300);chk('keyif' in E("document.querySelector('#pfN').value"),'Geri gelince açıklama duruyor')
    E("__W.length=0");pg.click('#pfG');W(700);w=E("__W.find(w=>w[0]==='set'&&w[1].startsWith('posts/'))")
    chk(w and w[2]['note'].startswith('Su buz') and w[2]['tg']==['cl'] and w[2]['tu']==['claude'] and w[2]['loc']=='bolge' and w[2]['reg']=='Muratpaşa' and w[2]['fish']=='','av bilgisi olmadan gönderi paylaşılıyor')
    # günlükten av: gizli konum, yasal sınır
    pg.evaluate("g=>{__bh.S.catches.push({id:'k1',fish:'Levrek',len:'61',w:2400,bait:'Silikon',date:'20 Ara 2026',time:'06:10',lat:36.8,lon:30.6,place:'Konyaaltı, Antalya',photo:g,score:80,cx:{p:1,ta:1}},{id:'k2',fish:'Levrek',len:'10',date:'20 Ara 2026',lat:36.8,lon:30.6})}",FOTO)
    pg.evaluate("g=>__bh.poStart({img:g})",DIK);W(300);pg.click('#peN');W(300);pg.click('#pfA');W(200);sc('po_av');pg.click('[data-pa="k2"]');W(200);chk('boyun altında' in E("(document.querySelector('#cmBn')||{}).innerText||''"),'boy altı av seçilemiyor');E("document.querySelector('#cmBn').remove()")
    pg.click('#pfA');W(200);pg.click('[data-pa="k1"]');W(200);t2=E("document.querySelector('#pfL').innerText");chk('Yok' in t2 and 'Konya' not in t2,'av seçilince konumu kendiliğinden eklenmiyor')
    E("document.querySelector('#pocp').remove();document.querySelector('#poed').remove()");E("__bh.poStart({c:__bh.S.catches.find(c=>c.id==='k1'),to:'fr',loc:'bolge'})");W(300);pg.click('#peN');W(300);t2=E("document.querySelector('#pocp').innerText");chk('Konyaaltı' in t2 and 'Sadece arkadaşlar' in t2 and '61' in t2,'günlükten paylaşımda bilgiler dolu geliyor');pg.click('#pfV');W(300);sc('po_av2');pg.click('#pvX');E("document.querySelector('#pocp').remove();document.querySelector('#poed').remove();document.body.style.overflow=''")
    # --- Hikayene ekle
    E("__bh.showTab('today');__bh.showTab('comm')");W(200);E("document.querySelector('[data-kp=\"f:p1\"] [data-pm]').click()");W(300);pg.click('#umAd');W(500);chk(E("!!document.querySelector('#sted .ovp')") and 'claude' in E("document.querySelector('#sted .ovp').innerText"),'Hikayene ekle: asıl sahibin adıyla kart');sc('ekle')
    E("__W.length=0");pg.click('#seG');W(500);w=E("__W.find(w=>w[0]==='set'&&w[1].startsWith('stories/'))");chk(w and w[2]['sh']=={'k':'p','id':'p1','uid':'cl','u':'claude'} and not E("__W.some(w=>w[0]==='foto')"),'paylaşılan hikaye asıl gönderiye bağlı')
    E("__bh.openNotif()");W(300);t2=E("document.querySelector('#ntv').innerText");chk('seni bir gönderide etiketledi' in t2 and 'seni hikayesinde etiketledi' in t2 and 'yorumuna yanıt verdi: sağol abi' in t2 and t2.count('Hikayene ekle')==2,'Bildirimler: etiketler, yorum yanıtı, Hikayene ekle');sc('bildirim')
    pg.click('[data-adn="ts_s1_me"]');W(500);chk(E("!!document.querySelector('#sted .ovM .ovt')"),'hikayede etiketlenen: hikaye kartı yazılarıyla');sc('ekle2');E("__W.length=0");pg.click('#seG');W(700);w=E("__W.find(w=>w[0]==='set'&&w[1].startsWith('stories/'))");chk(w and w[2]['sh']['k']=='s' and E("__W.some(w=>w[0]==='foto')"),'hikaye fotoğrafı kopyalanıyor')
    chk(not E("(()=>{const s=__bh.ST.inn[0];s.fr=true;__bh.ST.view=__bh.stGroups();__bh.stView(__bh.stGroups().findIndex(g=>g.uid==='cl'));const r=!!document.querySelector('.stAd');s.fr=false;document.querySelector('#stX').click();return r})()"),'"Sadece arkadaşlar" hikayesi eklenemiyor')
    E("window.bhGo('cmt:p1')");W(700);chk(E("!!document.querySelector('#cmtS')"),'yorum bildiriminden yorumlar açılıyor');E("document.querySelector('#cmtS').remove()")
    # --- mesajlar
    E("document.querySelector('[data-msg]').click()");W(400);t2=E("document.querySelector('#msgv').innerText");chk('Mesaj istekleri' in t2 and 'Claude' in t2 and 'minekopu' not in t2,'tanımadığından gelen mesaj istek satırında');sc('mesajlar')
    chk(E("__bh.frUnread()")==2,'okunmamış sayısı');pg.click('#rqGo');W(300);sc('istekler');pg.click('[data-rq="de"]');W(300);t2=E("document.querySelector('#chv').innerText");chk('Deniz Akın sana mesaj göndermek istiyor' in t2 and 'Kabul edene kadar mesajı gördüğünü bilmez.' in t2 and E("document.querySelector('.chI').hidden"),'istek ekranı: Engelle / Sil / Kabul et');sc('istek')
    pg.click('#rqA');W(300);chk(not E("document.querySelector('.chI').hidden") and E("__W.some(w=>w[1]==='prefs/me'&&(w[2].acp||[]).includes('de'))"),'Kabul et: sohbet açılıyor');pg.fill('#chIn','Boru kurdu');pg.click('#chGo');W(200);chk(E("__W.some(w=>w[0]==='add'&&w[1]==='msgs'&&w[2].t==='de')"),'arkadaş olmayana mesaj gidiyor');pg.click('.chBk');W(200)
    E("document.querySelectorAll('#rqv,#msgv').forEach(e=>e.hidden=true);__bh.FR.inM.push({id:'z',f:'zz',t:'me',x:'reklam',ms:Date.now()});__bh.frChat('zz')");W(200);pg.click('#rqD');W(200);chk('zz' not in E("__bh.frConvs(true).map(c=>c.f.uid).join()"),'Sil: istek listeden kalkıyor');E("__bh.FR.inM.push({id:'z2',f:'zz',t:'me',x:'tekrar',ms:Date.now()+5000})");chk(E("__bh.chReq('zz')"),'silinen kişi yeniden yazarsa yeniden istek');E("__bh.FR.inM=__bh.FR.inM.filter(m=>m.f!=='zz')")
    E("document.querySelectorAll('#msgv,#ntv').forEach(e=>e.hidden=true);document.body.style.overflow='';__bh.showTab('today');__bh.showTab('comm')");W(200);E("document.querySelector('[data-kp=\"f:p5\"] [data-mw]').click()");W(300);chk('istek olarak' in E("document.querySelector('#chv').innerText") and not E("document.querySelector('.chI').hidden"),'Mesaj yaz: arkadaş olmayana sohbet açılıyor')
    E("window.__RED='msgs'");pg.fill('#chIn','selam');pg.click('#chGo');W(200);chk('gönderemezsin' in E("document.querySelector('#cmToast').textContent"),'sunucu izin vermezse net uyarı');E("window.__RED=''")
    r=E("__bh.chTxt('bak https://karacaozcan.github.io/fisher/deneme/?hikaye=s1abcdef güzel <b>')");chk('data-sto="s1abcdef"' in r and '&lt;b&gt;' in r,'sohbetteki hikaye bağlantısı düğme oluyor');chk('data-sto' not in E("__bh.chTxt('https://kotu.example/?hikaye=abcdefg')"),'yabancı bağlantı düğme olmuyor');E("document.querySelector('#chv').remove();__bh.FR.chat=null")
    # --- takip
    E("__W.length=0;__bh.frAuto()");r=E("__W.filter(w=>w[1].startsWith('follows/')).map(w=>w[1]+w[2].a).join()");chk('me_cl1' in E("__W.concat(Object.keys(__D).filter(k=>k.startsWith('follows/')).map(k=>['',k,__D[k]])).filter(w=>w[1].startsWith('follows/')).map(w=>w[1]+w[2].a).join()"),'eski arkadaşlar otomatik takip ediliyor')
    E("__bh.frUserMenu({uid:'ta',n:'Tarık',u:'tarik'})");chk(E("!!document.querySelector('#umUf')&&!!document.querySelector('#umAdd')"),'menüde Takibi bırak ve Arkadaş ekle');E("document.querySelector('#frUm').remove()")
    # --- profil
    E("""['c1','c2','c3','c4'].forEach((k,i)=>{__D['posts/'+k]={uid:'ce',u:'cemaydin',ts:{toMillis:()=>Date.now()-i*36e5},k:'c',fish:['','Levrek','Levrek','Minekop'][i],len:[0,41,44,57][i],loc:'yok',ph:__U(i?'yatay':'dik'),lk:0,cm:0,cx:{t:'05:30'}}});__D['fposts/f1']={uid:'ce',u:'cemaydin',rd:['me','ce'],ts:{toMillis:()=>Date.now()},k:'c',fish:'',ph:__U('dik'),lk:0,cm:0};__bh.upOpen({uid:'ce'})""");W(600);t2=E("document.querySelector('#upv').innerText");sc('profil')
    chk(all(x in t2 for x in ['@cemaydin','118','96','Usta Oltacı','Arkadaşsınız','Surfcasting','LRF','Mesaj yaz','57 cm','Levrek']) and E("document.querySelectorAll('.upGr button').length")==5,'profil: sayılar, unvan, disiplin, özet; arkadaş özel gönderiyi de görüyor')
    pg.click('[data-upt="a"]');W(100);chk(E("document.querySelectorAll('.upGr button').length")==3,'Avları: yalnız av bilgili gönderiler');sc('profil_av');pg.click('[data-upt="s"]');W(100);chk('Daiwa Emblem 45' in E("document.querySelector('.upTc').innerText"),'Setleri');sc('profil_set')
    pg.click('[data-upt="g"]');pg.locator('.upGr button').first.click();W(300);chk(E("!!document.querySelector('#pvv .kpC')"),'profilden gönderi açılıyor');sc('profil_gonderi');pg.click('#pvX')
    E("document.querySelector('#upv').hidden=true;__bh.upOpen({uid:'de',u:'denizakin'})");W(500);pg.click('[data-upt="s"]');W(100);chk(E("document.querySelector('.upTc').textContent")=='','seti olmayanın Setleri sekmesi bomboş');t2=E("document.querySelector('#upv').innerText");chk('Takip et' in t2 and 'Mesaj yaz' in t2 and 'Arkadaş ekle' in t2 and 'mera' not in t2.lower(),'yabancı profil: Takip et, Mesaj yaz, Arkadaş ekle; mera yok');sc('profil_yabanci')
    chk(not pg.E,'sayfa hatası yok '+str(pg.E[:3]));pg.context.close()
    # --- 18 yaş altı ve İngilizce
    pg=yeni(yas='minor');E=pg.evaluate;E("document.querySelector('[data-msg]').click()");pg.wait_for_timeout(200);chk(E("!!document.querySelector('#mnN')") and not E("(d=>d&&!d.hidden)(document.querySelector('#msgv'))"),'18 yaş altı Mesajlar’ı açamıyor');E("document.querySelector('#mnN').remove();__bh.frChat('cl')");chk(E("document.querySelector('.chI').hidden"),'18 yaş altı mesaj yazamıyor');chk(not pg.E,'hata yok '+str(pg.E[:2]));pg.context.close()
    pg=yeni(dil='en');E=pg.evaluate;t2=E("document.querySelector('#kpB').innerText");print(t2[:700]) if 'Mesaj' in t2 else 0;E("document.querySelector('[data-kp=\"f:p1\"] [data-pm]').click()");pg.wait_for_timeout(300);chk('Message' in t2 and 'Add to your story' in E("document.querySelector('#frUm').innerText") and 'Mesaj' not in t2,'İngilizce Keşfet');pg.screenshot(path=EK+'/en.png');chk(not pg.E,'hata yok '+str(pg.E[:2]))
    b.close()
print('SONUC',ok);sys.exit(0 if ok else 1)
