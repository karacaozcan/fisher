# v96: meralarda "Haritada göster", 100 metre, yakın mera kartı, sıra, balık adının kendiliğinden seçilmesi: python3 testler/test_v96.py [bölüm…]
# Sahte sunucu ve yardımcılar test_v93'ten, sahte hava test.py'den alınır.
import os, sys, math
from datetime import datetime, timedelta, timezone
from urllib.parse import urlparse, parse_qs
_d=os.path.dirname(os.path.abspath(__file__));_t=open(os.path.join(_d,'test_v93.py'),encoding='utf8').read();exec(_t[:_t.index('def esitle(b):')]);EK=os.environ.get('EK','/tmp/v96');os.makedirs(EK,exist_ok=True)
_h=open(os.path.join(_d,'test.py'),encoding='utf8').read();TZ=timezone.utc;exec(_h[_h.index('def forecast('):_h.index('def sahte_net(')])
FIRT=[False]
# sahte Google haritası: düz izdüşüm yeter
GM="""(()=>{class LL{constructor(a,b){this.a=a;this.b=b}lat(){return this.a}lng(){return this.b}}class Pt{constructor(x,y){this.x=x;this.y=y}}
class Map{constructor(h,o){this.h=h;this.c=o.center;this.z=o.zoom;this.L={};h.style.background='#3b6d92';window.__map=this}k(){return 256*Math.pow(2,this.z)/360}ev(n){(this.L[n]||[]).forEach(f=>f())}addListener(n,f){(this.L[n]=this.L[n]||[]).push(f)}setCenter(c){this.c=c;this.ev('bounds_changed');this.ev('idle')}setZoom(z){this.z=z;this.ev('bounds_changed');this.ev('idle')}getZoom(){return this.z}setMapTypeId(){}
 px(l){const w=this.h.clientWidth,h=this.h.clientHeight,k=this.k();return new Pt(w/2+(l.lng()-this.c.lng)*k,h/2-(l.lat()-this.c.lat)*k/Math.cos(this.c.lat*Math.PI/180))}ll(p){const w=this.h.clientWidth,h=this.h.clientHeight,k=this.k();return new LL(this.c.lat-(p.y-h/2)*Math.cos(this.c.lat*Math.PI/180)/k,this.c.lng+(p.x-w/2)/k)}
 getBounds(){const a=this.ll(new Pt(0,this.h.clientHeight)),b=this.ll(new Pt(this.h.clientWidth,0));return {getSouthWest:()=>a,getNorthEast:()=>b}}}
class OverlayView{setMap(m){this.m=m;setTimeout(()=>this.draw(),0)}getProjection(){return {fromLatLngToContainerPixel:l=>this.m.px(l),fromContainerPixelToLatLng:p=>this.m.ll(p)}}}
window.google={maps:{Map,OverlayView,LatLng:LL,Point:Pt,ControlPosition:{RIGHT_CENTER:1},event:{clearInstanceListeners(){}}}};window.__gmReady()})()"""
_y=yol
def yol(r):
    u=urlparse(r.request.url);q=parse_qs(u.query);H={'access-control-allow-origin':'*'}
    if u.path.startswith('/maps/api/js'):return r.fulfill(body=GM,headers={'content-type':'text/javascript'})
    if (u.hostname or '').endswith('open-meteo.com'):
        n=len(q['latitude'][0].split(','));v={'elevation':[0 if i%2 else 12 for i in range(n)]} if 'elevation' in u.path else [{'daily':{'time':[],'river_discharge':[]}}]*n if 'flood' in u.hostname else forecast(q,FIRT[0])
        return r.fulfill(json=v,headers=H)
    if 'bigdatacloud' in (u.hostname or ''):return r.fulfill(json={'locality':'Konyaaltı','principalSubdivision':'Antalya'},headers=H)
    return _y(r)
