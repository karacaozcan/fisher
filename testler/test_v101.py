# v101: bütün telefon bildirimlerinde tek kural (NTB tablosu), mera bildirimi, ülkeye göre balık araması, Çapari, Av ekle'de ekipman bölümü: python3 testler/test_v101.py [bölüm…]
# Sahte sunucu ve yardımcılar test_v97'den alınır. Telefonun kendisi: android/test/emu_test.py (GitHub'da öykünücüde).
import os, sys
_v101=os.path.abspath(__file__);__file__=os.path.join(os.path.dirname(_v101),'test_v97.py');os.environ.setdefault('EK','/tmp/v101')
_t97=open(__file__,encoding='utf8').read();exec(_t97[:_t97.index('def kes(b):')]);_f=__file__=_v101
import urllib.parse, subprocess
TRH=re.compile('[ğışİŞĞ]');G=dict(bit_lastgps={'lat':36.88,'lon':30.7});oku=lambda *p:open(os.path.join(os.path.dirname(_v101),'..',*p),encoding='utf8').read()
# telefonun bildirim çubuğu: APK 1.10'un köprüsü gibi ('*' önek). Sayfa yenilense de durur
TEL="""window.__tel=()=>JSON.parse(sessionStorage.getItem('tel')||'{}');const yz=o=>sessionStorage.setItem('tel',JSON.stringify(o));
window.__it=(tag,go)=>{const o=__tel();o[tag]={go};yz(o)};
window.BluehookAndroid={ver:()=>'1.10',plan:()=>'deneme',fcmToken:()=>'',ready(){},note:j=>{const x=JSON.parse(j),o=__tel();o[x.tag]=x;yz(o);window.__N=(window.__N||0)+1},notify(){window.__eski=1},
clearNotes:t=>{const L=JSON.parse(t),o=__tel();for(const k in o)if(L.some(x=>x===k||x.endsWith('*')&&k.startsWith(x.slice(0,-1))))delete o[k];yz(o)}};"""
TAR="()=>Object.keys(__tel())"
ME=[MRA('m1',36.85,'Mendirek ucu',3),MRA('m2',36.87,'Kayalık burun',2),MRA('m3',36.89,'Falez altı',1),MRA('m4',36.91,'Sazlık',4),MRA('m5',36.93,'Liman',5),MRA('m6',36.95,'Taşlık',6)]
def g0(d=1,h=6):return int(datetime.now(timezone.utc).replace(hour=h,minute=0,second=0,microsecond=0).timestamp()*1000)+int(d*864e5)
def kurN():
    kur();FIRT[0]=True;T=N()
    for s,u,t in(('sme','me',36e5),('sm2','me',18e5),('scm','mertkaya',36e5)):D['stories/'+s]={'uid':u,'u':u,'ts':T-int(t),'ex':T+int(7e7),'fr':False,'rd':['me'],'ph':F('dik'),'fo':[],'tg':['me'] if u!='me' else []}
    D['freq/rb']={'f':'bf','t':'me','fn':'Burak','fu':'bf','tn':'Me','tu':'me','st':'p','ts':T-5000};D['follows/ay_me']={'f':'ay','t':'me','fn':'Ali','fu':'ay','tn':'','tu':'me','ts':T-5000}
    D['msgs/a1']={'f':'mertkaya','t':'me','p':'me_mertkaya','x':'Selam','ts':T-9000};D['posts/p5/cmts/c1']={'uid':'cemaydin','u':'cemaydin','x':'Eline sağlık','ts':T-9000};D['posts/p2/cmts/c2']={'uid':'cemaydin','u':'cemaydin','x':'@me bak','ts':T-9000}
    w=lambda m,d=0:{'e':'a','m':m,'nm':'x','a':g0()+d*36e5,'b':g0()+(d+3)*36e5,'off':0,'ws':13,'wh':.5,'sst':18.1,'p':1012,'dp':-1,'sc':81}
    D['hab/me']=HD({'a':HL('Minekop','cemaydin',8,84)},{'L':[w('m1'),w('m2',1)],'x':[{'k':'z','f':'Levrek','u':'mertkaya','t':T-864e5}]})
exec('\n'.join(l for l in _t97.split('\n') if l.startswith(('HL=','HD='))))
GUN=lambda ms:datetime.fromtimestamp(ms/1000,timezone.utc).strftime('%Y-%m-%d')
def acN(b,**k):
    P=ac(b,bit_meras=ME,bit_mrd={},bit_pnl=[{'fish':'Levrek','place':'Konyaaltı','n':3,'a':g0(1),'b':g0(1,9),'lat':36.85,'lon':30.62}],**{**G,**k});P.add_init_script(TEL);P.evaluate("()=>{%s}"%TEL);bagla(P);return P
