# v98: Av ekle baştan açılır, sohbet, takip hapı, zehir uyarısı, fotoğraf ekleme, bildirim izni, yeni kartlar, ülkeye göre liste ve sınır: python3 testler/test_v98.py [bölüm…]
# Sahte sunucu ve yardımcılar test_v97'den alınır. Sunucu tarafı: test_bildirim.js, kurallar: kural_testi.js.
import os, sys
_g=os.path.abspath(__file__);__file__=os.path.join(os.path.dirname(_g),'test_v97.py');os.environ.setdefault('EK','/tmp/v98')
_t97=open(__file__,encoding='utf8').read();exec(_t97[:_t97.index('def kes(b):')]);HL=lambda f,u,g,sc:{'f':f,'l':57,'u':u,'at':N()-g*864e5,'sc':sc,'cx':{'p':1013,'dp':-1.2,'ws':14,'wh':.6,'sst':18,'ph':.3,'hr':7}};_f=__file__=_g
YK=json.load(open(os.path.join(os.path.dirname(_g),'..','notlar','yeni-kartlar.json'),encoding='utf8'));KA=YK['kartlar'];BER=(52.5,13.4);ATN=(37.94,23.6)
FOTO=EK+'/foto.png'
if not os.path.exists(FOTO):
    import struct, zlib
    os.makedirs(EK,exist_ok=True);w,h=900,1200;c=lambda t,d:struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d));t=f'{FOTO}.{os.getpid()}';open(t,'wb').write(b'\x89PNG\r\n\x1a\n'+c(b'IHDR',struct.pack('>2I5B',w,h,8,2,0,0,0))+c(b'IDAT',zlib.compress(b''.join(b'\0'+bytes((90,150,120+y%90))*w for y in range(h))))+c(b'IEND',b''));os.replace(t,FOTO)