m_=lambda d:d/111195 # metre → enlem
AV=lambda i,la,lo=30.62,**k:{'id':str(i),'fish':'Levrek','len':'50','w':1000,'bait':'Karides','date':'1 Aralık 2026','time':'06:00','cx':{'t':'06:00','p':1012,'ta':15},'score':70,'photo':'','lat':la,'lon':lo,'coord':'x','place':'','priv':True,**k}
MRA=lambda i,la,nm,at,lo=30.62:{'id':i,'lat':la,'lon':lo,'nm':nm,'nt':'','at':at}
GRP="__bh.mpMeras().map(M=>[M.nm||'',M.c.map(c=>c.id)])"
ADLAR="[...document.querySelectorAll('.mrc b')].map(b=>b.textContent.trim()).filter(x=>/^[⭐📍]/u.test(x))"
def grup(b):
    # Minekop'un Barakuda merasında çıkması: 300 m uzaktaki av ayrı yer olmalı
    L=36.858;hesap('me');P=tel(b,ek={'bit_meras':[MRA('a',L,'Barakuda',1000),MRA('b',L+m_(150),'İkinci',2000)],'bit_catches':[AV(1,L+m_(300)),AV(2,L+m_(95)),AV(3,L+m_(40)),AV(4,L-m_(97)),AV(5,L-m_(103)),AV(6,L-m_(130))]});E=P.evaluate
    g=dict((n or 'x'+c[0],c) for n,c in E(GRP));chk(g.get('Barakuda')==['3','4'] and g.get('İkinci')==['2'],f'100 m içindeki av en yakın merada (listede ilk olan değil) {g}');chk(g.get('x1')==['1'] and g.get('x5')==['5','6'],f'100 m dışındaki ayrı yer, yakınları bir arada {g}')
    chk(E("__bh.S.catches.map(c=>c.lat)")==[L+m_(300),L+m_(95),L+m_(40),L-m_(97),L-m_(103),L-m_(130)],'avların konumu değişmiyor')
    # doğu-batı yönünde de gerçek mesafe
    E("([a,b])=>{__bh.S.catches=[a,b]}",[AV(7,L,30.62+95/(111195*math.cos(math.radians(L)))),AV(8,L,30.62-105/(111195*math.cos(math.radians(L))))]);g=E(GRP);chk(['Barakuda',['7']] in g and ['',['8']] in g,f'doğu-batı mesafesi doğru {g}')
    # avda saklı mera: daha yakını olsa da o; mera silinince mesafeye göre
    E("a=>{__bh.S.catches=[a]}",AV(9,L+m_(10),mr='b'));chk(['İkinci',['9']] in E(GRP),'seçilen merada görünüyor');E(SIL,'b');chk(['Barakuda',['9']] in E(GRP) and len(E(GRP))==1,'mera silinince av duruyor, mesafeye göre bağlanıyor');E(SIL,'a');chk(E(GRP)==[['',['9']]],'yakında mera yoksa ayrı yer');chk(not P.E,f'sayfa hatası yok {P.E[:2]}')