def bagla(P):P.wait_for_function("window.__bh&&__bh.FR.on&&!__bh.FR.first.r&&__bh.HB.d&&__bh.HB.d.L&&__bh.S.data&&__bh.KSF.loaded",timeout=25000);P.wait_for_timeout(300)
def satirlar():
    h=g0();u=f"!!document.querySelector('#stv')&&document.querySelector('#stv').dataset.sid==="
    AC=lambda i:f"(()=>{{const e=document.querySelector('#{i}');return !!e&&!e.hidden&&getComputedStyle(e).display!=='none'}})()"
    PO=lambda i:f"(()=>{{const v=document.querySelector('#pvv');if(v)return v.dataset.pid==='{i}';const k=document.querySelector('#kpB [data-kp=\"f:{i}\"]');if(!k||__bh.S.tab!=='comm')return false;const q=k.getBoundingClientRect();return q.top<innerHeight/2&&q.bottom>innerHeight/2}})()"
    M="__bh.S.tab==='log'&&__bh.S.pTab==='mera'"
    return [ # ad, tür, etiket, hedef, ekran, bakılınca kalkan ekranı açan
    ('Mesaj','msg','msgmertkaya','msg:mertkaya',AC('chv')+"&&document.querySelector('#chv').innerText.includes('mertkaya')","__bh.frChat('mertkaya')"),
    ('Mesaj isteği','msg','msgay','msg:ay',AC('chv')+"&&__bh.FR.chat==='ay'","__bh.frChat('ay')"),
    ('Arkadaşlık isteği','fr','frrb','fr',AC('frv'),"__bh.frOpen()"),
    ('Yeni arkadaş','fa','far0','fr',AC('frv'),"__bh.frOpen()"),
    ('Yeni takipçi','fo','foay','fol',AC('folv')+"&&document.querySelector('#folv').innerText.includes('ay')","__bh.folOpen('fi')"),
    ('Beğeni','lk','lkp5','post:p5',PO('p5'),"__bh.pvOpen(__bh.KSF.pub.find(p=>p.id==='p5'))"),
    ('Gönderide etiket','tp','tpp1','post:p1',PO('p1'),"__bh.pvOpen(__bh.KSF.pub.find(p=>p.id==='p1'))"),
    ('Yorum','cm','cmp5','cmt:p5',AC('cmtS')+"&&document.querySelector('#cmtS').innerText.includes('Eline')","(__bh.showTab('comm'),__bh.cmtOpen('f:p5'))"),
    ('Yanıt','rp','rpp1','cmt:p1',AC('cmtS')+"&&document.querySelector('#cmtS').dataset.pid==='p1'","(__bh.showTab('comm'),__bh.cmtOpen('f:p1'))"),
    ('Yorumda etiket','mn','mnp2','cmt:p2:c2',AC('cmtS')+"&&document.querySelector('#cmtS').innerText.includes('bak')","(__bh.showTab('comm'),__bh.cmtOpen('f:p2'))"),
    ('Hikaye etiketi','ts','tsscm','sto:scm',u+"'scm'",None),
    ('Hikaye beğenisi','sl','slsm2cemaydin','st',u+"'sm2'",None),
    ('Sert hava','wx','wx'+GUN(N())+'_same','wx',"__bh.S.tab==='today'&&!!document.querySelector('#tab-today .wxWarn')",None),
    ('Benzer şartlar, tek mera','hb','hb'+GUN(h),f'hb:m2:{h+36*10**5}',"!!document.querySelector('#mrHb .hbC')","(__bh.S.pTab='mera',__bh.showTab('log'))"),
    ('Benzer şartlar, çok mera','hb','hb'+GUN(h),'hb',M+"&&!!document.querySelector('.hbT')","(__bh.S.pTab='mera',__bh.showTab('log'))"),
    ('Takip süresi doldu','hbx','hbxz','hb',M,"(__bh.S.pTab='mera',__bh.showTab('log'))"),
    ('Senin günün geliyor','pn','pnLevrek','pn:Levrek',AC('ntv')+"&&[...document.querySelectorAll('#ntv .ntW')].some(w=>w.dataset.k.startsWith('y|pn|Levrek|')&&w.getBoundingClientRect().top<innerHeight)",None),
    ('Mera puanı, tek mera','sn','sn','mera:m2',"!!document.querySelector('#mrFc')&&document.querySelector('#mrFc').innerText.includes('Kayalık')","(__bh.S.pTab='mera',__bh.showTab('log'))"),
    ('Mera puanı, üç mera','sn','sn','mera:m3,m5,m1',M+"&&!document.querySelector('#mrFc')&&JSON.stringify("+ADLAR+".slice(0,3).map(x=>x.slice(2).trim()).sort())===JSON.stringify(['Falez altı','Liman','Mendirek ucu'])","(__bh.S.pTab='mera',__bh.showTab('log'))"),
    ('Av hatırlatıcısı','rem','remr1','rem',"__bh.S.tab==='week'&&!__bh.bhTopOv()","__bh.showTab('week')")]
def kapat(P):
    for _ in range(4):P.evaluate("()=>{const o=document.querySelector('#stv');__bh.bhStep()}");P.wait_for_timeout(60)
    P.evaluate("__bh.showTab('fish')");P.wait_for_timeout(60)
KOY="([t,g])=>{sessionStorage.setItem('tel','{}');__it(t,g);__it('msgyok','msg:yok');document.visibilityState}"
def dokun(P,x,bas,m,sn=15):
    ad,k,tag,go,ek,_=x;E=P.evaluate;bas();chkB(P,lambda:E(ek),f'{ad}: {m}, doğru ekran',sn);chkB(P,lambda:E(TAR)==['msgyok'],f'{ad}: {m}, çubuktan kalktı, öteki bildirim duruyor',7)
def acik(b):
    kurN();P=acN(b);E=P.evaluate
    for x in satirlar():
        E("__bh.showTab('fish')");E(KOY,[x[2],x[3]]);dokun(P,x,lambda:E("([g,t])=>window.bhGo(g,t)",[x[3],x[2]]),'açıkken dokununca');P.screenshot(path=f"{EK}/b_{x[2].split('20')[0]}_{x[3].split(':')[0]}.png");kapat(P)
    chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
def arka(b):
    # uygulama arkada, üstünde başka pencereler açık: bildirim gelir, sonra dokunulur
    kurN();P=acN(b);E=P.evaluate;gor=lambda v:E("v=>{Object.defineProperty(document,'visibilityState',{get:()=>v,configurable:true});document.dispatchEvent(new Event('visibilitychange'))}",v)
    for i,x in enumerate(satirlar()):
        E(["__bh.openSet()","__bh.openMsgs()","__bh.pvOpen(__bh.KSF.pub.find(p=>p.id==='p4'))"][i%3]);P.wait_for_timeout(100);gor('hidden');E(KOY,[x[2],x[3]]);P.evaluate("t=>window.__bhPush&&__bhPush(t)",x[2]);P.wait_for_timeout(450);chk(len(E(TAR))==2,f'{x[0]}: arkadayken kendiliğinden kalkmıyor');gor('visible');dokun(P,x,lambda:E("([g,t])=>window.bhGo(g,t)",[x[3],x[2]]),'arkadayken dokununca')
        u=E("(()=>{const o=__bh.bhTopOv&&__bh.bhTopOv();return o?o.id:''})()");chk(u not in('setv','msgv') ,f'{x[0]}: eski pencere üstte kalmadı {u}');kapat(P)
    chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
def _kapali(b,L):
    kurN();P=acN(b);E=P.evaluate
    for x in L:
        E("()=>{__bh.S.tab='fish'}");E(KOY,[x[2],x[3]]);dokun(P,x,lambda:P.goto(URL+'?go='+urllib.parse.quote(x[3])+'&tag='+urllib.parse.quote(x[2])),'kapalıyken dokununca',25);chk('go=' not in E("location.search"),f'{x[0]}: adres temizlendi')
    chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