def yer(P,la,lo):P.evaluate("([a,o])=>{const S=__bh.S;S.lat=a;S.lon=o;S.src='map'}",[la,lo])
# formdaki bütün alanlar: ekranda görünen ve saklanan
ALAN="""()=>{const v=q=>{const e=document.querySelector(q);return e?(e.type==='checkbox'?e.checked:e.value):null},g=__bh.S.log;return {len:v('#llen'),w:v('#lw'),not:v('#ln'),saat:v('#lt'),gun:v('#ldt')||g.day||'',tur:g.sp,dis:v('#ldis')||'',yem:g.bait||'',yemd:[g.color,g.bq,g.bother].join(''),kamis:g.grod||'',makine:g.greel||'',ip:g.gline||'',set:g.gset||'',foto:g.photo||'',ft:g.ft||'all',gizli:!!g.priv,mera:!!g.ms,mad:g.mn||'',noloc:!!g.noloc,src:g.src,lat:+(+g.lat).toFixed(4),lon:+(+g.lon).toFixed(4)}}"""
DOLU="""()=>{const g=__bh.S.log;Object.assign(g,{sp:'Akya',bait:'Karides',color:'k',bq:'q',bother:'x',dis:'Spin',gset:'s1',grod:'r1',greel:'m1',gline:'i1',ft:'sea',photo:'data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7',day:'2026-12-01',time:'09:21',timeSet:true,priv:true,ms:true,mn:'Eski koy',lat:39.5,lon:26.5,src:'map'});__bh.showTab('log')}"""
def form(b):
    kur();P=ac(b,bit_gear={'rod':[{'id':'r1','br':'Daiwa','md':'Emblem','len':'420','use':''}],'reel':[{'id':'m1','br':'Daiwa','md':'Ninja'}],'line':[{'id':'i1','br':'X','md':'Y'}],'bait':['Karides'],'own':[],'set':[{'id':'s1','nm':'Surf','rod':'r1','reel':'m1','line':'i1','lid':''}]});E=P.evaluate;W=P.wait_for_timeout
    ekle=lambda:(P.click('nav.tabs [data-t=add]'),P.wait_for_selector('#llen'),W(150))
    def dol():
        E(DOLU);P.wait_for_selector('#llen');P.fill('#llen','77');P.fill('#lw','3');P.fill('#ln','eski not');W(80)
    ekle();T0=E(ALAN);bos=lambda:{k:v for k,v in E(ALAN).items() if k!='saat' and v!=T0[k]};simdi=lambda:abs((lambda a:int(a[:2])*60+int(a[3:]))(E(ALAN)['saat'])-E("(()=>{const d=new Date();return d.getHours()*60+d.getMinutes()})()"))<=1
    chk(T0['len']==T0['w']==T0['not']==T0['yem']==T0['dis']==T0['foto']==T0['kamis']==T0['set']=='' and not T0['gizli'] and not T0['noloc'] and T0['lat']==36.88 and simdi(),f'ilk açılış: boş, saat ve yer o anki {T0}')
    dol();x=E(ALAN);chk(x['len']=='77' and x['tur']=='Akya' and x['gizli'] and x['mad']=='Eski koy' and x['kamis']=='r1' and x['set']=='s1' and x['saat']=='09:21' and x['src']=='map' and x['foto'],f'bütün alanlar dolu {x}');P.screenshot(path=EK+'/f_dolu.png')
    # kaydetmeden çıkışın her yolu
    yol_=[('alt çubuktan Bugün',lambda:P.click('nav.tabs [data-t=today]')),('Keşfet',lambda:P.click('nav.tabs [data-t=comm]')),('geri tuşu',lambda:E("__bh.bhStep()")),('Balıklar',lambda:P.click('nav.tabs [data-t=fish]')),('Harita sekmesi',lambda:E("__bh.showTab('map')"))]
    for ad,f in yol_:
        dol();f();W(150);ekle();k=bos();chk(not k and simdi(),f'{ad}: hiçbir alan kalmıyor {k}')
    dol();x=E(ALAN);P.click('nav.tabs [data-t=add]');W(150);y=E(ALAN);chk(x==y,'form açıkken "+"ya basmak yazılanı silmiyor (formdan çıkılmadı)')
    # haritadan seç: hiçbir şey silinmez
    dol();P.check('#lpriv') if not P.is_checked('#lpriv') else None;E("()=>{__bh.S.log.src='gps';__bh.S.log.lat=36.88;__bh.S.log.lon=30.7;__bh.showTab('log')}");P.fill('#llen','77');P.fill('#ln','eski not');chk(P.inner_text('#lmap')=='Haritadan seç','yer haritadan değilken "Haritadan seç"');x=E(ALAN)
    P.click('#lmap');W(200);chk(E("__bh.S.tab")=='map','harita açılıyor');E("()=>{const S=__bh.S;S.forLog=true;__bh.pickPoint(36.7,30.5)}");W(300)
    if E("__bh.S.tab")!='log':
        for q in('#toLog','#useLog','#mpUse','[data-use]'):
            if P.query_selector(q):P.click(q);break
        W(300)
    y=E(ALAN);f={k:(x[k],y[k]) for k in x if x[k]!=y[k] and k not in('lat','lon','src')};chk(E("__bh.S.tab")=='log' and not f and y['lat']==36.7 and y['src']=='map',f'haritadan dönünce yalnız yer değişiyor {f} {y["lat"]}')
    d=E("(()=>{const b=document.querySelector('#lmap'),c=getComputedStyle(b);return [b.innerText,b.scrollWidth<=b.clientWidth+1,c.color]})()");chk(d[:2]==['Haritadan seçildi',True],f'"Haritadan seçildi", sığıyor {d}');P.locator('#lmap').scroll_into_view_if_needed();P.screenshot(path=EK+'/f_harita.png')
    P.click('#lmap');W(200);E("__bh.bhStep()");W(250);y2=E(ALAN);chk(E("__bh.S.tab")=='log' and y2==y,f'haritadan seçmeden geri dönünce de duruyor { {k:(y[k],y2[k]) for k in y if y[k]!=y2[k]} }')
    # haritadaki "Av kaydet"
    E("__bh.showTab('today')");E("()=>{__bh.S.forLog=false;__bh.showTab('map');__bh.pickPoint(36.75,30.55)}");W(300);chk(bool(P.query_selector('#toLog')),'haritada "Av kaydet" var');E("document.querySelector('#toLog').click()");P.wait_for_selector('#llen');k=bos();chk(set(k)=={'src','lat','lon'} and (k['lat'],k['src'])==(36.75,'map') and P.inner_text('#lmap')=='Haritadan seçildi',f'haritadaki "Av kaydet" seçilen noktayla, gerisi boş {k}')
    # kayıt: Vazgeç hiçbir şeyi silmez, kaydedince sıfırlanır
    E("()=>{__bh.meraSave([{id:'k',lat:36.7503,lon:30.55,nm:'Kayalık',nt:''}])}")
    E("()=>{Object.assign(__bh.S.log,{sp:'Akya',priv:true,dis:'Spin'});__bh.showTab('log')}");P.fill('#llen','62');P.fill('#lw','2');P.fill('#ln','not');P.check('#lms');W(100);P.fill('#lmn','Yeni yer');x=E(ALAN);n=E("__bh.S.catches.length");P.click('#lf [type=submit]');P.wait_for_selector('#mrNr');P.click('#nrX');W(200);y=E(ALAN);x['mad']=y['mad']='';chk(x==y and E("__bh.S.catches.length")==n,f'yakın mera "Vazgeç": form duruyor { {k:(x[k],y[k]) for k in x if x[k]!=y[k]} }')
    P.uncheck('#lms');W(100);x=E(ALAN);P.click('#lf [type=submit]');P.wait_for_selector('#bhYes');P.click('#bhNo') if P.query_selector('#bhNo') else E("__bh.bhStep()");W(200);y=E(ALAN);chk(x==y and E("__bh.S.catches.length")==n,f'onay penceresinde vazgeç: form duruyor { {k:(x[k],y[k]) for k in x if x[k]!=y[k]} }')
    P.click('#lf [type=submit]');P.wait_for_selector('#bhYes');P.click('#bhYes');P.wait_for_function("__bh.S.lfOpen===false",timeout=20000);W(500);c=E("__bh.S.catches[__bh.S.catches.length-1]");chk(c['len'] in(62,'62') and c['lat']==36.75 and c['priv'],'av doğru kaydedildi');E("document.querySelector('#shFl')&&document.querySelector('#shFl').remove()");ekle();k=bos();chk(not k and simdi(),f'kayıttan sonra hiçbir alan kalmıyor {k}')
    chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
    # tahmin için başka yer seçiliyken yeni av kullanıcının yeriyle başlar; konum gecikince yazılanlar silinmez
    P=ac(b);E=P.evaluate;E("""()=>{navigator.geolocation.getCurrentPosition=f=>{window.__gp=()=>f({coords:{latitude:36.9,longitude:30.8,accuracy:5}})};__bh.S.gps={lat:36.88,lon:30.7};__bh.S.lat=52.5;__bh.S.lon=13.4;__bh.S.src='map'}""");P.click('nav.tabs [data-t=add]');P.wait_for_selector('#llen');P.wait_for_timeout(150);x=E(ALAN);chk((x['lat'],x['src'])==(36.88,'gps'),f'yer kullanıcının yeri {x["lat"]}')
    P.fill('#llen','44');E("__gp()");P.wait_for_timeout(150);x=E(ALAN);chk(x['lat']==36.9 and x['len']=='44' and E("document.activeElement.id")=='llen','taze konum gelince yer yenileniyor, yazılan ve imleç duruyor')
    E("()=>{const g=__bh.S.log;g.lat=36.7;g.lon=30.5;g.src='map'}");E("__gp()");P.wait_for_timeout(100);chk(E(ALAN)['lat']==36.7,'haritadan seçilen yere konum yazılmıyor');chk(not P.E,f'sayfa hatası yok {P.E[:2]}')
    P.context.close();P=ac(b,dil='en');P.click('nav.tabs [data-t=add]');P.wait_for_selector('#llen');P.evaluate("()=>{__bh.S.log.src='map';__bh.showTab('log')}");chk(P.inner_text('#lmap')=='Picked on map','EN: Picked on map');P.context.close()
def sohbet(b):
    kur();D['freq/r9']={'f':'me','t':'cemaydin','fn':'Me','fu':'me','tn':'Cem','tu':'cemaydin','st':'a','ts':N()}
    for i in range(30):D[f'msgs/m{i:02}']={'f':'mertkaya' if i%2 else 'me','t':'me' if i%2 else 'mertkaya','p':'me_mertkaya','x':f'Mesaj {i}','ts':N()-(40-i)*60000}
    D['msgs/m99']={'f':'mertkaya','t':'me','p':'me_mertkaya','x':'Minekop','k':'post','pid':'p1','pc':'posts','ts':N()-1000}
    P=ac(b);E=P.evaluate;W=P.wait_for_timeout;P.wait_for_function("__bh.FR.on");W(800);E("__bh.frChat('mertkaya')");chkB(P,lambda:E("!!document.querySelector('.chPo img')"),'gönderi kutusu yüklendi');W(700)
    ALT="(()=>{const l=document.querySelector('#chv .chL')||document.querySelector('.chPo').closest('[class]').parentElement;let e=document.querySelector('.chPo');while(e&&!(e.scrollHeight>e.clientHeight+5&&/auto|scroll/.test(getComputedStyle(e).overflowY)))e=e.parentElement;window.__l=e;return [Math.round(e.scrollHeight-e.scrollTop-e.clientHeight),Math.round(document.querySelector('.chPo').getBoundingClientRect().bottom-document.querySelector('#chv .chI').getBoundingClientRect().top)]})()"
    r=E(ALT);chk(r[0]<=1 and r[1]<=0,f'sohbet en son mesajda açılıyor, kutunun altında kalmıyor {r}');chk(E("(document.activeElement||{}).tagName") not in('INPUT','TEXTAREA') and P.is_visible('#chv .chI input,#chv .chI textarea'),'klavye açılmıyor, "Mesaj yaz" kutusu duruyor');P.screenshot(path=EK+'/sohbet.png')
    P.click('#chv .chI input,#chv .chI textarea');chk(E("document.activeElement.tagName") in('INPUT','TEXTAREA'),'kutuya dokununca yazılıyor')
    P.set_viewport_size({'width':390,'height':500});W(300);r=E(ALT);chk(r[0]<=1,f'klavye açılınca son mesaj görünür {r}');P.set_viewport_size({'width':390,'height':844});W(200)
    E("__l.scrollTop=0");W(150);E("()=>{const i=document.createElement('div');i.style.height='200px';__l.appendChild(i)}");W(200);chk(E("__l.scrollTop")<5,'yukarı kaydıran aşağı çekilmiyor');chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