def sira(b):
    L=36.858;T=1700000000000;hesap('me');G=864e5
    ek={'bit_meras':[MRA('a',36.1,'Eski',T),MRA('b',36.2,'Yeni',T+10*G),MRA('c',36.3,'Orta',T+5*G)],'bit_catches':[AV(1,36.4,place='Adsız A',date='21 Kasım 2023'),AV(2,36.1,date='1 Aralık 2026'),AV(3,36.5,place='Adsız B',date='1 Ocak 2020'),AV(4,36.4,place='Adsız A',date='10 Mayıs 2022')]}
    P=tel(b,ek=ek);E=P.evaluate;W=P.wait_for_timeout;BK=['⭐ Yeni','📍 Adsız A','⭐ Orta','⭐ Eski','📍 Adsız B']
    E("()=>{__bh.S.pTab='mera';__bh.showTab('log')}");chk(E(ADLAR)==BK,f'en yeni üstte (adsız yerde son avın tarihi) {E(ADLAR)}')
    P.wait_for_function("__bh.S.data",timeout=15000)
    for k,ad in enumerate(BK):
        P.click(f'[data-mrf="{k}"]');P.wait_for_timeout(250);t=P.evaluate("[...document.body.children].filter(e=>e.style.position==='fixed'&&!e.hidden&&getComputedStyle(e).display!=='none').map(e=>e.innerText).join('|')");chk(ad[2:] in t and not any(x[2:] in t for x in BK if x!=ad),f'tahmin: {ad}');E("__bh.bhStep()");W(150)
        P.click(f'[data-mrs="{k}"]');P.wait_for_timeout(250);t=P.evaluate("[...document.body.children].filter(e=>e.style.position==='fixed'&&!e.hidden&&getComputedStyle(e).display!=='none').map(e=>e.innerText).join('|')");chk(ad[2:] in t and not any(x[2:] in t for x in BK if x!=ad),f'paylaş: {ad}');E("__bh.bhStep()");W(150)
    # liste açıkken arka planda yeni mera gelirse düğme yine ekrandaki merayı açar
    E("__bh.store.set('bit_meras',__bh.meraList().concat([{id:'z',lat:36.9,lon:30.1,nm:'Sonradan',nt:'',at:Date.now()}]))");P.click('[data-mrf="0"]');W(250);t=E("[...document.body.children].filter(e=>e.style.position==='fixed'&&!e.hidden).map(e=>e.innerText).join('|')");chk('Yeni' in t and 'Sonradan' not in t,'liste açıkken eklenen mera düğmeleri kaydırmıyor');E("__bh.bhStep()")
    # "Meralarımdan paylaş"
    E("()=>{__bh.S.pt={lat:36.1,lon:30.62};__bh.showTab('map')}");P.wait_for_selector('#tagShare');W(500);E("document.querySelector('#tagShare').click()");P.wait_for_selector('#shMr');P.click('#shMr');P.wait_for_selector('#shPk');x=E("[...document.querySelectorAll('#shPk .shO b')].map(b=>b.textContent)");chk(x==['Sonradan']+[y[2:] for y in BK],f'"Meralarımdan paylaş" aynı sırada {x}');P.screenshot(path=f'{EK}/sira_paylas.png');P.click('#shPk [data-k="2"]');W(300);t=E("[...document.body.children].filter(e=>e.style.position==='fixed'&&!e.hidden).map(e=>e.innerText).join('|')");chk('Adsız A' in t,'listeden doğru mera seçiliyor');chk(not P.E,f'sayfa hatası yok {P.E[:2]}')