def kapali1(b):_kapali(b,satirlar()[:7])
def kapali2(b):_kapali(b,satirlar()[7:13])
def kapali3(b):_kapali(b,satirlar()[13:])
def bakinca(b):
    kurN();P=acN(b);E=P.evaluate;W=P.wait_for_timeout
    for x in satirlar():
        if x[5]:E("__bh.showTab('fish')");E(KOY,[x[2],x[3]]);E('()=>{'+x[5]+'}');chkB(P,lambda:E(TAR)==['msgyok'],f'{x[0]}: kendi ekranına bakılınca kalkıyor',7);kapat(P)
    x=[y for y in satirlar() if y[1]!='msg'];E("L=>{sessionStorage.setItem('tel','{}');L.forEach(t=>__it(t,''))}",[y[2] for y in x]+['msgmertkaya']);E("__bh.openNotif()");chkB(P,lambda:E(TAR)==['msgmertkaya'],'Bildirimler açılınca mesaj dışındaki hepsi kalkıyor, mesaj duruyor',7);kapat(P)
    # başka ekrana bakmak kaldırmaz
    for a,s in(("__bh.showTab('today')",['foay','lkp5','sn']),("__bh.frOpen()",['lkp5','foay','sn']),("__bh.pvOpen(__bh.KSF.pub.find(p=>p.id==='p2'))",['lkp5','frrb'])):E("L=>{sessionStorage.setItem('tel','{}');L.forEach(t=>__it(t,''))}",s);E('()=>{'+a+'}');W(700);chk(sorted(E(TAR))==sorted(s),f'başka ekran kaldırmıyor: {a[5:22]}');kapat(P)
    # süre: zamanı geçen kalkar, geçmeyen kalır
    d=lambda i:GUN(N()+i*864e5);E("()=>{sessionStorage.setItem('tel','{}')}");E("()=>{__bh.bhNotify('sn','a','b','m1',Date.now()+600);__bh.bhNotify('pn','a','b','Levrek',Date.now()+9e6)}");n=E("__tel()");chk(n['sn']['x']>0 and n['sn']['go']=='mera:m1' and n['pnLevrek']['go']=='pn:Levrek','süre ve hedef telefona veriliyor');W(800);E("L=>L.forEach(t=>__it(t,''))",[f'wx{d(-2)}_same',f'hb{d(-2)}',f'wx{d(1)}_pre',f'hb{d(1)}']);E("__bh.ntOld(1)");W(200);chk(sorted(E(TAR))==sorted(['pnLevrek',f'wx{d(1)}_pre',f'hb{d(1)}']),f'saati ve günü geçenler kalkıyor {E(TAR)}')
    # eski APK: hedefsiz köprü
    E("()=>{const A=window.BluehookAndroid;delete A.note;A.notify=(t,b,g)=>{window.__es=[t,b,g]};__bh.bhNotify('fo','Yeni','x','ay')}");chk(E("window.__es")==['Yeni','x','foay'],'eski APK eski çağrıyla çalışıyor');E("()=>{window.BluehookAndroid={plan:()=>''};__bh.bhNotify('fo','Yeni','x','ay');__bh.openNotif()}");chk(not P.E,f'köprüsü eksik APK hata vermiyor {P.E[:2]}');P.context.close()
def tablo(b):
    # yeni bildirim türü NTB'ye yazılmazsa burada kalır
    kurN();P=acN(b);E=P.evaluate;s=oku('deneme','index.html');f=oku('functions','index.js');T=E("Object.fromEntries(Object.entries(__bh.NTB).map(([k,r])=>[k,{k:r.k,s:!!r.s}]))")
    c=set(re.findall(r"bhNotify\('(\w+)'",s));chk(len(c)>=6 and c<=set(T) and len(re.findall(r'(?<!function )bhNotify\((?!\')',re.sub(r'bhNotify:|,bhNotify','',s)))==0,f'uygulamanın bütün bildirimleri tabloda {sorted(c)}')
    a=re.findall(r"(?:push|social)\((?!uid, title|to, from|to, title).*?;",f);k=set(re.findall(r", '(wx|hb)' \+",f));
    for q in a:
        m=re.search(r", '(\w+?)' \+ [\w.]+(?:\.\w+)*(?: \+ \w+)?(?:\([^)]*\))?, ",q);m and k.add(m[1])
    k|={'tp','ts'} if "k + id" in f else set();chk(len(a)>=14 and k=={'msg','fr','fa','fo','lk','rp','mn','cm','tp','ts','sl','wx','hbx','hb'} and k<=set(T),f'sunucunun bütün türleri tabloda {sorted(k)} ({len(a)} çağrı)')
    chk(all(v['k'] for v in T.values()),'her türün kalktığı ekran yazılı');chk({y for y in T if T[y]['s']}=={'wx','hb','pn','sn','rem'},'süreli türler');chk({x[1] for x in satirlar()}==set(T),'tablonun her türü bu testte')
    x=[l[:60] for l in s.split('\n') if re.search(r'new Notification\(|showNotification\(|\.notify\(|A\.note\(',l)];chk(len(x)==2,f'bildirim yalnız bhNotify\'dan çıkıyor {x}')
    # uygulama ile sunucu aynı olayda aynı etiketi verir: telefonda tek bildirim
    for x in satirlar():
        q=E("([k,a])=>{sessionStorage.setItem('tel','{}');__bh.bhNotify(k,'t','b',a);return __tel()}",[x[1],{'msg':x[2][3:],'fr':'rb','fa':'r0','fo':'ay','lk':'p5','tp':'p1','cm':'p5','rp':'p1','mn':['p2','c2'],'ts':'scm','sl':['sm2','cemaydin'],'wx':[x[2][2:12],'_same'],'hbx':'z','pn':'Levrek','hb':None,'sn':x[3][5:],'rem':'r1'}[x[1]]]) if x[1]!='hb' else None
        if q:chk(list(q)==[x[2]] and q[x[2]]['go']==x[3],f'{x[0]}: etiket ve hedef sunucuyla aynı {q}')
    # canlı olaylar: uygulama açıkken gelen mesaj, istek, takip
    E("()=>{sessionStorage.setItem('tel','{}');__bh.showTab('fish')}");T_=N();D['msgs/z1']={'f':'denizakin','t':'me','p':'denizakin_me','x':'Yeni','ts':T_};D['freq/rz']={'f':'cemaydin','t':'me','fn':'Cem','fu':'cemaydin','tn':'Me','tu':'me','st':'p','ts':T_};D['follows/cemaydin_me']={'f':'cemaydin','t':'me','fn':'Cem','fu':'cemaydin','tn':'','tu':'me','ts':T_}
    chkB(P,lambda:{k:v['go'] for k,v in E("__tel()").items()}=={'msgdenizakin':'msg:denizakin','frrz':'fr','focemaydin':'fol'},'açıkken gelen mesaj, istek ve takip hedefiyle gidiyor');E("window.__it('msgdenizakin','msg:denizakin')");chk(len(E(TAR))==3,'sunucunun aynı mesajı ikinci bildirim olmuyor');chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