def haber(b):
    B='#tab-log .hbR'
    for dil in('tr','en'):
        en=dil=='en'
        for n in(1,2):
            kur();D['hab/me']={'pr':True,'pu':0,'tz':'Europe/Istanbul','lang':dil,'up':1,'L':{f'e{i}':HL('Minekop','cemaydin',i+3,80) for i in range(n)}};P=ac(b,dil=dil,bit_meras=[{'id':'m1','lat':36.8,'lon':30.6,'nm':'Koy','nt':''}]);E=P.evaluate;P.wait_for_function("__bh.HB.d&&__bh.HB.d.L");E("()=>{__bh.S.pTab='mera';__bh.showTab('log')}");P.wait_for_timeout(300)
            t=P.inner_text('.hbR b');chk(t==(('Watching your spots for 1 catch’s conditions' if n==1 else 'Watching your spots for 2 catches’ conditions') if en else f'{n} avın şartları meralarında aranıyor'),t)
            r=E("(()=>{const e=document.querySelector('.hbR'),c=getComputedStyle(e),q=e.getBoundingClientRect(),s=e.querySelector('svg'),b=e.querySelector('b');return [q.height,q.width<370,c.fontSize,c.color,c.backgroundImage.includes('rgb(63, 127, 166)'),getComputedStyle(s).fill,b.scrollWidth<=b.clientWidth+1,e.innerText.trim().endsWith('›')]})()");chk(r==[36,True,'13px','rgb(255, 255, 255)',True,'rgb(245, 181, 68)',True,True],f'{dil} {n}: küçük mavi hap, dolu sarı zil {r}')
            if n==1:
                for th in('acik','gece'):
                    E("t=>{__bh.U.th=t;__bh.applyTheme()}",th);c=E("(()=>{const c=getComputedStyle(document.querySelector('.hbR')),s=getComputedStyle(document.querySelector('.hbR svg'));return [c.color,s.fill,s.stroke]})()");chk(c==['rgb(255, 255, 255)','rgb(245, 181, 68)','rgb(245, 181, 68)'],f'{th}: renkler {c}');P.screenshot(path=f'{EK}/hap_{dil}_{th}.png')
            P.set_viewport_size({'width':320,'height':640});P.wait_for_timeout(150);chk(E("document.documentElement.scrollWidth<=innerWidth") and E("document.querySelector('.hbR').getBoundingClientRect().right<=320"),f'{dil}: 320 px ekranda taşmıyor');P.set_viewport_size({'width':390,'height':844})
            P.click('.hbR');P.wait_for_timeout(250);t=P.inner_text('#hbLs');d=E("(()=>{const d=new Date(__bh.HB.d.L.e0.at+60*864e5);return [d.getDate(),d.getMonth()]})()")
            chk((re.search(r'Tracking until %d \w{3}\b'%d[0],t) if en else re.search(r'Takip %d \w+’[ae] kadar sürüyor'%d[0],t)) and not re.search('gün kaldı|days left',t),f'bitiş tarihi yazıyor {t[-90:]!r}')
            if n==1:P.screenshot(path=f'{EK}/takip_{dil}.png')
            chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
    kur();P=ac(b);E=P.evaluate;x=E("[...Array(12)].map((_,m)=>__bh.hbEnd({at:new Date(2027,m,1,12).getTime()-60*864e5}))");chk(x==[f'Takip 1 {a} kadar sürüyor' for a in('Ocak’a','Şubat’a','Mart’a','Nisan’a','Mayıs’a','Haziran’a','Temmuz’a','Ağustos’a','Eylül’e','Ekim’e','Kasım’a','Aralık’a')],f'ay ekleri {x}')
    P.click('nav.tabs [data-t=comm]');P.click('[data-kp="f:p1"] [data-rp]');P.wait_for_timeout(300);chk('Bu şartlar meralarından birinde oluşunca haber verelim mi?' in P.inner_text('#rpHb'),'rapordaki soru');P.context.close()
    P=ac(b,dil='en');P.click('nav.tabs [data-t=comm]');P.click('[data-kp="f:p1"] [data-rp]');P.wait_for_timeout(300);chk('Notify you when these conditions occur at one of your spots?' in P.inner_text('#rpHb'),'EN soru');P.evaluate("__bh.bhStep()");P.evaluate("__bh.U.tpro='free'")
    P.evaluate("__bh.openSet()");P.wait_for_timeout(200);t=P.inner_text('#setv');chk('Spot score alert' in t and 'Spots puan' not in t and 'puanı bildirimi' not in t,'EN Ayarlar: mera puanı bildirimi tam çevrili');P.context.close()
    P=ac(b,dil='en',pro=0);P.evaluate("__bh.openSet()");P.wait_for_timeout(200);t=P.inner_text('#setv');chk('Spot score alert (Pro)' in t and 'puanı' not in t,'EN Ayarlar, Pro değilken');P.screenshot(path=EK+'/ayar_en.png');P.context.close()