def harita(b):
    T=1700000000000
    for w,dil,tema in((400,'tr','acik'),(360,'tr','gece'),(360,'en','acik'),(320,'en','gece')):
        hesap('me');en=dil=='en'
        M=[MRA(f'm{i}',36.0+i/100,f'Mera {i}',T+i*1000) for i in range(4)]
        P=tel(b,w=w,dil=dil,ek={'bit_th73':1,'bit_set':{'age':'adult','lang':dil,'th':tema},'bit_pro':{'on':1},'bit_meras':M,'bit_catches':[AV(1,36.55,place='Adsız koy',date='1 Ocak 2020')]});E=P.evaluate;W=P.wait_for_timeout
        E("()=>{__bh.S.pTab='mera';__bh.showTab('log')}");P.wait_for_selector('.mrc');W(200)
        x=E("[...document.querySelectorAll('.mrB')].map(r=>{const k=r.closest('.card').getBoundingClientRect(),B=[...r.children].map(b=>{const c=b.getBoundingClientRect();return [Math.round(c.left),Math.round(c.width),Math.round(c.height),Math.round(c.top),b.scrollWidth<=b.clientWidth&&b.scrollHeight<=b.clientHeight&&c.left>=k.left+10&&c.right<=k.right-10]});return [[...r.children].map(b=>b.textContent),B]})")
        ad=['Forecast for this spot','Show on map','Share'] if en else ['Bu meranın tahmini','Haritada göster','Paylaş']
        chk(len(x)==5 and all(r[0]==ad for r in x),f'{w} {dil}: her kartta üç düğme, adsız yerde de {x[0][0]}');chk(all(c[4] for r in x for c in r[1]),f'{w} {dil}: taşma yok {x[0][1]}');chk(w<350 or all(len({c[3] for c in r[1]})==1 and max(c[2] for c in r[1])<=42 for r in x),f'{w} {dil}: tek sıra, boy 40 {x[0][1]}');chk(E("document.documentElement.scrollWidth<=innerWidth"),'sayfa yana kaymıyor')
        P.screenshot(path=f'{EK}/mera_{w}_{dil}.png')
        # kaydırılmış listeden haritaya, geri tuşuyla aynı yere
        for k,la in((3,36.0),(4,36.55)):
            E("k=>document.querySelector(`[data-mrh='${k}']`).scrollIntoView({block:'center'})",k);W(150);y=E("Math.round(scrollY)");P.click(f'[data-mrh="{k}"]')
            try:P.wait_for_function("window.__map&&__bh.S.tab==='map'&&__bh.S.ptData&&document.querySelector('#ptHd')",timeout=15000)
            except Exception:chk(False,'harita noktası gelmedi');continue
            W(300);chk(y>40 and E("la=>Math.abs(__bh.S.pt.lat-la)<1e-6&&Math.abs(__map.c.lat-la)<1e-6&&__map.z>=14",la),f'{w} {dil}: harita merada açılıyor, nokta seçili (kaydırma {y})')
            t=P.inner_text('#pcard');chk(bool(P.query_selector('#ptWeek')) and re.search(r'\d',t) and not P.query_selector('#pcard .spin'),'kutuda puan ve 7 günlük tahmin');
            if k==3:P.screenshot(path=f'{EK}/harita_{w}_{dil}.png')
            E("__bh.S.ptOpen=true");E("__bh.bhStep()");chk(E("__bh.S.tab==='map'&&!__bh.S.ptOpen"),'açık ayrıntı önce kapanıyor')
            P.go_back();W(300);chk(E("__bh.S.tab==='log'&&__bh.S.pTab==='mera'") and abs(E("scrollY")-y)<3 and P.query_selector('.mrc'),f'geri tuşu Meralarım, aynı yer {E("Math.round(scrollY)")}={y}')
        E("__bh.bhStep()");chk(E("__bh.S.tab==='log'&&__bh.S.pTab==='log'"),'sonraki geri Av günlüğüm');E("__bh.showTab('map')");W(300);chk(E("!__bh.S.mrBk"),'haritaya başka yoldan girince geri tuşu eskisi gibi')
        chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
    # yasak bölge ve sert hava aynen çıkıyor
    FIRT[0]=True;hesap('me');P=tel(b);E=P.evaluate;ic=E("()=>{const B=__bh.BANS.find(b=>!b.rod&&!b.season&&b.poly);__bh.banIn(B,0,0);for(let i=1;i<80;i++)for(let j=1;j<80;j++){const x=B.bb[0]+(B.bb[2]-B.bb[0])*i/80,y=B.bb[1]+(B.bb[3]-B.bb[1])*j/80;if(__bh.banIn(B,x,y))return [x,y,B.n]}}")
    E("m=>{__bh.meraSave([m]);__bh.S.pTab='mera';__bh.showTab('log')}",MRA('y',ic[0],'Yasak yer',5,ic[1]));P.click('[data-mrh="0"]');P.wait_for_function("__bh.S.ptData&&document.querySelector('#ptHd')",timeout=15000);P.wait_for_timeout(300);t=P.inner_text('#mpban');chk(t.startswith('Seçtiğiniz bölge'),f'yasak bölge uyarısı {t[:60]!r}')
    def kutu(P):
        P.wait_for_function("__bh.S.ptData&&document.querySelector('#ptHd')",timeout=15000);P.wait_for_timeout(1500);P.click('#ptHd');P.wait_for_timeout(200);return P.inner_text('#pcard')
    A=kutu(P);P2=tel(b);P2.evaluate("()=>{__bh.S.pt={lat:36,lon:30};__bh.showTab('map')}");P2.wait_for_function("window.__map");P2.evaluate("([a,o])=>__bh.pickPoint(a,o)",ic[:2]);C=kutu(P2);chk(A==C and re.search('fırtına|sert|kuvvetli|3,5 m',A,re.I),f'kutu, haritaya dokununca çıkanın aynısı (sert hava dahil) {A!r} {"" if A==C else C!r}');P.screenshot(path=f'{EK}/harita_yasak.png');FIRT[0]=False