def mera(b):
    for dil in('tr','en'):
        en=dil=='en';kurN();FIRT[0]=False;P=acN(b,dil=dil,w=360,h=740);E=P.evaluate;W=P.wait_for_timeout
        R=lambda n,sc:(E("([n,sc,M])=>{window.__sc=sc;__bh.store.set('bit_sn_sent',{});Object.keys(localStorage).filter(k=>/^bit_sn/.test(k)).forEach(k=>localStorage.removeItem(k));__bh.meraSave(M.slice(0,n));sessionStorage.setItem('tel','{}');__bh.SN.busy=false;__bh.SN.at=0}",[n,sc,ME]),E("__bh.snCheck(1)"),W(600),E("__tel()"))[-1]
        # puan: ileri = bir saat sonra 3 saat Majör, simdi = şu an, karma = ilk üç mera şu an, ötekiler ileri
        ayar=lambda k:E("k=>{window.__snGD=async()=>({});window.__snHS=(t,D,la)=>{const n=new Date(),d=Math.round((t-new Date(n.getFullYear(),n.getMonth(),n.getDate(),n.getHours()))/36e5),s=k==='simdi'||k==='karma'&&la<36.9;return {score:s?(d>=0&&d<3?84:50):(d>=1&&d<4?86:50)}}}",k)
        h=(datetime.now().hour+1)%24;hh=f'{h:02}:00'
        for n in(1,2,3,6):
            ayar('ileri');t=R(n,0);chk(len(t)==1 and 'sn' in t,f'{dil} {n} mera: tek bildirim {list(t)}');t=t.get('sn',{});y=t.get('b','')
            bk=(('Major hour' in y or 'Major' in y) and hh in y and 'Mendirek ucu' in t['t']) if n==1 and en else ('Majör saat 1 saat içinde başlıyor' in y and 'Mendirek ucu' in t['t']) if n==1 else (f'A Major hour starts within 1 hour at {n} spots' in y and 'My Spots' in t['t'] or f'at {n} spots' in y) if en else y.startswith(f'{n} meranda Majör saat 1 saat içinde başlıyor')
            chk(bk and not(en and TRH.search(y)),f'{dil} {n} mera: {t.get("t")} | {y}');chk(t.get('go')=='mera:'+','.join(f'm{i+1}' for i in range(n)) and N()<t.get('x',0)<N()+14*36e5,'hedef ve bitiş saati')
            R2=(E("()=>{sessionStorage.setItem('tel','{}');__bh.SN.busy=false;return __bh.snCheck(1)}"),W(400),E(TAR))[-1];chk(R2==[],'aynı saat için ikinci kez gitmiyor')
        ayar('simdi');t=R(3,0);y=t['sn']['b'];chk(('Major hour now at 3 spots' if en else '3 meranda şu an Majör saat') in y,y);ayar('karma');y=R(5,0)['sn']['b'];chk((re.search(r'now at \d spots?, within 1 hour at \d spot',y) if en else re.search(r'\d meranda şu an, \d meranda 1 saat içinde',y)),y)
        if not en:
            ayar('ileri');E("__bh.U.sn='off'");chk(R(3,0)=={},'ayarı kapalıyken gitmiyor');E("__bh.U.sn='on'");E("()=>{window.__pro=localStorage.getItem('bit_pro');localStorage.setItem('bit_pro',JSON.stringify({on:0,freeUsed:1,free:1}));}");
            chk(R(3,0)=={},'Pro olmayana gitmiyor');E("()=>localStorage.setItem('bit_pro',window.__pro)");t=R(3,0)
            E("M=>__bh.meraSave(M.slice(0,2))",ME);E("window.bhGo('mera:m3')");W(300);chk(E("__bh.S.tab==='log'&&__bh.S.pTab==='mera'&&!document.querySelector('#mrFc')"),'silinen mera: Meralarım açılıyor');E("window.bhGo('mera:m3,m2')");W(300);chk(E(ADLAR)[0].endswith('Kayalık burun'),'biri silinmişse öteki üstte');E("__bh.showTab('today')");E("()=>{__bh.S.pTab='mera';__bh.showTab('log')}");W(200);chk(E(ADLAR)[0].endswith('Mendirek ucu'),'sonra liste her zamanki sırada')
        chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
def web(b):
    # tarayıcıda: sw.js bildirime dokununca açık sayfaya hedefi iletir, yoksa hedefle açar
    s=oku('deneme','sw.js');i=s.index("self.addEventListener('notificationclick'");kod=s[i:s.index('\n\n',i)]
    r=subprocess.run(['node','-e',"""const A=[];let L=[];const self={registration:{scope:'http://x/d/'},addEventListener:(a,f)=>{self.f=f},clients:{matchAll:async()=>L,openWindow:async u=>{A.push(u)}}};%s
(async()=>{const T=async d=>{let p;self.f({notification:{data:d,close(){A.push('kapandı')}},waitUntil:q=>{p=q}});await p};await T({go:'msg:a b',tag:'msga b'});await T(null);L=[{url:'http://x/baska',postMessage(){A.push('yanlış')}},{url:'http://x/d/?x',focus:async()=>{A.push('öne')},postMessage:m=>A.push(JSON.stringify(m))}];await T({go:'fr',tag:'fr1'});console.log(JSON.stringify(A))})()"""%kod],capture_output=True,text=True);x=json.loads(r.stdout or '[]');chk(x==['kapandı','./?go=msg%3Aa%20b&tag=msga%20b','kapandı','./','kapandı','öne','{"bhGo":"fr","tag":"fr1"}'],f'sw.js {x} {r.stderr[:200]}')
    chk("postMessage" in kod and "addEventListener('message'" in oku('deneme','index.html'),'sayfa dinliyor')