def zehir(b):
    kur();P=ac(b,h=640);E=P.evaluate;W=P.wait_for_timeout;P.click('nav.tabs [data-t=fish]');P.wait_for_selector('#fs',state='attached');sec=lambda n:(E("n=>{__bh.S.fsel=n;__bh.showTab('fish')}",n),W(150));sec('Trakonya')
    ac_=lambda:(P.click('.pzH'),W(100));acik=lambda:P.is_visible('#pzB')
    chk(not acik(),'kapalı geliyor');ac_();chk(acik(),'dokununca açılıyor');P.screenshot(path=EK+'/zehir.png');P.locator('#pzB').click(position={'x':20,'y':12});W(100);chk(acik(),'içine dokununca kapanmıyor');P.mouse.wheel(0,250);W(200);E("window.scrollBy(0,80)");W(100);chk(acik(),'kaydırınca kapanmıyor')
    P.locator('.fwt').click();W(120);chk(not acik() and E("__bh.S.fsel")=='Trakonya' and P.get_attribute('.pzH','aria-expanded')=='false' and P.inner_text('.pzH i')=='▾','başka yere dokununca kapanıyor');ac_();chk(acik(),'yeniden açılıyor');E("__bh.bhStep()");W(150);chk(not acik() and E("__bh.S.fsel")=='Trakonya' and E("__bh.S.tab")=='fish','geri tuşu önce uyarıyı kapatıyor');E("__bh.bhStep()");W(150);chk(not E("__bh.S.fsel"),'sonraki geri eskisi gibi');sec('Trakonya');ac_();P.click('.pzH');W(100);chk(not acik(),'kendi satırından da kapanıyor');chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
def foto(b):
    kur();D['posts/p8']=P_('me',s=1,lk=7,cm=3,fish='Levrek',cid='1766900000000');D['fposts/p9']=P_('me',s=1,rd=['me','mertkaya'],lk=2,cm=0);D['posts/pm']=P_('me',s=2,k='m',mn='Koy',fish='',loc='tam',lat=36.8,lon=30.6)
    c={'id':'1766900000000','fish':'Levrek','len':57,'date':'2026-12-30','time':'10:00','lat':36.858,'lon':30.62};P=ac(b,bit_catches=[c]);E=P.evaluate;W=P.wait_for_timeout;P.click('nav.tabs [data-t=comm]');P.wait_for_selector('[data-kp="f:p8"]');chkB(P,lambda:E("__bh.S.catches.length")==1,'av yerinde')
    ac_=lambda i:(E("i=>__bh.poOpen(__bh.KSF.pub.concat(__bh.KSF.fr).concat(__bh.KSF.pv||[]).find(p=>p.id===i))",i),P.wait_for_selector('#pfN'),W(150))
    ac_('p5');chk(not P.query_selector('#pfP'),'fotoğrafı olanda "Fotoğraf ekle" yok');E("__bh.bhStep()");W(150);ac_('pm');chk(not P.query_selector('#pfP'),'merada yok');E("__bh.bhStep()");W(150)
    ac_('p8');chk(P.inner_text('#pfP').strip()=='Fotoğraf ekle','fotoğrafsızda "Fotoğraf ekle"');P.screenshot(path=EK+'/foto1.png');P.fill('#pfN','yeni not')
    def sec():
        with P.expect_file_chooser() as f:P.click('#pfP')
        f.value.set_files(FOTO);P.wait_for_selector('#peN');W(400)
    sec();P.screenshot(path=EK+'/foto2.png');P.click('#peX');P.wait_for_selector('#pfP');W(150);chk(P.input_value('#pfN')=='yeni not','kırpmadan vazgeçince forma dönüyor, yazı duruyor');chk(D['posts/p8']['ph']=='','kayda dokunulmadı')
    sec();P.click('#peN');P.wait_for_function("!document.querySelector('#pfP')&&document.querySelector('#pfN')");W(200);P.screenshot(path=EK+'/foto3.png');chk(P.input_value('#pfN')=='yeni not' and E("!!document.querySelector('.poN img')"),'seçilen fotoğraf formda');D0=dict(D['posts/p8']);n=len([k for k in D if k.startswith(('ntf/','gain/','stories/'))])
    E("[...document.querySelectorAll('button')].filter(b=>b.offsetParent&&b.textContent.trim()==='Kaydet').pop().click()");chkB(P,lambda:str(D['posts/p8'].get('ph','')).startswith('https://'),'fotoğraf gönderiye yazıldı');W(400);y=D['posts/p8']
    chk((y['lk'],y['cm'],y['ts'],y['uid'],y['cid'],y['note'])==(7,3,D0['ts'],'me',D0['cid'],'yeni not'),'beğeni, yorum, tarih ve av aynı; açıklama değişti');chk({k for k in y if y.get(k)!=D0.get(k)}<={'ph','note','bg','tg','tu','cx','cd','sc','reg','rg','fish','len','w','bait','loc','lat','lon'},f'kuralın izin verdiği alanlar { {k for k in y if y.get(k)!=D0.get(k)} }');chk(len([k for k in D if k.startswith(('ntf/','gain/','stories/'))])==n,'bildirim, kanca, hikaye yok')
    chkB(P,lambda:str(E("__bh.S.catches[0].photo||''")).startswith('data:image/jpeg'),'fotoğrafı olmayan ava da eklendi');chk(E("__bh.S.catches.length")==1 and not P.query_selector('#poed') and not P.query_selector('#pfN'),'av çoğalmadı, ekranlar kapandı');chkB(P,lambda:E("!!document.querySelector('[data-kp=\"f:p8\"] .kpPh')"),'akışta fotoğraf görünüyor');P.screenshot(path=EK+'/foto4.png')
    ac_('p9');sec();E("__bh.bhStep()");W(250);chk(bool(P.query_selector('#pfN')) or E("__bh.S.tab")=='comm','geri tuşu takılmıyor');chk(D['fposts/p9']['ph']=='','geri tuşuyla kayıt yok');chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
def izin(b):
    kur()
    for dil in('tr','en'):
        en=dil=='en';P=ac(b,dil=dil,bit_meras=[{'id':'m1','lat':36.8,'lon':30.6,'nm':'Koy','nt':''}]);E=P.evaluate;W=P.wait_for_timeout;E("void Object.defineProperty(Notification,'permission',{get:()=>window.__np||'default',configurable:true})");V=lambda q='.ntOf':P.query_selector(q)
        E("__bh.openNotif()");W(200);chk(not V(),'tarayıcıda izin sorulmamışken satır yok');E("()=>{window.__ok=false;window.__set=0;window.BluehookAndroid={ver:()=>'1.8',askNotify(){},plan:()=>'deneme',clearNotes(){},fcmToken:()=>''};__bh.openNotif()}");W(150);chk(not V(),'izni bildiremeyen eski APK\'da satır yok')
        E("()=>{BluehookAndroid.noteOk=()=>window.__ok;BluehookAndroid.noteSet=()=>{window.__set++};__bh.openNotif()}");W(150);t=P.inner_text('.ntOf').replace('\n',' ');chk(t==('Notifications are off Turn on' if en else 'Bildirimlerin kapalı Aç'),t);P.screenshot(path=f'{EK}/izin_{dil}.png')
        P.click('[data-ntof]');chk(E("__set")==1,'"Aç" telefonun ayarını açıyor');E("()=>{__ok=true;__bhNote()}");W(200);chk(not V(),'izin açılınca satır kalkıyor');E("()=>{__ok=false;__bhNote()}");W(200);chk(bool(V()),'kapatınca çıkıyor');E("__bh.bhStep()");W(150)
        P.click('nav.tabs [data-t=comm]')
        for w,h in((390,844),(360,640)):
            P.set_viewport_size({'width':w,'height':h});W(200);P.click('[data-kp="f:p1"] [data-rp]');W(300);chk(not V('#rpHb .ntOf'),'"Haber ver"e basılmadan raporda satır yok');P.click('#rpHb [data-hb]');chkB(P,lambda:bool(V('#rpHb .ntOf')),'basınca raporda "Bildirimlerin kapalı"');W(200);r=E("(()=>{const e=document.querySelector('#rpHb'),q=e.getBoundingClientRect();let p=e.parentElement;while(p&&!/auto|scroll|hidden/.test(getComputedStyle(p).overflowY))p=p.parentElement;return [Math.round(q.bottom),innerHeight,p?p.scrollHeight-p.clientHeight:0]})()");chk(r[0]<=r[1] and r[2]<=1,f'{w}x{h}: rapor yine tek ekranda {r}');P.screenshot(path=f'{EK}/izin_rapor_{dil}_{w}.png');P.click('#rpHb [data-hb]');W(300);E("__bh.bhStep()");W(150)
        P.set_viewport_size({'width':390,'height':844});E("()=>{delete window.BluehookAndroid;window.__np='denied';__bh.openNotif()}");W(200);chk(bool(V()) and not V('[data-ntof]'),'tarayıcıda engelliyse yalnız bilgi, "Aç" yok');chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