def kart(b):
    L=36.858
    for dil,tema in(('tr','acik'),('en','gece')):
        hesap('me');en=dil=='en';P=tel(b,dil=dil,ek={'bit_th73':1,'bit_set':{'age':'adult','lang':dil,'th':tema},'bit_meras':[MRA('u',L+m_(60),'Uzakça',5),MRA('k',L+m_(1),'Barakuda',9)]});E=P.evaluate;W=P.wait_for_timeout;Q=P.query_selector;KY=lambda:E("__bh.S.catches.length");M=lambda:E("__bh.meraList()");SON=lambda:E("__bh.S.catches[__bh.S.catches.length-1]");TEK=lambda a:E("a=>{__bh.S.catches.forEach(c=>__bh.csDel(c.id));__bh.S.catches=[a];__bh.saveCatches(false)}",a)
        def form(la,ad='Yeni yer'):
            E("la=>{const g=__bh.S.log;g.lat=la;g.lon=30.62;g.src='gps';g.sp='Akya';g.noloc=false;g.priv=true;__bh.S.lfOpen=true;__bh.showTab('log')}",la);P.wait_for_selector('#lms');P.fill('#llen','50');P.check('#lms');W(120);P.fill('#lmn',ad)
        def kay():P.click('#lf [type=submit]')
        def bitir():P.click('#bhYes');P.wait_for_function("__bh.S.lfOpen===false",timeout=20000);W(500);E("document.querySelector('#shFl')&&document.querySelector('#shFl').remove()")
        BT=lambda:[x.strip() for x in E("[...document.querySelectorAll('#mrNr button')].map(b=>b.textContent)")]
        form(L);s=E("(()=>{const c=getComputedStyle(document.querySelector('label:has(#lms)')),d=document.createElement('i');d.style.color='var(--ink)';document.body.appendChild(d);const k=getComputedStyle(d).color;d.remove();return [c.fontWeight,c.color===k]})()");chk(s==['700',True],f'"Meralarıma da kaydet" kalın ve tam renkte {s}');P.locator('#lms').scroll_into_view_if_needed();P.screenshot(path=f'{EK}/kalin_{dil}.png')
        n=KY();kay();P.wait_for_selector('#mrNr');W(150);t=P.inner_text('#mrNr .card').replace('\xa0',' ')
        chk(('Your spot Barakuda is 1 m from here. Where should we save this catch?' if en else 'Buraya 1 m uzakta Barakuda adlı meran var. Bu avı nereye kaydedelim?') in t and '⭐' in t,f'metin {t!r}');chk(BT()==(['Add to Barakuda','Save as a separate spot','Cancel'] if en else ['Barakuda merasına ekle','Ayrı mera olarak kaydet','Vazgeç']),f'düğmeler {BT()}')
        x=E("[...document.querySelectorAll('#mrNr button')].map(b=>{const c=b.getBoundingClientRect();return [Math.round(c.width),Math.round(c.top)]})");chk(len({c[0] for c in x})==1 and x[0][1]<x[1][1]<x[2][1],f'alt alta tam genişlik {x}');P.screenshot(path=f'{EK}/kart_{dil}.png')
        P.click('#nrX');W(200);chk(KY()==n and len(M())==2 and P.input_value('#lmn')=='Yeni yer' and P.input_value('#llen')=='50' and P.is_checked('#lms') and not Q('#bhYes'),'Vazgeç: hiçbir şey kaydedilmiyor, form duruyor')
        kay();P.wait_for_selector('#mrNr');E("__bh.bhStep()");W(150);chk(KY()==n and not Q('#mrNr') and P.input_value('#lmn')=='Yeni yer','geri tuşu da vazgeçiyor')
        # ekle: daha yakındaki meraya, yeni mera açılmaz
        kay();P.click('#nrA');bitir();chk(KY()==n+1 and len(M())==2 and SON()['mr']=='k','ekle: av kaydedildi, yeni mera yok, kimliği avda');g=dict((a,c) for a,c in E(GRP));chk(g['Barakuda']==[SON()['id']],'av Barakuda\'da')
        chkB(P,lambda:D.get('users/me/catches/'+SON()['id'],{}).get('mr')=='k','mera kimliği hesaba gidiyor');chk(len(D['users/me/catches/'+SON()['id']])<=40,'alan sayısı kural sınırında')
        # ayrı mera: aynı noktada, av yenisine bağlı
        form(L,'Kaya dibi');kay();P.click('#nrS');bitir();c=SON();Y=[m for m in M() if m['nm']=='Kaya dibi'];chk(len(M())==3 and len(Y)==1 and c.get('mr')==Y[0]['id'],'ayrı mera açılıyor, av ona bağlı');chk(dict((a,k) for a,k in E(GRP))['Kaya dibi']==[c['id']],'100 m içinde üç mera olsa da av seçilende')
        E("__bh.showTab('log')");E("()=>{__bh.S.pTab='mera';__bh.S.lfOpen=false;__bh.showTab('log')}");chk('Kaya dibi' in E(ADLAR)[0],f'yeni mera listenin en üstünde {E(ADLAR)}')
        if dil=='tr':
            chkB(P,lambda:D.get('users/me/meras/'+Y[0]['id']) and D.get('users/me/catches/'+c['id']),'hepsi hesapta');B2=tel(b);chkB(B2,lambda:dict((a,k) for a,k in B2.evaluate(GRP)).get('Kaya dibi')==[c['id']],'öteki telefonda da aynı merada');chk('Kaya dibi' in B2.evaluate("__bh.mpMeras()[0].nm"),'sıra öteki telefonda aynı');B2.context.close()
            js=E("__bh.gdJson()");chk(Y[0]['id'] in js and '"mr"' in js,'yedekte de var')
        E(SIL,Y[0]['id']);chk(KY()==n+2 and c['id'] in dict((a,k) for a,k in E(GRP))['Barakuda'],'mera silinince av silinmiyor, mesafeye göre')
        # avdan oluşan adsız yer
        E("()=>__bh.meraSave([])");TEK(AV(77,L+m_(20),place='Adsız koy'));form(L);kay();P.wait_for_selector('#mrNr');t=P.inner_text('#mrNr .card').replace('\xa0',' ');chk('Adsız koy' in t and '20 m' in t and '📍' in t,f'adsız yer de soruluyor {t[:90]!r}');P.screenshot(path=f'{EK}/kart_adsiz_{dil}.png');P.click('#nrA');bitir();chk(M()==[] and len(E(GRP))==1 and len(E(GRP)[0][1])==2 and not SON().get('mr'),f'ekle: av o yerde, yeni mera yok {M()} {E(GRP)} {SON().get("mr")}')
        TEK(AV(78,L+m_(20),place=''));E("__bh.S.catches[0].placeTried=true");form(L);kay();P.wait_for_selector('#mrNr');t=P.inner_text('#mrNr .card');chk('36.' in t or '36°' in t,f'adı yoksa koordinat {t[:80]!r}');P.click('#nrS');bitir();chk(len(M())==1 and SON()['mr']==M()[0]['id'],'adsız yerin yanında ayrı mera açılıyor')
        # haritadan kayıt: eski metin ve iki düğme, adsız yere de bakıyor
        E("()=>__bh.meraSave([{id:'k',lat:36.858,lon:30.62,nm:'Barakuda',nt:'',at:9}])");E("__bh.meraEdit(null,36.858,30.62)");P.fill('#mrN','Haritadan');P.click('#mrS');P.wait_for_selector('#mrNr');t=P.inner_text('#mrNr .card').replace('\xa0',' ');chk(('You already have a spot at these coordinates: Barakuda (0 m). Save anyway?' if en else 'Zaten bu koordinatta bir meran var: Barakuda (0 m). Yine de kaydetmek ister misin?') in t and BT()==(['Cancel','Save'] if en else ['Vazgeç','Kaydet']),f'haritadan kayıtta kart aynı {BT()}');P.screenshot(path=f'{EK}/kart_harita_{dil}.png');P.click('#nrS');W(200);chk(len(M())==2,'Kaydet kaydediyor')
        E("()=>__bh.meraSave([])");TEK(AV(79,L,place='Adsız koy'));E("__bh.meraEdit(null,36.8581,30.62)");P.fill('#mrN','Haritadan');P.click('#mrS');P.wait_for_selector('#mrNr');chk('Adsız koy' in P.inner_text('#mrNr'),'haritadan kayıtta adsız yer de soruluyor');P.click('#nrX')
        chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