TRL=['Benekli levrek','Güneş levreği','Levrek','Perch'] # Türkiye'de yaşayan, adı ya da takma adı levrek olanlar
ONR="a=>[...document.querySelectorAll(a+' [data-ac]')].map(b=>b.dataset.ac)"
def ara(b):
    for dil,th in(('tr','acik'),('en','gece')):
        en=dil=='en';kur();P=ac(b,w=360,h=740,dil=dil,th=th,**G);E=P.evaluate;W=P.wait_for_timeout;P.wait_for_function('window.__bh&&__bh.S.data')
        def yaz(q,k='fish'):
            i,a=('#fq','#fsug') if k=='fish' else ('#lq','#sug');P.click('nav.tabs [data-t=today]');P.click(f'nav.tabs [data-t={k}]');P.wait_for_selector(i)
            if k=='fish':E("()=>{__bh.S.fsel='';__bh.renderFish()}")
            P.fill(i,'');P.click(i);P.keyboard.type(q,delay=8);W(150);return E("k=>k==='fish'?__bh.S.fsel:__bh.S.log.sp",k),E(ONR,a),E("a=>{const s=document.querySelector(a+' .sgS'),w=document.querySelector(a+' [data-acw]');return [s?s.dataset.ac:'',s?s.querySelector('.sgK').textContent:'',w?w.textContent:'']}",a)
        DN,TRK=('Show worldwide','Turkish waters only') if en else ('Tüm dünyayı göster','Yalnız Türkiye suları')
        for k,a in(('fish','#fsug'),('add','#sug')):
            s,l,x=yaz('levrek',k);chk(s=='Levrek' and l[:1]==['Levrek'] and sorted(l)==TRL and x==['Levrek','✓',DN],f'{dil} {k} Türkiye "levrek": seçilen en üstte, ✓, altında satır {s} {l} {x}');P.screenshot(path=f'{EK}/ara_{k}_{dil}.png')
            E("a=>{const b=document.querySelector(a+' [data-acw]');b.click()}",a);W(200);l=E(ONR,a);chk(len(l)>5 and l[0]=='Levrek' and 'Büyük ağızlı levrek' in l and 'Kara deniz levreği' in l and E("k=>k==='fish'?__bh.S.fsel:__bh.S.log.sp",k)=='Levrek',f'Tüm dünya {l}');P.screenshot(path=f'{EK}/ara_dunya_{k}_{dil}.png');chk(E("a=>document.querySelector(a+' [data-acw]').textContent",a)==TRK,'geri dönüş satırı')
            r=E("a=>{const s=document.querySelector(a+' .sug'),q=s.getBoundingClientRect(),w=s.querySelector('[data-acw]').getBoundingClientRect();return [q.right<=innerWidth,w.bottom<=q.bottom+1,w.height>=44]}",a);chk(all(r),f'satır listenin altında görünür {r}');E("a=>document.querySelector(a+' [data-ac=\"Büyük ağızlı levrek\"]').click()",a);W(200);chk(E("k=>k==='fish'?__bh.S.fsel:__bh.S.log.sp",k)=='Büyük ağızlı levrek' and not E(ONR,a),'öteki seçilince liste kapanıyor')
        for q,n in(('sargoz','Sargoz'),('sarıkuyruk','Sarıkuyruk'),('uskumru','Uskumru'),('mezgit','Mezgit'),('yayın','Yayın'),('pisi','Pisi')):
            s,l,x=yaz(q);b_=E("n=>__bh.FISH.find(f=>f===n)",n)
            if b_:y=E("n=>__bh.acIn(n,'TR')",n);chk((s==n and (l[:1]==[n] or not l)) if y else n not in l and s!=n,f'"{q}" → {s} {l} {x[2]}')
        s,l,x=yaz('somon');chk(s=='' and l==[] and x[2]==('None in Turkish waters · Show worldwide' if en else 'Türkiye sularında yok · Tüm dünyada göster') or s=='Somon',f'"somon": {s} {l} {x}');P.screenshot(path=f'{EK}/ara_yok_{dil}.png')
        if x[2]:E("document.querySelector('#fsug [data-acw]').click()");W(150);chk('Somon' in E(ONR,'#fsug'),'dünyada gösterince Somon listede')
        s,l,x=yaz('orfoz');chk('Orfoz' in l+[s],f'Türkiye\'de yasak tür aramada {s} {l}');y=E("[...document.querySelectorAll('#fsug button')].map(b=>b.textContent)")
        s,l,x=yaz('zargana');chk(s=='Zargana' and (not l or l[0]=='Zargana'),f'tek eşleşme {s} {l} {x}');s,l,x=yaz('asdf');chk(l==[] and not x[2],'olmayan ad: yalnız "Bulunamadı"')
        s,l,x=yaz('lev');chk(s=='' and x[0]=='' and 'Levrek' in l,'yarım yazınca seçilmiyor')
        # sekme değişince dünya modu kapanır
        yaz('levrek');E("document.querySelector('#fsug [data-acw]').click()");s,l,x=yaz('levrek');chk(sorted(l)==TRL,'başka sekmeden dönünce yine Türkiye')
        if not en:
            # k-g, p-b, t-d yumuşaması: eki alan bütün adlar
            k=E("""()=>{const o=[];for(const n of __bh.FISH)for(const w of n.toLocaleLowerCase('tr').split(/[\\s\\-/]+/)){const m=w.match(/^(.{2,})([ğbd])([ıiuü])$/);if(!m)continue;const k=m[1]+{'ğ':'k','b':'p','d':'t'}[m[2]];if(!__bh.FISH.some(f=>f.toLocaleLowerCase('tr').split(/[\\s\\-/]+/).includes(k)))continue;if(!__bh.findMatches(__bh.FISH,__bh.ALIAS,k,99).some(x=>x.n===n))o.push([n,k])}return o}""");chk(not k,f'"levreği" gibi ekli adlar bulunuyor {k}')
            k=E("()=>__bh.FISH.filter(n=>__bh.acIn(n,'TR')).filter(n=>!__bh.findMatches(__bh.FISH.filter(x=>__bh.acIn(x,'TR')),__bh.ALIAS,n,99).some(m=>m.n===n))");chk(not k,f'Türkiye\'nin bütün balıkları adıyla bulunuyor {k}')
            # Amerika: verisi olan ülke
            E("()=>{__bh.ULB.US=['Büyük ağızlı levrek','Küçük ağızlı levrek','Çizgili levrek','Kara deniz levreği','Somon'];__bh.acCc0=1}");E("__bh.ulD&&__bh.ulD()");P.wait_for_function('__bh.KU.D',timeout=15000)
            E("()=>{Object.assign(__bh.S,{lat:40.3,lon:-73.9,src:'gps'})}");chk(E("__bh.acCc()")=='US',f'Amerika {E("__bh.acCc()")}');s,l,x=yaz('levrek');chk(s=='' and sorted(l)==['Büyük ağızlı levrek','Kara deniz levreği','Küçük ağızlı levrek','Çizgili levrek'] and x[2]==DN,f'Amerika "levrek": seçilmiyor, oradakiler listede {s} {l} {x}');P.screenshot(path=f'{EK}/ara_abd.png')
            # haritadan yurt dışı: Av ekle avın yerine bakar
            E("()=>{Object.assign(__bh.S,{lat:36.88,lon:30.7,src:'gps'});__bh.showTab('log')}");P.click('nav.tabs [data-t=add]');P.wait_for_selector('#lq');E("()=>{Object.assign(__bh.S.log,{lat:40.3,lon:-73.9,src:'map'});__bh.renderLog()}");P.fill('#lq','');P.click('#lq');P.keyboard.type('levrek');W(200);l=E(ONR,'#sug');chk('Kara deniz levreği' in l and 'Levrek' not in l,f'Av ekle: avın yeri Amerika {l}')
            E("()=>{delete __bh.ULB.US;Object.assign(__bh.S,{lat:52.4,lon:13.2,src:'gps'})}");s,l,x=yaz('levrek');chk(len(l)>5 and not x[2],f'verisi olmayan ülke: bütün dünya {len(l)} {x}')
        chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