def kart(b):
    kur();P=ac(b);E=P.evaluate;W=P.wait_for_timeout;I=E("__bh.INFO");AL=E("__bh.ALIAS");F_=E("__bh.FISH");FM=E("__bh.FIMG_F");LI=E("__bh.LIMITS");PZ_=E("__bh.PZ");KO=os.path.join(os.path.dirname(_g),'..')
    chk(len(KA)==74 and len(F_)==142==len(set(F_)) and F_==E("[...__bh.FISH].sort((a,b)=>a.localeCompare(b,'tr'))"),'74 yeni kart, toplam 142, sıralı');sw=open(KO+'/deneme/sw.js',encoding='utf8').read();k=[]
    for c in KA:
        n=c['ad'];g=c['img']+'.jpg'
        if I.get(n)!=[c['latince'],*c['bilgi']]:k.append((n,'bilgi'))
        if not set(c.get('takma') or [])<=set(AL.get(n,[])):k.append((n,'takma'))
        if FM.get(n)!='local:img/'+g or f"'img/{g}'" not in sw or open(f'{KO}/deneme/img/{g}','rb').read()!=open(f'{KO}/cizim/onayli/{g}','rb').read():k.append((n,'resim'))
        if bool((LI.get(n)or{}).get('banned'))!=bool(c.get('yasakTR')):k.append((n,'yasak'))
        if bool(PZ_.get(n))!=bool(c.get('uyari')):k.append((n,'uyarı'))
    chk(not k,f'kart verisi yeni-kartlar.json ile aynı {k}');chk(LI['Lagos - Portakal benekli']['cnt']=='1 adet' and LI['Lagos - Portakal benekli']['ban']==[[6,1,8,31]] and 'min' not in LI['Lagos - Portakal benekli'],'Portakal benekli lagos sınırı, 50 cm yok')
    P.click('nav.tabs [data-t=fish]');P.wait_for_selector('#fs',state='attached');sec=lambda n:E("n=>{__bh.S.fsel=n;__bh.showTab('fish');return document.querySelector('#tab-fish').innerText}",n);SU={'tuzlu':'Tuzlu su','tatli':'Tatlı su','ikisi':'Tuzlu ve tatlı su'};k=[]
    for c in KA:
        t=sec(c['ad']);y='Koruma altında' in t
        if E("(document.querySelector('.fwt')||{}).innerText")!=SU[c['su']] or c['latince'] not in t or c['bilgi'][0] not in t or y!=bool(c.get('yasakTR')) or 'undefined' in t:k.append((c['ad'],y))
        if c.get('uyari'):
            u=YK['uyarilar'][c['uyari']];z=E("(()=>{const h=document.querySelector('.pzH');if(!h)return '';h.click();return document.querySelector('.pz').innerText})()");a=[u['baslik'],u['metin']]+([u['ilk_ek']] if u.get('ilk_ek') else [])+([u['ilk_baslik']] if u.get('ilk_baslik') else [])+(u['ilkyardim'] if isinstance(u.get('ilkyardim'),list) else [])
            if not all(x in z for x in a) or ('undefined' in z):k.append((c['ad'],'uyarı',z[:200]))
    chk(not k,f'74 kart ekranda doğru {k[:4]}');chk(E("(()=>{const f=__bh.PZ;return f['Vatoz'][4].length===f['İskorpit'][4].length+1&&f['Trakonya'][4].length===f['İskorpit'][4].length})()"),'ilk yardım adımları')
    for n in('Vatoz','Balon balığı - Benekli','Köpekbalığı - Camgöz (mahmuzlu)','Lagos - Portakal benekli','Lokum - Gümüş'):sec(n);W(350);P.screenshot(path=f"{EK}/kart_{re.sub('[^a-zA-Z]','',n)}.png",full_page=True)
    # arama: kendiliğinden seçilmeyip hepsi listelenenler
    AF=lambda q:E("q=>[__bh.acFull(__bh.FISH,__bh.ALIAS,q),__bh.findMatches(__bh.FISH,__bh.ALIAS,q,99).map(m=>m.n)]",q)
    ok_={'lokum':['Lokum - Gümüş','Lokum - Zurna'],'barbun':['Barbun','Barbun - Paşa (sarı çizgili)'],'mercan':['Mercan','Mercan - Kılkuyruk','Mandagöz mercan'],'hani':['Hani','Yazılı hani'],'sapan':['Kemane - Sapan','Köpekbalığı - Sapan'],'balon':['Balon balığı - Benekli','Balon balığı - Süveyş','Balon balığı - Cüce','Balon balığı - Kaplan'],'köpekbalığı':[c['ad'] for c in KA if c['ad'].startswith('Köpekbalığı')]+['Kedi balığı'],'camgöz':['Köpekbalığı - Camgöz','Köpekbalığı - Camgöz (mahmuzlu)','Köpekbalığı - Bozcamgöz'],'lagos':['Lagos - Portakal benekli','Kum gridası','Çizgili lahoz - Plaka gridası'],'ıskaroz':['Iskaroz','Papağan balığı'],'papağan':['Iskaroz','Papağan balığı'],'ot balığı':['Lapin','Ot sazanı'],'güneş balığı':['Gün balığı','Güneş levreği'],'ıskarmoz':['Lokum - Zurna'],'tral':['Tral','Sarı tral'],'sivriburun':['Sivriburun karagöz','Kefal','Köpekbalığı - Mako (Sivriburun)'],'çekiç':['Köpekbalığı - Çekiç','Köpekbalığı - Küçük çekiç']}
    for q,L in ok_.items():a,m=AF(q);chk(a=='' and set(L)<=set(m) and len(m)>1,f'"{q}": seçilmiyor, hepsi listede {[x for x in L if x not in m]} {len(m)}')
    for q,n in(('çütre','Domuz balığı'),('lokum gümüş','') ,('sargoz','Sargoz'),('hamsi','Hamsi'),('levrek','Levrek'),('trakonya','Trakonya'),('sardalye','Sardalya'),('mako','Köpekbalığı - Mako (Sivriburun)')):a,m=AF(q);chk(a==n or (not n),f'"{q}" → {a or m[:3]}')
    for q,n in(('domuz','Domuz balığı'),('peygamber','Dülger')):chk(AF(q)[1]==[n],f'"{q}": yalnız {n} öneriliyor')
    eski=E("()=>{const F=__bh.FISH.filter(n=>!__bh.YK.some(k=>k[0]===n));return F.map(n=>[n,__bh.findMatches(__bh.FISH,__bh.ALIAS,n,99).map(m=>m.n).includes(n)]).filter(x=>!x[1])}");chk(not eski,f'eski 68 kartın hepsi adıyla bulunuyor {eski}')
    sec('Levrek');P.fill('#fq','');P.click('#fq');P.keyboard.type('köpekbalığı');W(500);r=E("(()=>{const s=document.querySelector('#fsug .sug'),q=s.getBoundingClientRect(),b=[...s.querySelectorAll('button')];return [b.length,s.scrollHeight>s.clientHeight,Math.round(q.height),b.every(x=>x.scrollWidth<=x.clientWidth+1),!!b[0].querySelector('img')]})()");chk(r[0]==len(ok_['köpekbalığı']) and r[1] and r[2]<=400 and r[3] and r[4],f'köpekbalıklarının hepsi, resimli, kaydırılıyor {r}');P.screenshot(path=EK+'/ara.png');chk(not P.E,f'sayfa hatası yok {P.E[:2]}')
    for k_,s_,a_ in(('fish','#fq','#fsug'),('add','#lq','#sug')):
        P.click(f'nav.tabs [data-t={k_}]');P.wait_for_selector(s_);W(200);P.fill(s_,'');P.click(s_);P.keyboard.type('sargoz');W(300);r=E("([k,a])=>[k==='fish'?__bh.S.fsel:__bh.S.log.sp,[...document.querySelectorAll(a+' [data-ac]')].map(b=>b.dataset.ac)]",[k_,a_]);chk(r==['Sargoz',['Sivriburun karagöz']],f'{s_} "sargoz": Sargoz seçiliyor, öteki altta öneri {r}');P.screenshot(path=f'{EK}/sargoz_{k_}.png');P.click(a_+' [data-ac]');W(250);chk(E("k=>k==='fish'?__bh.S.fsel:__bh.S.log.sp",k_)=='Sivriburun karagöz' and not E("a=>document.querySelector(a+' [data-ac]')",a_),'öneriye dokununca o seçiliyor')
    P.click('nav.tabs [data-t=fish]');E("()=>{__bh.S.fsel='Müren';__bh.showTab('fish');document.querySelector('.pzH').click()}");chk('Çiğ kanı zehirlidir' in P.inner_text('.pz'),'Müren uyarısının yeni metni')
    x=E("['Mavi','Kaplan','Fener','Aslan','Zurna','Portakal','Gümüş','Levrek','Trakonya','Lokum','Hani','Vatoz koyu'].map(n=>[n,!!__bh.mrIsFish(n)])");chk(dict(x)=={**{n:False for n in('Mavi','Kaplan','Fener','Aslan','Zurna','Portakal','Gümüş','Vatoz koyu')},**{n:True for n in('Levrek','Trakonya','Lokum','Hani')}},f'mera adı: balık adı uyarısı, yer adları serbest {x}');P.context.close()
    # İngilizce
    P=ac(b,dil='en');E=P.evaluate;P.click('nav.tabs [data-t=fish]');P.wait_for_selector('#fs',state='attached');k=[]
    for c in KA:
        t=E("n=>{__bh.S.fsel=n;__bh.showTab('fish');const h=document.querySelector('.pzH');if(h)h.click();return new Promise(r=>setTimeout(()=>r(document.querySelector('#tab-fish .card').innerText),40))}",c['ad'])
        if not (c['en'] in t and c['info'][0] in t and c['info'][4] in t) or re.search('[ğışİŞĞ]',t.replace(c['ad'],'').replace('Türkiye','')):k.append((c['ad'],re.findall(r'\S*[ğışİŞĞ]\S*',t)[:5],c['en'] in t,c['info'][4] in t))
    chk(not k,f'İngilizce kartlar tam {k[:5]}');E("__bh.S.fsel='Vatoz';__bh.showTab('fish')");P.wait_for_timeout(300);P.screenshot(path=EK+'/kart_en.png',full_page=True);chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