def balik(b):
    hesap('me');P=tel(b);E=P.evaluate;W=P.wait_for_timeout;Q=P.query_selector;SG=lambda q:E("q=>[...document.querySelectorAll(q+' [data-ac]')].map(b=>b.dataset.ac)",q)
    def ac(q): # kutu boşaltılır: tam adla bırakılan kutu eskiden beri çıkarken seçiyor
        E("['#fq','#lq'].forEach(q=>{const i=document.querySelector(q);if(i)i.value=''})")
        E("q=>{__bh.S.fsel='';__bh.S.lfOpen=true;const g=__bh.S.log;if(g){g.sp='Levrek';g.q=''}__bh.showTab(q==='#fq'?'fish':'log')}",q);P.wait_for_selector(q);P.fill(q,'');P.click(q)
    yaz=lambda t:P.keyboard.type(t,delay=15)
    sec=lambda q:E("__bh.S.fsel") if q=='#fq' else E("__bh.S.log.sp")
    for q,s,bos in(('#fq','#fsug',''),('#lq','#sug','Levrek')):
        ac(q);yaz('zarg');v=E("q=>{const i=document.querySelector(q);return [i.value,i.selectionStart,i.selectionEnd]}",q);chk(v[0].lower()=='zargana' and v[1:]==[4,7] and sec(q)==bos and SG(s)==['Zargana'],f'{q}: yazarken öneri açık, kutunun tamamladığı sayılmıyor {v}')
        if q=='#fq':P.screenshot(path=f'{EK}/balik1.png')
        yaz('an');chk(sec(q)==bos,'son harf eksikken seçilmiyor');yaz('a');W(150);chk(sec(q)=='Zargana' and not SG(s) and P.input_value(q)=='','tamamlanınca seçiliyor, satır kapanıyor')
        if q=='#fq':chk('Belone' in P.inner_text('#tab-fish') and P.input_value('#fs')=='Zargana','kart açılıyor');P.screenshot(path=f'{EK}/balik2.png')
        for t,n in(('LEVREK','Levrek'),('çipura','Çipura'),('cipura','Çipura'),('CIPURA','Çipura'),('kiLic baligi','Kılıç balığı'),('kalkan balığı','Kalkan balığı'),('european sea bass','Levrek'),('Pearl mullet','İnci kefali'),('inci kefali','İnci kefali'),('züber','Züber - Şeytan')):
            ac(q);
            if q=='#lq':E("__bh.S.log.sp='Akya'")
            yaz(t);W(60);chk(sec(q)==n,f'{q}: {t} → {sec(q)}')
        for t,k in(('kefal',{'Kefal','İnci kefali'}),('grida',None),('orkinos',None),('sazan',None),('carp',None),('alabalık',None)):
            ac(q);yaz(t);W(60);x=set(SG(s));chk(sec(q)==bos and len(x)>1 and (k is None or x==k),f'{q}: {t} seçilmiyor, öneriler açık {sorted(x)}')
        ac(q);yaz('kılıç');W(60);chk(sec(q)==bos and SG(s)==['Kılıç balığı'],'"kılıç": adı bitene kadar bekliyor')
        # silerken seçmez
        ac(q);E("q=>{const i=document.querySelector(q);i.value='zarganax';i.setSelectionRange(8,8);i.dispatchEvent(new InputEvent('input',{inputType:'insertText'}))}",q);P.keyboard.press('Backspace');W(60);chk(sec(q)==bos and P.input_value(q)=='zargana' and SG(s)==['Zargana'],'harf silerken seçmiyor')
        E("q=>{const i=document.querySelector(q);i.value='zargan';i.setSelectionRange(6,6);i.dispatchEvent(new InputEvent('input',{inputType:'insertCompositionText'}))}",q);chk(sec(q)==bos,'telefon klavyesi silmeyi yazma gibi bildirse de seçmiyor')
        # telefon klavyesi (birleşik yazma)
        ac(q);[E("([q,t])=>{const i=document.querySelector(q);i.value=t;i.setSelectionRange(t.length,t.length);i.dispatchEvent(new InputEvent('input',{inputType:'insertCompositionText'}))}",[q,'sinarit'[:i]]) for i in range(1,8)];W(60);chk(sec(q)=='Sinarit',f'{q}: telefon klavyesiyle de seçiliyor')
        # dokunarak seçme eskisi gibi
        ac(q);yaz('kefal');P.click(f'{s} [data-ac="Kefal"]');W(100);chk(sec(q)=='Kefal','dokunarak seçme çalışıyor')
    ac('#lq');P.fill('#llen','');P.click('#lq');yaz('mezgit balığı');W(100);chk(sec('#lq')=='Mezgit' and P.input_value('#llen')=='','"mezgit balığı": kalan harfler boy kutusuna düşmüyor');yaz('32,5');chk(P.input_value('#llen')=='32,5','hemen ardından boy yazılabiliyor')
    ac('#fq');yaz('zargana');W(100);E("__bh.bhStep()");chk(sec('#fq')=='','geri tuşu kartı kapatıyor')
    # yem kutusu değişmedi
    ac('#lq');P.fill('#lbq','');P.click('#lbq');yaz('karides');W(80);chk(len(SG('#bsug'))>=1 and E("__bh.S.log.bait")!='Karides','yem kutusu eskisi gibi');chk(not P.E,f'sayfa hatası yok {P.E[:2]}')