GR={'rod':[{'id':'r1','br':'Shimano','md':'Aerlex','len':'420','tip':'capar'}],'reel':[{'id':'e1','br':'Daiwa','md':'Emblem','sz':'45'}],'line':[{'id':'l1','br':'Shimano','md':'Kairiki','typ':'Örgü ip','dia':'0,18'}],'bait':[],'own':[],'set':[{'id':'s1','nm':'Surf setim','rod':'r1','reel':'e1','line':'l1','lid':''}]}
BOS={'rod':[],'reel':[],'line':[],'bait':[],'own':[],'set':[]}
PIX='data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=='
def ekip(b):
    for dil,th in(('tr','acik'),('en','gece')):
        en=dil=='en';kur();P=ac(b,w=360,h=740,dil=dil,th=th,bit_gear=GR,**G);E=P.evaluate;W=P.wait_for_timeout;P.wait_for_function('window.__bh&&__bh.S.data')
        AD,KS=('Gear used','My saved setups') if en else ('Kullanılan ekipman','Kayıtlı setlerim');acik=lambda:E("!!document.querySelector('#egC')&&!document.querySelector('#egC').hidden")
        ekle=lambda:(P.click('nav.tabs [data-t=today]'),P.click('nav.tabs [data-t=add]'),P.wait_for_selector('#egT'),W(100))
        ekle();t=P.inner_text('#egT').split('\n');chk([x for x in t if x]==[AD,'optional' if en else 'isteğe bağlı'] and not acik(),f'kapalı geliyor {t}')
        y=E("(()=>{const t=s=>document.querySelector(s).getBoundingClientRect().top,h=[...document.querySelectorAll('#tab-log h2')].find(x=>/Konum|Location/.test(x.textContent)).getBoundingClientRect().top;return [t('#ldis'),t('#lbq'),t('#ln'),t('#egB'),h]})()");chk(y==sorted(y),f'sıra: disiplin, yem, not, ekipman, konum {[round(v) for v in y]}')
        P.locator('#egB').scroll_into_view_if_needed();P.screenshot(path=f'{EK}/ekip_kapali_{dil}.png');P.click('#egT');W(250);chk(acik() and KS in P.inner_text('#egC'),f'açılıyor, "{KS}"');P.screenshot(path=f'{EK}/ekip_acik_{dil}.png');chk(E("document.documentElement.scrollWidth<=innerWidth"),'360 px taşma yok')
        P.select_option('#lgs','s1');W(200);chk(acik() and E("document.querySelector('#lgInd').hidden||getComputedStyle(document.querySelector('#lgInd')).display==='none'") and E("!document.querySelector('#lgsD').hidden"),'set seçilince tek tek kutular kayboluyor, ayrıntı oku var');P.screenshot(path=f'{EK}/ekip_set_{dil}.png')
        P.click('#lgsD');W(200);chk(acik() and 'Aerlex' in E("document.body.innerText"),'set ayrıntısı açılıyor, bölüm kapanmıyor');P.keyboard.press('Escape');E("()=>document.querySelector('#lgsD').getAttribute('aria-expanded')==='true'&&document.querySelector('#lgsD').click()");W(100)
        P.select_option('#lgs','');W(200);chk(E("getComputedStyle(document.querySelector('#lgInd')).display!=='none'"),'seçim kalkınca kutular geri geliyor')
        # kapanma yolları
        P.click('#egT');W(80);chk(not acik(),'oka basınca kapanıyor');P.click('#egT');P.fill('#ln','not');P.click('#egC .egH');W(60);ok1=acik()
        E("window.scrollBy(0,60)");W(100);chk(ok1 is False or acik(),'kaydırmak kapatmıyor');E("document.querySelector('#egC').hidden&&document.querySelector('#egT').click()");P.click('#egC .egH');chk(acik(),'içine dokunmak kapatmıyor');E("__bh.bhStep()");W(100);chk(not acik() and E("__bh.S.lfOpen")and P.input_value('#ln')=='not','geri tuşu önce bölümü kapatıyor, form duruyor')
        P.click('#egT');P.locator('#ln').scroll_into_view_if_needed();P.click('#ln');W(150);chk(not acik() and E("document.activeElement.id")=='ln','dışarı dokununca kapanıyor, dokunulan kutu çalışıyor')
        P.click('#egT');P.locator('#lpriv,#lgps,#lmap').first.scroll_into_view_if_needed();W(80);r=E("(()=>{const b=[...document.querySelectorAll('#lf button')].filter(x=>x.getBoundingClientRect().top>document.querySelector('#egB').getBoundingClientRect().bottom&&x.offsetParent)[0];window.__tk=0;b.addEventListener('click',e=>{window.__tk++;e.stopPropagation();e.preventDefault()},{once:true,capture:true});const q=b.getBoundingClientRect();return [q.x+q.width/2,q.y+q.height/2,b.textContent]})()");P.mouse.click(r[0],r[1]);W(120);chk(not acik() and E("window.__tk")==1,f'alttaki düğme ilk dokunuşta çalışıyor ({r[2].strip()[:20]})')
        # kayıt: set seç, kapat, kaydet
        def kaydet(sec):
            n=E("__bh.S.catches.length");ekle();chk(E("!__bh.S.log.gset&&!__bh.S.log.grod"),'yeni formda seçim yok');sec();E("()=>{const g=__bh.S.log;g.noloc=true}");P.fill('#llen','55')
            if acik():P.click('#egT')
            P.click('#lf [type=submit]');
            for _ in range(4):
                W(250);q=E("(()=>{const b=[...document.querySelectorAll('button')].filter(x=>x.offsetParent&&/^(Onaylıyorum|I confirm|Confirm|Devam|Evet|Yes|Kaydet yine de|Save anyway)/.test(x.textContent.trim()));if(b.length)b[b.length-1].click();return b.length})()")
                if E("__bh.S.catches.length")>n:break
            P.wait_for_function("n=>__bh.S.catches.length>n",arg=n);W(700);c=E("__bh.S.catches[__bh.S.catches.length-1]");kap();return c
        kap=lambda:[(E("__bh.bhStep()"),W(80)) for _ in range(3)]
        E("()=>{__bh.S.log.sp='Zargana'}");c=kaydet(lambda:(P.click('#egT'),P.select_option('#lgs','s1')));chk((c.get('g') or {}).get('set')=='s1' and 'Aerlex' in json.dumps(c['g'],ensure_ascii=False) and 'Emblem' in json.dumps(c['g'],ensure_ascii=False),f'set seçip kapatınca ava kaydediliyor {c.get("g")}')
        P.evaluate("()=>{__bh.cmReport&&0}");c=kaydet(lambda:(P.click('#egT'),P.select_option('#lgInd select >> nth=1','e1')));x=json.dumps(c.get('g'),ensure_ascii=False);chk('Emblem' in x and 'Aerlex' not in x,f'tek ürün {x}');c=kaydet(lambda:None);chk(not any((c.get('g') or {}).get(k) for k in('set','rod','reel','line')),f'ekipmansız kaydediliyor {c.get("g")}')
        chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