def eski(b):
    # "Lokum" diye kayıtlı her şey yeni adla görünür, hiçbir şey kaybolmaz
    kur();c=lambda i,f:{'id':str(i),'fish':f,'len':30,'date':'2026-12-0'+str(i%9+1),'time':'10:00','lat':36.858,'lon':30.62,'rm':'x'}
    for i in(4,5):D[f'users/me/catches/{i}']=c(i,'Lokum')
    D['posts/lk']=P_('cemaydin',fish='Lokum',s=1);D['hab/me']={'pr':True,'pu':0,'tz':'Europe/Istanbul','lang':'tr','up':1,'L':{'z':HL('Lokum','cemaydin',2,70)}};D['msgs/l1']={'f':'mertkaya','t':'me','p':'me_mertkaya','x':'Lokum','k':'post','pid':'yok','pc':'posts','ts':N()-1000}
    P=ac(b,bit_catches=[c(1,'Lokum'),c(2,'Levrek'),c(3,'Uskumru')],bit_ffav=['Lokum','Levrek'],bit_meras=[{'id':'m1','lat':36.8,'lon':30.6,'nm':'Lokum koyu','nt':'','at':1}]);E=P.evaluate;W=P.wait_for_timeout;P.wait_for_function("!__bh.CS.busy&&__bh.S.catches.length===5&&__bh.HB.d&&__bh.HB.d.L");W(500)
    x=E("__bh.S.catches.map(c=>[c.id,c.fish]).sort()");chk(x==[['1','Lokum - Gümüş'],['2','Levrek'],['3','Uskumru'],['4','Lokum - Gümüş'],['5','Lokum - Gümüş']],f'avlar yeni adla, hiçbiri kaybolmadı {x}');chk(E("__bh.LFAV()")==['Lokum - Gümüş','Levrek'],'favori duruyor');chk(E("__bh.meraList()[0].nm")=='Lokum koyu','mera adı değişmiyor')
    P.click('nav.tabs [data-t=comm]');P.wait_for_selector('[data-kp="f:lk"]');chk('Lokum - Gümüş' in E("document.querySelector('[data-kp=\"f:lk\"]').innerText") and D['posts/lk']['fish']=='Lokum','eski gönderi yeni adla');chkB(P,lambda:E("(document.querySelector('[data-kp=\"f:lk\"] .kpCt')||{}).naturalWidth>300"),'gönderide çizimi çıkıyor')
    E("__bh.hbList()");W(200);chk('Lokum - Gümüş' in P.inner_text('#hbLs'),'takip yeni adla');E("__bh.bhStep()");E("__bh.frChat('mertkaya')");W(400);chk(E("!!document.querySelector('#chv')"),'eski sohbet açılıyor');E("__bh.bhStep()")
    E("()=>{__bh.S.fsel='Lokum - Gümüş';__bh.showTab('fish')}");W(300);t=P.inner_text('#tab-fish');chk('Sillago' in t and E("__bh.FREN.Lokum")=='Lokum - Gümüş','kart açılıyor')
    P.reload();hazir(P);P.wait_for_function("!__bh.CS.busy");W(500);chk(sorted(E("__bh.S.catches.map(c=>c.id)"))==['1','2','3','4','5'],'yeniden açılınca hepsi duruyor')
    E("()=>{__bh.GD.msg='';return __bh.bkRestoreFile(new Blob([JSON.stringify({catches:[{id:'9',fish:'Lokum',date:'2 Ara'},{id:'8',fish:'Turna',date:'2 Ara'}]})]))}");P.wait_for_function("__bh.S.catches.length===7");chk(E("__bh.S.catches.filter(c=>c.id==='9'||c.id==='8').map(c=>c.fish).sort()")==['Lokum - Gümüş','Tatlı su turnası'],'eski yedekten gelen de yeni adla');chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