def surum(b):
    oku=lambda *p:open(os.path.join(*p),'rb').read();src=oku(KOK,'index.html').decode();sw=oku(KOK,'sw.js').decode();hesap('me');P=tel(b);E=P.evaluate;v=E("BH_V");chk(v>=96 and f'bit-deneme-v{v}' in sw and E("document.querySelector('.vtag').textContent")==f'v{v}' and f'sürüm {v} · DENEME' in src,f'sürüm numaraları aynı {v}')
    chk(oku(KOK,'img','kilic.jpg')==oku(BU,'..','cizim','onayli','kilic.jpg') and re.search(r"'Kılıç balığı':'local:img/kilic\.jpg\?([3-9])'",src),'Kılıç balığı yeni çizim, ?3')
    E("()=>{const o=__bh.store.get('bit_fimg',{});o['Kılıç balığı']={file:'local:img/kilic.jpg?2',crop:'',a:'',l:'',local:1};__bh.store.set('bit_fimg',o)}");P.reload();hazir(P);E("()=>{__bh.S.fsel='Kılıç balığı';__bh.showTab('fish')}")
    chkB(P,lambda:E("__bh.IDB.get('img','Kılıç balığı').then(b=>b?b.size:0)")==len(oku(KOK,'img','kilic.jpg')),'eski çizimi saklayan telefona yenisi iniyor',90);W=P.wait_for_timeout;E("__bh.showTab('fish')");W(500);P.screenshot(path=f'{EK}/kilic.png');chk(not P.E,f'sayfa hatası yok {P.E[:2]}')
B={'grup':grup,'sira':sira,'harita':harita,'kart':kart,'balik':balik,'surum':surum}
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