def setyok(b):
    for dil,th in(('tr','gece'),('en','acik')):
        en=dil=='en';kur();P=ac(b,w=360,h=740,dil=dil,th=th,bit_gear={**GR,'set':[]},**G);E=P.evaluate;W=P.wait_for_timeout;P.wait_for_function('window.__bh&&__bh.S.data')
        form=lambda:E("(()=>{const g=__bh.S.log;return [document.querySelector('#llen').value,document.querySelector('#ln').value,(g.photo||'').slice(0,22),g.sp,g.lat,g.time]})()")
        def dol():P.click('nav.tabs [data-t=today]');P.click('nav.tabs [data-t=add]');P.wait_for_selector('#egT');P.fill('#llen','48');P.fill('#ln','Gece');E("p=>{const g=__bh.S.log;g.photo=p;g.sp='Zargana';g.time='00:05';g.timeSet=true;document.querySelector('#lt').value='00:05'}",PIX);P.click('#egT');W(100)
        dol();f0=form();t=P.inner_text('#egN').replace('\n',' ');chk(t==('No saved setups yet Create a setup ›' if en else 'Henüz setin yok Set oluştur ›') and not P.query_selector('#lgs'),f'{t}');chk(E("!!document.querySelector('#lgInd')"),'tek tek seçim duruyor');P.screenshot(path=f'{EK}/setyok_{dil}.png');chk(E("(()=>{const a=document.querySelector('#egN').getBoundingClientRect(),b=document.querySelector('#egN b').getBoundingClientRect();return b.right<=a.right-8&&a.height<60})()"),'satır taşmıyor')
        P.click('#egN');W(300);chk(E("__bh.S.pTab==='gear'&&!__bh.S.lfOpen&&!!document.querySelector('#gFm #gSr')"),'Ekipmanlar\'da set formu açılıyor');P.screenshot(path=f'{EK}/setform_{dil}.png');E("__bh.bhStep()");W(250);chk(E("__bh.S.lfOpen&&!document.querySelector('#gFm')&&!document.querySelector('#egC').hidden") and form()==f0,f'geri basınca form olduğu gibi {form()}')
        P.click('#egN');W(200);P.click('#gFm .shX');W(250);chk(E("__bh.S.lfOpen") and form()==f0,'✕ ile de dönüyor');P.click('#egN');W(200);P.fill('#gNm','Gece seti');P.select_option('#gSr','r1');P.select_option('#gSm','e1');P.click('#gOk');W(300)
        chk(E("__bh.S.lfOpen") and form()==f0,f'set kaydedilince form ve fotoğraf duruyor {form()}');chk(E("(()=>{const g=__bh.S.log,s=document.querySelector('#lgs');return s&&s.value===g.gset&&s.selectedOptions[0].textContent.includes('Gece seti')&&g.grod==='r1'&&g.greel==='e1'})()"),'yeni set seçili');P.screenshot(path=f'{EK}/setyeni_{dil}.png')
        # form kapatılınca eskisi gibi boşalır
        P.click('nav.tabs [data-t=today]');P.click('nav.tabs [data-t=add]');P.wait_for_selector('#egT');chk(form()[:3]==['','',''] and not E("__bh.S.log.gset"),f'çıkınca form boş geliyor {form()[:3]}')
        # Ekipmanlar'dan elle set eklemek forma götürmez
        E("()=>{__bh.S.lfOpen=false;__bh.S.pTab='gear';__bh.showTab('log')}");W(100);P.click('#tab-log [data-gs=""]');W(150);P.fill('#gNm','İki');P.select_option('#gSr','r1');P.click('#gOk');W(200);chk(E("!__bh.S.lfOpen&&__bh.S.pTab==='gear'"),'Profil\'den eklenen set Av ekle\'yi açmıyor')
        # hiç ekipmanı yok
        E("g=>{__bh.gearSave(g)}",BOS);dol();f0=form();chk(E("!document.querySelector('#lgInd')&&!!document.querySelector('#egN')"),'ekipmanı olmayan: satır var, kutular yok');P.screenshot(path=f'{EK}/ekipyok_{dil}.png');P.click('#egN');W(250);chk(E("__bh.S.pTab==='gear'&&!document.querySelector('#gFm')"),'önce Ekipmanlar açılıyor');P.click('[data-ga=rod]');P.fill('#gBr','Shimano');P.click('#gOk',force=True);W(200);chk(E("__bh.S.pTab==='gear'&&!__bh.S.lfOpen"),'ürün ekleyince orada kalıyor')
        P.click('#tab-log [data-gs=""]');W(150);P.select_option('#gSr',index=1);P.click('#gOk');W(300);chk(E("__bh.S.lfOpen&&!!__bh.S.log.gset") and form()==f0,f'set kaydedince forma dönüyor {form()}')
        E("g=>{__bh.gearSave(g)}",BOS);dol();f0=form();P.click('#egN');W(150);P.click('nav.tabs [data-t=log]');W(150);P.click('nav.tabs [data-t=add]');P.wait_for_selector('#egT');chk(form()==f0,'Ekipmanlar\'dayken + düğmesi aynı forma dönüyor');P.click('#egN');W(150);P.click('nav.tabs [data-t=today]');P.click('nav.tabs [data-t=add]');P.wait_for_selector('#egT');chk(form()[:3]==['','',''],'yarım bırakılıp başka sekmeye geçilince form boş')
        chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