def ulke(b):
    kur();P=ac(b);E=P.evaluate;W=P.wait_for_timeout
    Y={'Konyaaltı':(36.858,30.62,1),'Çeşme':(38.32,26.3,1),'Sakız':(38.37,26.14,0),'Gökçeada':(40.2,25.9,1),'Limni':(39.9,25.2,0),'Meis':(36.143,29.583,0),'Kaş':(36.198,29.64,1),'Hopa':(41.4,41.42,1),'Batum':(41.64,41.62,0),'Marmara ortası':(40.7,28.2,1),'Boğaz':(41.12,29.08,1),'Van Gölü':(38.6,42.9,1),'Girne':(35.34,33.32,0),'İstanköy':(36.89,27.29,0),'Bodrum':(37.03,27.43,1),'Atina':(*ATN,0),'Berlin':(*BER,0),'Açık deniz':(35.9,30.5,0),'Ege 4 mil':(40.11,25.58,1),'Ege 9 mil':(40.11,25.46,0),'Akdeniz 10 mil':(36.6,31.35,1),'Akdeniz 15 mil':(36.5,31.35,0),'Karadeniz 10 mil':(42.26,34.95,1),'Karadeniz 15 mil':(42.35,34.95,0),'Saros içi':(40.6,26.6,1),'İzmir Körfezi':(38.45,26.85,1),'Gökova':(37.0,28.0,1),'Edremit Körfezi':(39.5,26.7,1)};x={n:int(E("([a,o])=>__bh.bhTR(a,o)",[v[0],v[1]])) for n,v in Y.items()};k={n:v for n,v in x.items() if v!=Y[n][2]};chk(not k,f'Türkiye suları doğru ayrılıyor {k}')
    P.click('nav.tabs [data-t=fish]');P.wait_for_selector('#fs',state='attached');L=lambda:E("[document.querySelector('.fpH').innerText,document.querySelector('.fpA').innerText.trim(),[...document.querySelectorAll('.fpO')].map(o=>o.innerText.trim())]");ac_=lambda q='#tab-fish .fpB':(P.click(q),W(250));kap=lambda:(P.keyboard.press('Escape'),W(100));N0=sum(not c.get('tr') for c in KA)
    kt=lambda n:E("n=>{__bh.S.fsel=n;__bh.showTab('fish');return document.querySelector('#tab-fish').innerText}",n)
    # Türkiye
    yer(P,36.858,30.62);kt('Levrek');ac_();l=L();chk((l[0],l[1],len(l[2]))==('Türkiye suları','Tüm dünyayı göster',142-N0),f'Türkiye: {l[:2]} {len(l[2])}');P.screenshot(path=EK+'/liste_tr.png');chk('Köpekbalığı - Boğa' not in l[2] and 'Trakonya' in l[2],'yabancı türler yok')
    P.click('.fpA');W(250);l=L();chk((l[0],l[1],len(l[2]))==('Tüm dünya','Yalnız Türkiye suları',142),f'{l[:2]} {len(l[2])}');P.screenshot(path=EK+'/liste_dunya.png');P.click('.fpA');W(200);chk(len(L()[2])==142-N0,'geri dönüyor');P.focus('.fpL');P.keyboard.press('Tab');chk(E("document.activeElement.className")=='fpA','klavyeyle düğmeye geçiliyor');E("__bh.bhStep()");W(100);chk(not P.query_selector('#fpv') and E("__bh.S.tab")=='fish','geri tuşu kapatıyor')
    kt('Köpekbalığı - Boğa');chk(P.input_value('#fs')=='Köpekbalığı - Boğa','listede olmayan seçili tür kutuda duruyor');ac_();chk(L()[0]=='Tüm dünya' and P.query_selector('.fpO[aria-selected=true]'),'seçili tür listede görünsün diye tüm dünya açık');kap()
    chk('En küçük' in kt('Levrek') or 'cm' in kt('Levrek'),'Türkiye sınırı kartta');chk('Koruma altında' in kt('Orfoz') and 'Boy sınırı yok' in kt('Sarpa')+kt('Mandagöz mercan')+kt('Hani'),'yasak ve "Boy sınırı yok" duruyor');chk('Yasal sınırlar Türkiye’deki' in kt('Levrek'),'alt yazı')
    ara=lambda q:(P.fill('#fq',''),P.click('#fq'),P.keyboard.type(q),W(350),E("[...document.querySelectorAll('#fsug button')].map(b=>[b.dataset.ac,(b.querySelector('small')||{}).innerText||''])"))[-1]
    kt('Levrek');r=dict(ara('köpekbalığı'));y={c['ad'] for c in KA if not c.get('tr') and c.get('yasakTR')};chk({n for n,v in r.items() if v=='Türkiye’de avı yasak'}==y&set(r) and len(y&set(r))>=5,f'aramada yabancı yasak türlerde "Türkiye’de avı yasak" {[n for n,v in r.items() if v]}');P.locator('#fsug button:has(small)').first.scroll_into_view_if_needed();P.screenshot(path=EK+'/ara_yasak.png')
    # başka ülke
    yer(P,*ATN);t=kt('Levrek');chk('Bu ülkenin kuralını resmî kaynaktan kontrol et' in t and 'Yasal sınırlar Türkiye' not in t and 'cm' not in t.split('Yasal durum')[1].split('\n\n')[0],'başka ülkede Türkiye sınırı yok');P.screenshot(path=EK+'/kart_yabanci.png',full_page=True);ac_();l=L();chk(l[0]=='Tüm dünya' and len(l[2])==142,'başka ülkede tüm dünya açık');kap();r=dict(ara('köpekbalığı'));chk(not any(r.values()),'başka ülkede "Türkiye’de avı yasak" yazmıyor')
    k=[]
    for n in E("__bh.FISH"):
        t=kt(n);K_=t.split('Yasal durum')[0]+(t.split('kontrol et')[1].split('Dönem bilgileri')[0] if 'kontrol et' in t else 'YOK')
        if re.search(r'Koruma alt|tamamen yasak|tebliğ|yasak dönem|Boy sınırı|boy sınırı|e-BCD|\bgünde (en fazla )?\d|Türkiye’de|YOK',K_):k.append((n,re.search(r'.{0,40}(Koruma alt|tamamen yasak|tebliğ|yasak dönem|Boy sınırı|boy sınırı|e-BCD|\bgünde (en fazla )?\d|Türkiye’de|YOK).{0,30}',K_)[0]))
    chk(not k,f'142 kartın hiçbirinde Türkiye kuralı kalmıyor {k[:8]}');z=E("Object.entries(__bh.INFO).flatMap(([n,I])=>I.slice(1).filter(t=>__bh.LAWX.test(t)).map(t=>[n,t,__bh.noLaw(t),__bh.noLaw((__bh.U.lang='en',__bh.TV(t)))])).map(x=>(__bh.U.lang='tr',x))");open(EK+'/yasa.txt','w').write('\n'.join(' | '.join(q) for q in z))
    # Av ekle uyarısı ve paylaşım engeli avın yerine bakar
    cb=lambda f,n,la=None,lo=None:E("c=>__bh.cmBlock(c)",{'id':'1','fish':f,'len':n,'date':'2026-12-30','time':'10:00',**({'lat':la,'lon':lo} if la else {})})
    chk(cb('Orfoz',60,36.858,30.62) and cb('Levrek',10,36.858,30.62) and not cb('Levrek',60,36.858,30.62),'Türkiye avında engel çalışıyor (eski kayıtlarda da, yer yeter)');chk(not cb('Orfoz',60,*ATN) and not cb('Levrek',10,*ATN),'başka ülkedeki avda engel yok');yer(P,36.858,30.62);chk(bool(cb('Orfoz',60)) and not cb('Orfoz',60,*BER),'konumsuz av: kullanıcının ülkesi');yer(P,*BER);chk(not cb('Orfoz',60) and bool(cb('Orfoz',60,36.858,30.62)),'yurt dışından bakınca Türkiye avı yine engelli')
    def ekle(la,lo,sp='Levrek'):E("([la,lo,sp])=>{__bh.S.lfPt={lat:la,lon:lo,src:'map',sp};__bh.S.lfLive=0;__bh.S.lfOpen=true;__bh.showTab('log')}",[la,lo,sp]);P.wait_for_selector('#llen');P.fill('#llen','10');W(150);return P.inner_text('#lf')
    chk('yasal en küçük boy' in ekle(36.858,30.62),'Türkiye: boy uyarısı çıkıyor');chk('yasal en küçük boy' not in ekle(*ATN),'Yunanistan: boy uyarısı yok');a,c_=ekle(36.858,30.62,'Orfoz'),ekle(*ATN,'Orfoz');chk(re.search('yasak',a) and not re.search('yasak',c_),'yasak tür uyarısı yalnız Türkiye\'de')
    ac_('#lf .fpB');l=L();chk(l[0]=='Tüm dünya' and l[2][-1].startswith('Diğer') or 'Diğer' in ' '.join(l[2]),'Av ekle listesi de ülkeye göre');P.screenshot(path=EK+'/liste_av.png');kap();chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
    # konum yokken telefonun bölge ayarı; bölge de yoksa Türkiye sayılmaz
    for dl,tz,bek in(('tr-TR','Europe/Istanbul',True),('de-DE','Europe/Berlin',False),('en-US','Europe/Istanbul',False),('tr','Europe/Istanbul',True),('en','Europe/London',False)):
        cx=b.new_context(locale=dl,timezone_id=tz,service_workers='block');g=cx.new_page();g.route(re.compile(r'^https?://(?!127\.0\.0\.1)'),yol);g.add_init_script("localStorage.setItem('bit_onb','1');localStorage.setItem('bit_accq','1');localStorage.setItem('bit_set',JSON.stringify({age:'adult',lang:'tr'}))");g.goto(URL);g.wait_for_function("window.__bh");g.wait_for_timeout(300);r=g.evaluate("[__bh.S.src,__bh.bhTR(),!!__bh.LM('Orfoz')]");chk(r==['default',bek,bek],f'konum yok, {dl} {tz}: {r}');cx.close()
    P=ac(b,dil='en');yer(P,*ATN);P.click('nav.tabs [data-t=fish]');P.wait_for_selector('#fs',state='attached');t=P.evaluate("()=>{__bh.S.fsel='Köpekbalığı - Mako (Sivriburun)';__bh.showTab('fish');return document.querySelector('#tab-fish').innerText}");chk("Check this country's rules" in t and 'Türkiye' not in t and 'Turkey' not in t and 'banned in many countries' in t,'EN: başka ülkede kart');P.click('#tab-fish .fpB');P.wait_for_timeout(200);chk(P.inner_text('.fpH')=='Worldwide' and P.inner_text('.fpA').strip()=='Turkish waters only','EN liste');P.context.close()
def surum(b):
    for a,b_ in((os.path.join(os.path.dirname(_g),'..','deneme/index.html'),'98'),(os.path.join(os.path.dirname(_g),'..','deneme/sw.js'),'98')):chk(int((re.search(r'BH_V=(\d+)',open(a,encoding='utf8').read()) or re.search(r'bit-deneme-v(\d+)',open(a,encoding='utf8').read()))[1])>=98,os.path.basename(a)+' sürümü')
B={'form':form,'sohbet':sohbet,'haber':haber,'zehir':zehir,'foto':foto,'izin':izin,'kart':kart,'eski':eski,'ulke':ulke,'surum':surum}
exec(_t97[_t97.index('if len(sys.argv)<2:'):])