def capari(b):
    for dil in('tr','en'):
        en=dil=='en';kur();D['posts/p1']['cx']['ds']='Çapar';D['posts/p2']['cx']['ds']='Çapari';D['posts/p3']['cx']['ds']='Sabiki';D['posts/p3']['bait']='Çapari';D['pub/mertkaya']['ds']=['capar','surf']
        P=ac(b,w=360,h=740,dil=dil,bit_gear=GR,bit_catches=[{'id':'a1','fish':'Levrek','len':'50','w':'','bait':'Çapari','dis':'capar','date':'1 Ocak 2027','time':'06:00','lat':36.85,'lon':30.6,'cx':{'p':1012},'score':50}],**G);E=P.evaluate;W=P.wait_for_timeout;P.wait_for_function('__bh.KSF.on');A,Y=('Sabiki','Sabiki rig') if en else ('Çapari','Çapari')
        P.click('nav.tabs [data-t=comm]');P.wait_for_selector('[data-kp="f:p1"]');rp=lambda i:(E("i=>__bh.cmReport(__bh.CM.find(p=>p.id===i))",i),W(200),P.inner_text('#cmRp'),E("__bh.bhStep()"),W(120))[2]
        for i in('p1','p2','p3'):t=rp(i);d=re.search((r'Discipline|Style|Fishing style|Method' if en else 'Disiplin')+r'\W+([^\n·]+)',t);chk(A in t and not re.search(r'Çapar(?!i)',t) and (i!='p3' or not en or 'Sabiki rig' in t),f'{dil} {i} raporda {A} {d and d[1]!r}')
        chk(not en or 'Sabiki rig' not in rp('p2'),'disiplin yem adıyla karışmıyor');E("()=>{__bh.S.pTab='log';__bh.S.lfOpen=false;__bh.S.catchOpen='a1';__bh.showTab('log')}");W(200);t=P.inner_text('#tab-log');chk((f'{Y} · {A}') in t and not re.search(r'Çapar(?!i)',t),'günlükte yem ve disiplin ayrı')
        P.click('nav.tabs [data-t=add]');P.wait_for_selector('#ldis');chk(A in E("[...document.querySelectorAll('#ldis option')].map(o=>o.textContent)") and Y in E("[...document.querySelectorAll('#lbs option')].map(o=>o.textContent)"),f'Av ekle: disiplin {A}, yem {Y}');chk(E("__bh.cxPub(__bh.S.catches[0],'tam','').ds")=='Çapari','gönderiye "Çapari" yazılıyor');chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
        P=ac(b,w=360,h=740,dil=dil,bit_onb=0);P.evaluate("()=>{localStorage.removeItem('bit_onb');localStorage.removeItem('bit_accq')}");P.reload();P.wait_for_timeout(900);k=''
        for _ in range(8):
            k+=P.evaluate("(document.querySelector('#onbv')||{}).innerText||''")
            if 'Surfcasting' in k:break
            P.evaluate("(()=>{const o=document.querySelector('#onbv');if(!o)return;const b=[...o.querySelectorAll('button')].filter(x=>/^(Devam|İleri|Başla|Next|Continue|Start)/.test(x.textContent.trim()));if(b.length)b[b.length-1].click()})()");P.wait_for_timeout(200)
        chk('Surfcasting' in k and A in k.split('\n') ,f'tanışmada {A}');P.context.close()
def metin(b):
    s=oku('deneme','index.html');x=re.findall(r"(?:You|I|We|They)[’']ve\b[^\"]{0,40}",s);chk(not x,f'İngilizce metinlerde \'ve kısaltması yok {x[:3]}')
    kur();P=ac(b,dil='en');t=["You have used today's 3 shares.","You have shared this catch before","I have verified, continue"];chk(P.evaluate("L=>L.every(x=>__bh.T(x)===x&&__bh.T(__bh.T(x))===x)",t),'iki kez çevrilse de bozulmuyor');P.context.close()
def surum(b):
    for a in('index.html','sw.js'):
        t=oku('deneme',a);chk(int((re.search(r'BH_V=(\d+)',t) or re.search(r'bit-deneme-v(\d+)',t))[1])>=101,a+' sürümü')
B={'acik':acik,'arka':arka,'kapali1':kapali1,'kapali2':kapali2,'kapali3':kapali3,'bakinca':bakinca,'tablo':tablo,'mera':mera,'web':web,'ara':ara,'ekip':ekip,'setyok':setyok,'capari':capari,'metin':metin,'surum':surum}
exec(_t97[_t97.index('if len(sys.argv)<2:'):])
