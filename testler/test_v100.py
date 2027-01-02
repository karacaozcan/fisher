# v100: 70 yeni kart, Çapar, kısa ülke listesi, boş ülkede Tüm dünya, ileri saat, bildirimden sohbet, mesajlarda gün ve ad, günlükte rapor, ek şartlar: python3 testler/test_v100.py [bölüm…]
# Sahte sunucu ve yardımcılar test_v97'den alınır. Kart verisi ve "kart" aramaları: test_v98.py kart; ülke filtresinin gerisi: test_v99.py.
import os, sys
_v100=os.path.abspath(__file__);__file__=os.path.join(os.path.dirname(_v100),'test_v97.py');os.environ.setdefault('EK','/tmp/v100')
_t97=open(__file__,encoding='utf8').read();exec(_t97[:_t97.index('def kes(b):')]);_f=__file__=_v100
import datetime as dt, urllib.parse
TRH=re.compile('[ğışİŞĞ]');G=dict(bit_lastgps={'lat':36.88,'lon':30.7})
AY=['Ocak','Şubat','Mart','Nisan','Mayıs','Haziran','Temmuz','Ağustos','Eylül','Ekim','Kasım','Aralık'];tarih=lambda d:f'{d.day} {AY[d.month-1]} {d.year}';iso=lambda d:d.strftime('%Y-%m-%d')
# hava sunucusu: istenen alanlar ve günler için bilinen değerler
HV={'pressure_msl':1012,'wind_speed_10m':12,'wind_direction_10m':200,'temperature_2m':15,'cloud_cover':63,'precipitation':0,'wind_gusts_10m':20,'wave_height':.7,'wave_direction':215,'sea_surface_temperature':17,'ocean_current_direction':88}
def hava(P,sea=True,DUR=None):
    LOG=[]
    def f(r):
        u=urllib.parse.urlparse(r.request.url);q={k:v[0] for k,v in urllib.parse.parse_qs(u.query).items()};LOG.append((u.netloc,q))
        if DUR and DUR.get('kes'):return r.abort()
        h={'access-control-allow-origin':'*'}
        if 'flood' in u.netloc:return r.fulfill(json=[{'daily':{'time':[q.get('start_date','2027-01-01')],'river_discharge':[None if i==0 else 3.5*i]}} for i in range(9)],headers=h)
        bug=dt.date.today();a=dt.date.fromisoformat(q['start_date']) if 'start_date' in q else bug-dt.timedelta(int(q.get('past_days',1)));z=dt.date.fromisoformat(q['end_date']) if 'end_date' in q else bug+dt.timedelta(int(q.get('forecast_days',7)))
        T=[f'{iso(a+dt.timedelta(i))}T{s:02}:00' for i in range((z-a).days+1) for s in range(24)];sn=iso(z)
        den='marine' in u.netloc and not sea;H={k:[None if den else (1.5 if t.startswith(sn) else .5) if k=='ocean_current_velocity' else HV.get(k) for t in T] for k in q.get('hourly','').split(',')}
        r.fulfill(json={'latitude':float(q['latitude'].split(',')[0]),'longitude':30.7,'utc_offset_seconds':0,'timezone':'GMT','elevation':5,'hourly':{'time':T,**H},'daily':{'time':[]}},headers=h)
    P.route(re.compile(r'open-meteo\.com'),f);return LOG
def kart(b):
    Y=json.load(open(os.path.join(os.path.dirname(_v100),'..','notlar','yeni-kartlar.json'),encoding='utf8'));YN=Y['kartlar'][88:];chk(len(YN)==70,'70 yeni kart');SU={'tuzlu':('Tuzlu su','Saltwater'),'tatli':('Tatlı su','Freshwater'),'ikisi':('Tuzlu ve tatlı su','Salt and freshwater')}
    kirmizi={'Tiryaki','Kanal yayını','Mavi yayın','Yassıbaş'};sari={'Bonefish','Crevalle tralı','Kral uskumru','İspanyol uskumrusu','Kızıl snapper','Gri snapper','Dev tral (GT)','Mavi yüzgeçli tral','Mangrov snapperi','Orfoz - Dev (Hint-Pasifik)','Orfoz - Dev (Goliath)'}
    for dil,th in(('tr','acik'),('en','gece')):
        en=dil=='en';kur();P=ac(b,w=360,h=740,dil=dil,th=th,**G);E=P.evaluate;P.click('nav.tabs [data-t=fish]');P.wait_for_selector('#fs',state='attached');k=[];uy={}
        for c in YN:
            r=E("""async n=>{__bh.S.fsel=n;__bh.showTab('fish');const t=document.querySelector('#tab-fish'),q=()=>t.querySelector('#fimg');for(let j=0;j<600&&!(q()&&q().naturalWidth);j++)await new Promise(r=>setTimeout(r,20));const i=q(),h=t.querySelector('.pzH');
              return [__bh.FIMG_F[n],i?i.naturalWidth:0,t.querySelector('.fwt').innerText,h?h.innerText.replace(/[▾▴\\n]/g,' ').trim():'',document.documentElement.scrollWidth<=innerWidth,t.innerText]}""",c['ad']);uy[c['ad']]=r[3]
            if c['img'] not in r[0] or r[1]<600 or not r[4] or 'undefined' in r[5] or c['latince'] not in r[5] or r[2]!=SU[c['su']][en] or (c['en'] if en else c['ad']) not in r[5]:k.append((c['ad'],r[:5]))
            if en and TRH.search(r[5].replace('Türkiye','').replace(c['ad'],'')):k.append((c['ad'],TRH.findall(r[5]),re.findall(r'\S*[ğışİŞĞ]\S*',r[5])[:4]))
        chk(not k,f'{dil}: 70 kartın resmi, su etiketi ve adı doğru {k[:3]}')
        if not en:
            uy['Orfoz - Dev (Goliath)']=E("()=>{__bh.S.fsel='Orfoz - Dev (Goliath)';__bh.showTab('fish');return (document.querySelector('.pzH')||{}).innerText||''}")
            a={n for n,u in uy.items() if 'Dikenleri zehirli' in u and 'olabilir' not in u};s_={n for n,u in uy.items() if 'Tropik sularda zehirleyebilir' in u};chk(a==kirmizi,f'kırmızı uyarılar {a^kirmizi}');chk(s_==sari,f'sarı uyarılar {s_^sari}');chk('Dikenleri zehirli olabilir' in uy['Kraliçe balığı'] and {n for n,u in uy.items() if u}==kirmizi|sari|{'Kraliçe balığı'},'öteki kartlarda uyarı yok')
        for n in('Tiryaki','Bonefish','Çivisiz kalkan','Kraliçe balığı'):
            E("n=>{__bh.S.fsel=n;__bh.showTab('fish');const h=document.querySelector('.pzH');if(h)h.click()}",n);P.wait_for_timeout(250);P.screenshot(path=f'{EK}/kart_{n.split()[0]}_{dil}.png',full_page=True)
        if en:P.context.close();continue
        # eski adlar eski kartı seçiyor
        for q,n in(('levrek','Levrek'),('mezgit','Mezgit'),('uskumru','Uskumru'),('pisi','Pisi'),('perch','Perch'),('yayın','Yayın'),('göl alabalığı','Göl alabalığı'),('morina','Morina'),('halibut','Halibut'),('sarıkuyruk','Kuzu balığı'),('kob',''),('dev orfoz','')):x=E("q=>__bh.acFull(__bh.FISH,__bh.ALIAS,q)",q);chk(x==n,f'"{q}" → {x!r}')
        TR6=('Benekli levrek','Çivisiz kalkan','Karpuzcuk','Zebra sargoz','Tombik','Tiryaki');E("()=>{const S=__bh.S;S.lat=36.858;S.lon=30.62;S.src='map';__bh.S.fsel='Levrek';__bh.showTab('fish')}");P.click('#tab-fish .fpB');P.wait_for_selector('.fpO');P.wait_for_timeout(200);x=E("[...document.querySelectorAll('.fpO')].map(o=>o.innerText.trim())");P.keyboard.press('Escape');chk(all(n in x for n in TR6) and len(set(x)&{c['ad'] for c in YN})==6 and len(x)==129,f'Türkiye listesine giren altı kart {len(x)}')
        x=E("""()=>{const B=__bh.cmBlock,a=(o)=>{const r=B(Object.assign({fish:'Çivisiz kalkan',len:'50',date:'10 Ocak 2026',time:'10:00',lat:36.85,lon:30.6},o));return !!r};return [a({len:'44'}),a({len:'45'}),a({date:'1 Mayıs 2026'}),a({date:'16 Haziran 2026'}),a({len:'44',date:'1 Mayıs 2026',lat:43.2,lon:-3.8})]}""");chk(x==[True,False,True,False,False],f'Çivisiz kalkan: 44 cm ve 15 Nisan-15 Haziran engelli, yurt dışında engel yok {x}')
        t=E("()=>{__bh.S.fsel='Çivisiz kalkan';__bh.showTab('fish');return document.querySelector('#tab-fish').innerText}");chk('45 cm' in t and '1 adet' in t and 'Kalkan sınırı' in t,'kartta sınır yazıyor')
        # eski kayıtlar
        E("()=>{localStorage.setItem('bit_catches',JSON.stringify(['Levrek','Lokum','Kuzu balığı','Mezgit'].map((f,i)=>({id:'e'+i,fish:f,len:'50',date:'1 Aralık 2026',time:'06:00',cx:{}}))))}");chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.reload();P.wait_for_function('window.__bh');P.wait_for_timeout(600);chkB(P,lambda:E("__bh.S.catches.map(c=>c.fish)")==['Levrek','Lokum - Gümüş','Kuzu balığı','Mezgit'],'eski avların balığı değişmiyor');P.context.close()
def disiplin(b):
    for dil in('tr','en'):
        en=dil=='en';kur();D['posts/p1']['cx']['ds']='Çapar';D['posts/p2']['cx']['ds']='Sabiki';D['posts/p2']['cx']['gr']='Shimano Aerlex 4,20 m';D['posts/p3']['cx']['ds']='Trolling';D['posts/p3']['bait']='Çapari'
        P=ac(b,w=360,h=740,dil=dil,bit_catches=[{'id':'a1','fish':'Levrek','len':'50','w':'','bait':'Karides','dis':'capar','g':{'rod':'Shimano Aerlex 4,20 m'},'date':'1 Ocak 2027','time':'06:00','lat':36.85,'lon':30.6,'cx':{'p':1012},'score':50}],**G);E=P.evaluate;W=P.wait_for_timeout;P.wait_for_function('__bh.KSF.on')
        x=E("__bh.ONB_M.map(o=>__bh.T(o[1]))");chk(len(x)==12 and x.index('Sabiki rig' if en else 'Çapari')==x.index('Jig')+1,f'listede Jig’den sonra {x}')
        P.click('nav.tabs [data-t=add]');P.wait_for_selector('#llen');t=E("[...document.querySelectorAll('#tab-log select option,#lf option')].map(o=>o.textContent)");chk(('Sabiki' if en else 'Çapari') in t,'Av ekle listesinde')
        rp=lambda i:(E("i=>__bh.cmReport(__bh.CM.find(p=>p.id===i))",i),W(250),P.inner_text('#cmRp'),E("__bh.bhStep()"),W(150))[2]
        P.click('nav.tabs [data-t=comm]');P.wait_for_selector('[data-kp="f:p1"]');W(300);a,c,d=rp('p1'),rp('p2'),rp('p3');chk(('Sabiki' in a and 'Çapar' not in a and 'Sabiki' in c) if en else ('Çapar' in a and 'Çapar' in c and 'Sabiki' not in c),'raporda okuyanın dilinde, eski İngilizce kayıt da');chk(('Trolling' if en else 'Sırtı avı') in d and ('Sabiki rig' if en else 'Çapari') in d,f'öteki disiplin ve "Çapari" yemi bozulmadı')
        chk('4.20 m' in c if en else '4,20 m' in c,'ekipman boyu '+('4.20 m' if en else '4,20 m'));x=E("()=>__bh.cxPub(__bh.S.catches[0],'tam','')");chk(x.get('ds')=='Çapari',f'gönderiye Türkçe asıl adı yazılıyor {x.get("ds")}');chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
LI="[...document.querySelectorAll('#kpB [data-kp]')].map(s=>s.dataset.kp.slice(2)).sort()"
ULF="JSON.parse(localStorage.getItem('bit_ulf'))";TIK="[...document.querySelectorAll('#ulS [aria-checked=true]')].map(b=>b.dataset.ul)"
def veri(**k):
    kur()
    for x in [x for x in D if x.startswith(('posts/','fposts/'))]:del D[x]
    for i,c in k.items():D['posts/'+i]=P_('me' if i.startswith('ben') else 'cemaydin',s=len(D)%9+1,cc=c)
def kesf(P):P.wait_for_function('__bh.KSF.on');P.click('nav.tabs [data-t=comm]');P.wait_for_selector('#kpB')
def bek(P,L,m,sn=15):chkB(P,lambda:P.evaluate("__bh.KSF.loaded") and P.evaluate(LI)==sorted(L),m,sn);(None if P.evaluate(LI)==sorted(L) else print('   gelen',P.evaluate(LI)))
def sec(P,*K):
    P.click('#kpUl');P.wait_for_selector('#ulS')
    for k in K:P.click(f'#ulS [data-ul="{k}"]')
    P.click('#ulG');P.wait_for_function("!document.querySelector('#ulS')")
UY=lambda P:P.evaluate("(document.querySelector('.kuM')||{}).innerText||''");TEK='Bu ülkeden henüz paylaşım yok, tüm dünya gösteriliyor.';COK='Seçtiğin ülkelerden henüz paylaşım yok, tüm dünya gösteriliyor.'
def ulke(b):
    # kendi ülkesinde yalnız kendi gönderisi var: Tüm dünya
    veri(ben='TR',fr1='FR',de1='DE');P=ac(b,w=360,h=740,**G);E=P.evaluate;W=P.wait_for_timeout;kesf(P);bek(P,['ben','fr1','de1'],'kendi ülkesinde başkasının gönderisi yok: Tüm dünya, kendi gönderisi sayılmıyor ama görünüyor');chkB(P,lambda:UY(P)==TEK,'uyarı satırı');chk(E(ULF)=={'a':1},'Tüm dünya kendiliğinden seçili')
    W(500) # rapor düğmesi yeni yerine 0,2 sn'de kayıyor
    r=E("(()=>{const q=s=>document.querySelector(s).getBoundingClientRect(),a=q('.kuM span'),b=q('#kpTp .kpHd'),c=document.querySelector('.kpRp')?q('.kpRp'):null;return [a.left>=0,a.right<=innerWidth,a.top>=b.bottom,!c||c.top>=a.bottom]})()");chk(E("document.querySelector('.kuM span').getBoundingClientRect().height")<30,'360 px ekranda tek satır');chk(all(r),f'satır ekranda, rapor düğmesiyle çakışmıyor {r}');P.screenshot(path=EK+'/ulke_uyari.png')
    P.click('#kpUl');P.wait_for_selector('#ulS');W(300);chk(E(TIK)==['*'],'pencerede Tüm dünya işaretli');P.screenshot(path=EK+'/ulke_pencere.png');P.click('#ulS .shX');W(200);chk(UY(P)==TEK,'pencere kapanınca satır duruyor');sec(P,'FR');bek(P,['ben','fr1'],'yalnız Fransa');chk(UY(P)=='','filtre değişince satır kalkıyor')
    sec(P,'FR','ES');bek(P,['ben','fr1','de1'],'İspanya boş: yine Tüm dünya');chkB(P,lambda:UY(P)==TEK,'satır yeniden');P.reload();P.wait_for_function('window.__bh');kesf(P);bek(P,['ben','fr1','de1'],'yeniden açılınca Tüm dünya sürüyor');W(500);chk(UY(P)=='','ama satır yok')
    del D['posts/fr1'];sec(P,'FR','ES');chkB(P,lambda:UY(P)==COK,'iki ülke de boş: çoğul satır');bek(P,['ben','de1'],'Tüm dünya');chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
    # listeden kalkmış ülke
    veri(tr1='TR',de1='DE',fr1='FR');P=ac(b,bit_ulf={'c':['DE']},**G);kesf(P);bek(P,['tr1'],'listede olmayan ülke (Almanya) seçiliymiş: kendi ülkesi');P.click('#kpUl');P.wait_for_selector('#ulS');chk(P.evaluate(TIK)==['TR'],'pencerede kendi ülkesi');P.context.close()
    P=ac(b,bit_ulf={'c':['DE','FR']},**G);kesf(P);bek(P,['fr1'],'biri geçerliyse o kalıyor');P.context.close()
    # ülkesi listede olmayan kişi, İngilizce
    veri(tr1='TR',de1='DE',us1='US');P=ac(b,w=360,h=740,dil='en',th='gece',bit_lastgps={'lat':52.5,'lon':13.4});kesf(P);bek(P,['de1'],'Almanya’daki kişi kendi ülkesini görüyor');P.click('#kpUl');P.wait_for_selector('#ulS');P.wait_for_timeout(300);x=P.evaluate("[...document.querySelectorAll('#ulS [data-ul]')].map(b=>b.innerText.replace(/\\n+/g,'|'))");chk(x[0].startswith('Germany') and 'Your country' in x[0] and sorted(q.split('|')[0] for q in x[2:])==['France','Spain','Türkiye'],f'kendi ülkesi üstte, liste kısa {x}');P.screenshot(path=EK+'/ulke_en.png')
    P.click('#ulS .shX');sec(P,'*','ES');bek(P,['tr1','de1','us1'],'boş ülke');chkB(P,lambda:UY(P)=='No posts from this country yet, showing the whole world.','İngilizce satır');P.screenshot(path=EK+'/ulke_uyari_en.png');sec(P,'ES','FR');chkB(P,lambda:UY(P)=='No posts from the selected countries yet, showing the whole world.','İngilizce çoğul');P.context.close()
def cevrimdisi(b):
    # sunucuya sorulamıyorsa seçim değişmez
    veri(tr1='TR');P=ac(b,**G);E=P.evaluate;kesf(P);bek(P,['tr1'],'Türkiye');P.click('#kpUl');P.wait_for_selector('#ulS');P.click('#ulS [data-ul=TR]');P.click('#ulS [data-ul=FR]');E("window.__kes=1");P.click('#ulG');P.wait_for_timeout(2500);chk(E(ULF)=={'c':['FR']} and UY(P)=='','internet yokken seçim Fransa kalıyor, satır yok')
    E("window.__kes=0");chkB(P,lambda:E(ULF)=={'a':1} and UY(P)==TEK,'bağlanınca Tüm dünya',20);bek(P,['tr1'],'gönderiler geliyor')
    # yanıt önbellekten boş geldi ama sunucuda var
    sec(P,'TR');bek(P,['tr1'],'Türkiye');D['posts/fr9']=P_('cemaydin',cc='FR');sec(P,'TR','FR');bek(P,['fr9'],'Fransa dolu: seçim kalıyor');chk(E(ULF)=={'c':['FR']} and UY(P)=='','satır yok');D['prefs/me']={'blk':['cemaydin'],'ts':N()};chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
def saat(b):
    bz=dt.datetime.now().replace(hour=14,minute=0,second=0,microsecond=0)
    for dil,th in(('tr','acik'),('en','gece')):
        kur();P=ac(b,w=360,h=740,dil=dil,th=th,**G);E=P.evaluate;W=P.wait_for_timeout;P.clock.set_fixed_time(bz);P.click('nav.tabs [data-t=add]');P.wait_for_selector('#llen')
        def kur_(t,day=''):E("([t,d])=>{const g=__bh.S.log;g.sp='Levrek';g.len='50';g.time=t;g.timeSet=true;g.day=d;g.d0='';__bh.showTab('log')}",[t,day]);W(120)
        uy=lambda:P.inner_text('#ltW').strip();dr=lambda:P.get_attribute('#lf [type=submit]','aria-disabled')=='true';Y='Bu saat henüz gelmedi.' if dil=='tr' else 'This time hasn’t come yet.';n=lambda:E("__bh.S.catches.length")
        kur_('14:00');chk(uy()=='' and not dr(),'şu an: serbest');kur_('14:02');chk(not dr(),'2 dakika ilerisi engel değil');kur_('14:03');chk(uy()==Y and dr(),f'3 dakika ilerisi: {uy()!r}');kur_('23:16');chk(uy()==Y and dr(),'23:16 engelli')
        E("document.querySelector('#ltW').scrollIntoView({block:'center'})");W(150);c=E("(()=>{const a=getComputedStyle(document.querySelector('#lt')).borderTopColor,b=getComputedStyle(document.querySelector('#ltW .msT')).color,r=document.querySelector('#ltW').getBoundingClientRect(),q=document.querySelector('#lt').getBoundingClientRect();return [a,b,r.top>=q.bottom,r.right<=innerWidth]})()");chk(c[0]==c[1] and c[2] and c[3],f'kırmızı çerçeve ve yazı, kutunun altında {c}');P.screenshot(path=f'{EK}/saat_{dil}.png')
        o=n();E("document.querySelector('#lf').requestSubmit()");W(500);chk(n()==o and bool(P.query_selector('#llen')) and P.input_value('#llen')=='50','Kaydet çalışmıyor, form silinmiyor')
        kur_('23:16',iso(bz-dt.timedelta(1)));chk(uy()=='' and not dr(),'dün: her saat serbest');kur_('23:59',iso(bz-dt.timedelta(40)));chk(not dr(),'eski gün serbest');kur_('14:05');chk(dr(),'5 dakika ileride engelli');P.clock.set_fixed_time(bz+dt.timedelta(minutes=5));E("__bh.S.lfChk()");chk(uy()=='' and not dr(),'saat gelince uyarı kalkıyor')
        # saat seçiciden
        P.clock.set_fixed_time(bz);kur_('13:00');P.click('#lt');W(300);P.screenshot(path=f'{EK}/saat_secici_{dil}.png');E("__bh.bhStep()");chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
    # gece yarısı: 23:50'de açılan form 00:05'te kaydediliyor
    kur();P=ac(b,**G);E=P.evaluate;W=P.wait_for_timeout;g=bz.replace(hour=23,minute=50);P.clock.set_fixed_time(g);P.click('nav.tabs [data-t=add]');P.wait_for_selector('#llen');E("()=>{const g=__bh.S.log;g.sp='Mezgit';g.len='40';g.time='23:45';g.timeSet=true;g.noloc=true;__bh.showTab('log')}");P.clock.set_fixed_time(g+dt.timedelta(minutes=15));E("__bh.S.lfChk()");chk(P.inner_text('#ltW')=='','gece yarısı geçince uyarı çıkmıyor');E("document.querySelector('#lf').requestSubmit()");P.wait_for_selector('#bhYes');P.click('#bhYes');chkB(P,lambda:E("__bh.S.catches.length")==1,'kaydediliyor');x=E("__bh.S.catches.map(c=>[c.date,c.time])[0]");chk(x==[tarih(g),'23:45'],f'av ekranda yazan güne yazılıyor {x}');chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
def bildirim(b):
    kur();D['stories/sme']={'uid':'me','u':'me','ts':N()-36e5,'ex':N()+7e7,'fr':False,'rd':['me'],'ph':F('dik'),'fo':[]};P=ac(b,**G);E=P.evaluate;W=P.wait_for_timeout;P.wait_for_function('__bh.FR.on')
    AC="()=>({chat:!!document.querySelector('#chv')&&!document.querySelector('#chv').hidden,list:!!document.querySelector('#msgv')&&!document.querySelector('#msgv').hidden})";kapat=lambda:[(E("__bh.bhStep()"),W(120)) for _ in range(2)]
    E("()=>{__bh.FR.on=false;window.bhGo('msg:mertkaya')}");W(1500);x=E(AC);chk(not x['chat'] and not x['list'],f'hesap bağlanana kadar bekliyor {x}');E("__bh.FR.on=true");chkB(P,lambda:E(AC)['chat'],'bağlanınca doğrudan sohbet',3);chk('mertkaya' in P.inner_text('#chv'),'doğru kişi');kapat()
    E("window.bhGo('msg:mertkaya')");W(150);chk(E(AC)['chat'],'bağlıyken hemen');kapat()
    E("()=>{__bh.FR.on=false;Object.defineProperty(navigator,'onLine',{get:()=>window.__on!==false,configurable:true});window.__on=false;window.bhGo('msg:mertkaya')}");W(200);x=E(AC);chk(x['list'] and not x['chat'],f'internet yoksa liste {x}');E("()=>{window.__on=true;__bh.FR.on=true}");kapat()
    E("()=>{__bh.FR.on=false;window.bhGo('msg:mertkaya');window.bhGo('msg:denizakin')}");W(500);E("__bh.FR.on=true");chkB(P,lambda:'denizakin' in P.inner_text('#chv') and 'mertkaya' not in P.inner_text('#chv'),'ikinci bildirim birincinin yerini alıyor');kapat()
    for g in('fr','fol','st','hb'):
        h="[...document.body.children].filter(e=>e.offsetParent!==null||getComputedStyle(e).position==='fixed').map(e=>e.id+(e.hidden?'-':'')).join()+__bh.S.tab";o=E(h);E("g=>{__bh.FR.on=false;window.bhGo(g)}",g);W(500);chk(E(h)==o,f'{g}: bekliyor');E("__bh.FR.on=true");chkB(P,lambda:E(h)!=o,f'{g}: bağlanınca açılıyor',6);W(200);P.screenshot(path=f'{EK}/git_{g}.png');E("()=>{const v=document.querySelector('#stv,#stV');}");[(E("__bh.bhStep()"),W(150)) for _ in range(3)];E("__bh.showTab('today')");W(150)
    E("()=>{Object.defineProperty(__bh.FR,'on',{get:()=>false,set(){}});__t0=performance.now();window.bhGo('msg:mertkaya')}");chkB(P,lambda:E(AC)['list'],'10 sn bağlanamazsa liste',13);x=E("performance.now()-__t0");chk(x>9000,f'{x/1000:.1f} sn bekledi');chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
def mesaj(b):
    for dil,th in(('tr','acik'),('en','gece')):
        en=dil=='en';bz=dt.datetime(2027,1,20,15,0);ms=lambda *a:int(dt.datetime(*a).timestamp()*1000);kur();D['pub/ay'].pop('uname',None);D['posts/p1'].update(ph='',ts=ms(2027,1,19,9));D['posts/p2']['ts']=ms(2027,1,19,9)
        m=lambda i,f,t,x,ts,**k:D.update({f'msgs/{i}':{'f':f,'t':t,'p':'_'.join(sorted((f,t))),'x':x,'ts':ts,**k}})
        m('a1','mertkaya','me','Geçen yıl yazdım',ms(2026,3,5,11));m('a2','me','mertkaya','Aralıkta',ms(2026,12,30,20,47));m('a3','mertkaya','me','Aynı gün',ms(2026,12,30,21,0));m('a4','mertkaya','me','Dün',ms(2027,1,19,20,47));m('a5','mertkaya','me','Minekop',ms(2027,1,20,9,5),k='post',pid='p1',pc='posts');m('a6','me','mertkaya','Minekop',ms(2027,1,20,9,6),k='post',pid='p2',pc='posts')
        m('b1','denizakin','me','Selam',ms(2027,1,19,20,47));m('c1','cemaydin','me','İstek',ms(2026,12,30,8,0));m('c2','bf','me','İstek2',ms(2026,3,5,8,0))
        P=ac(b,w=360,h=740,dil=dil,th=th,**G);E=P.evaluate;W=P.wait_for_timeout;P.clock.set_fixed_time(bz);P.wait_for_function('__bh.FR.on');W(900);E("()=>{const r={};for(const u of ['mertkaya','denizakin'])r[u]=Date.now();__bh.store.set('bit_mrd',r);__bh.openMsgs()}");W(400);t=P.inner_text('#msgv');SA=E("[...document.querySelectorAll('#msgv button')].filter(b=>b.dataset.frm).map(b=>[b.querySelector('b').textContent.trim(),(b.lastElementChild||{}).textContent])");DU='Yesterday' if en else 'Dün'
        chk(['mertkaya','09:06'] in SA and ['denizakin',DU] in SA,f'liste: kullanıcı adı, bugün saat, dün {DU} {SA}');chk('Mert Kaya' not in t,'listede asıl ad yok');P.screenshot(path=f'{EK}/mesaj_liste_{dil}.png')
        P.click('#rqGo');W(300);SA=E("[...document.querySelectorAll('[data-rq]')].map(b=>[b.querySelector('b').textContent.trim(),[...b.querySelectorAll('small.mute')].pop().textContent])");chk(sorted(SA)==sorted([['cemaydin','30 Dec' if en else '30 Ara'],['bf','5 Mar 2026']]),f'istekler: tarih, başka yıl {SA}');P.screenshot(path=f'{EK}/mesaj_istek_{dil}.png')
        P.click('[data-rq="cemaydin"]');W(300);t=P.inner_text('#chv');chk(('cemaydin' in t) and ('wants to send you' in t or 'sana mesaj göndermek istiyor' in t) and not (en and TRH.search(t.replace('İstek','').replace('Aydın',''))),'istek ekranı kullanıcı adıyla');P.screenshot(path=f'{EK}/mesaj_istek2_{dil}.png')
        E("__bh.frChat('mertkaya')");chkB(P,lambda:E("document.querySelectorAll('#chv .chPo img').length")==2,'iki gönderi kutusu');W(500);g=E("[...document.querySelectorAll('#chv .chDy')].map(d=>d.textContent)");chk(g==(['5 March 2026','30 December','Yesterday','Today'] if en else ['5 Mart 2026','30 Aralık','Dün','Bugün']),f'sohbette günler bir kez {g}')
        h=E("(()=>{const d=document.querySelector('#chv');return [d.querySelector('b').textContent,(d.querySelector('b+small')||{}).textContent]})()");chk(h==['mertkaya','Mert Kaya'],f'başlık: kullanıcı adı, altında adı {h}')
        x=E("[...document.querySelectorAll('#chv .chPi')].map(i=>[getComputedStyle(i.querySelector('img')).objectFit,getComputedStyle(i).backgroundColor])");chk(x[0]==['contain','rgb(15, 35, 56)'] and x[1][0]=='cover',f'kart çizimi sığıyor, kullanıcı fotoğrafı kırpılıyor {x}');P.screenshot(path=f'{EK}/mesaj_sohbet_{dil}.png')
        for _ in range(3):E("__bh.bhStep()");W(120)
        P.click('nav.tabs [data-t=comm]');P.wait_for_selector('#kpB');W(600);E("__bh.kpSend(__bh.KSF.pub.find(p=>p.id==='p1'))");W(300);x=E("[...document.querySelectorAll('#kpSs [data-to]')].map(b=>{const r=b.parentElement;return [b.dataset.to,r.querySelector('b').textContent,(r.querySelector('b+small')||{}).textContent||'']})");chk(['mertkaya','mertkaya','Mert Kaya'] in x and len(x)==2,f'"Gönder" penceresi {x}');P.screenshot(path=f'{EK}/mesaj_gonder_{dil}.png');chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
    # kullanıcı adı olmayan kişi: her yerde adı, altında tekrar yok
    kur();D['freq/r1'].update(tu='',tn='Deniz Akın');D['pub/denizakin'].pop('uname',None);D['msgs/b1']={'f':'denizakin','t':'me','p':'denizakin_me','x':'Selam','ts':N()-6e4};P=ac(b,**G);E=P.evaluate;P.wait_for_function('__bh.FR.on');P.wait_for_timeout(900);E("__bh.openMsgs()");P.wait_for_timeout(300);chk(E("document.querySelector('[data-frm=denizakin] b').textContent")=='Deniz Akın','kullanıcı adı yoksa listede adı');E("__bh.frChat('denizakin')");P.wait_for_timeout(300);chk(E("(()=>{const b=document.querySelector('#chv b');return [b.textContent,(b.parentElement.querySelector('small')||{}).textContent||'']})()")==['Deniz Akın',''],'sohbet başlığında adı, altı boş');E("()=>{__bh.bhStep();__bh.bhStep();__bh.kpSend(__bh.KSF.pub.find(p=>p.id==='p1'))}");P.wait_for_timeout(300);chk(E("document.querySelector('#kpSs [data-to=denizakin]').parentElement.querySelector('b').textContent")=='Deniz Akın','"Gönder" penceresinde adı');chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
def rapor(b):
    bz=dt.date(2026,12,20);A=lambda i,**k:{'id':i,'fish':'Levrek','len':'50','w':1200,'bait':'Karides','time':'14:42','date':'20 Aralık 2026','lat':36.858,'lon':30.62,'place':'Konyaaltı','score':84,'cond':'Ay geçişi dışında','note':'','cx':{'t':'14:42','p':1012.6,'dp':-1.2,'ws':14,'wd':210,'wh':.6,'sst':18.2,'ta':17,'ph':.3,'hr':14.7,'sr':'08:12','ss':'17:52','sl':'m11:48–12:48','cv':1.2,'cd':90,'cn':1.4,'cc':63,'vd':200},**k}
    L=[A('n1'),A('n2',priv=True,score=49),A('n3',lat=None,lon=None,place='',score=12,cx={'t':'14:42'}),{'id':'n4','fish':'Mezgit','len':'30','bait':'','time':'06:00','date':'1 Ocak 2025','note':''},{'id':'n5','fish':'Kefal','len':'30','bait':'Ekmek','time':'06:00','date':'1 Ocak 2025','lat':36.8,'lon':30.6,'place':'Koy','score':55,'cond':'Basınç 1012 hPa, rüzgâr 12 km/s','note':''}]
    for dil,th in(('tr','acik'),('en','gece'),('tr','gece'),('en','acik')):
        en=dil=='en';kur();P=ac(b,w=360,h=740,dil=dil,th=th,bit_catches=L,**G);E=P.evaluate;W=P.wait_for_timeout;P.click('nav.tabs [data-t=log]');P.wait_for_timeout(500)
        ac_=lambda i:(E("i=>{__bh.S.catchOpen=i;__bh.showTab('log')}",i),W(150));x={}
        for i in('n1','n2','n3','n4','n5'):
            ac_(i);x[i]=E("(()=>{const r=document.querySelector('.lgR');return r&&[r.querySelector('button').dataset.lgr,(r.querySelector('.kpSc b')||{}).textContent||'']})()");t=P.inner_text('#tab-log')
            if 'Puan ' in t or 'Ay geçişi dışında' in t or 'hPa' in t:x[i]='düz satır duruyor'
        chk(x=={'n1':['n1','84'],'n2':['n2','49'],'n3':['n3','12'],'n4':['n4',''],'n5':['n5','55']},f'her kayıtta düğme ve halka; puansızda halka yok; düz satır yok {x}')
        ac_('n1');E("document.querySelector('.lgR').scrollIntoView({block:'center'})");W(300);chk(P.is_visible('[data-lgr=n1]') and E("document.documentElement.scrollWidth<=innerWidth"),'düğme görünür, taşma yok');P.screenshot(path=f'{EK}/rapor_gunluk_{dil}_{th}.png')
        rp=lambda i:(ac_(i),E("i=>document.querySelector('[data-lgr=\"'+i+'\"]').click()",i),W(300),P.inner_text('#cmRp').replace('\xa0',' '),P.screenshot(path=f'{EK}/rapor_{i}_{dil}_{th}.png'),E("__bh.bhStep()"),W(150))[3]
        t=rp('n1');chk('08:12' in t and '17:52' in t and '11:48–12:48' in t and not re.search('63|1[.,]4 |Akıntı|Current|Bulut|Cloud',t.split('\n',3)[-1].replace('36','')),f'saatler tam, ek şartlar görünmüyor');t=rp('n2');chk('08:12' in t and '11:48–12:48' in t,'konumu gizli avda da kendi kaydında saatler var');chk(not (en and TRH.search(t.replace('Konyaaltı',''))),f'İngilizce {re.findall("[^ ]*[ğışİŞĞ][^ ]*",t)[:4]}')
        t=rp('n3');chk(('Konumsuz kaydedildi' in t) if not en else not TRH.search(t),f'konumsuz av {t[:90]!r}');chk('Konum gizli' not in t,'"Konum gizli" yazmıyor');t=rp('n4');chk('undefined' not in t and 'NaN' not in t and 'null' not in t,f'çok eski puansız av açılıyor {t[:90]!r}');ac_('n5');t=E("()=>{document.querySelector('[data-lgr=n5]').click();return document.querySelector('#cmRp').innerText}");E("__bh.bhStep()");chk('1012' in t and 'undefined' not in t,f'eski yazılı şartlar raporda')
        for i,loc in(('n1','tam'),('n2','yok')):
            x=E("([i,l])=>__bh.cxPub(__bh.S.catches.find(c=>c.id===i),l,'')",[i,loc]);chk(not set(x)&{'cv','cd','cn','cc','vd','rd'} and (loc!='yok' or 'sr' not in x and 'ss' not in x and x.get('sl')=='m'),f'{loc}: gönderiye ek şart ve gizli saat yazılmıyor {sorted(x)}')
        chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
def kusur(b):
    # Av raporundaki puan dairesi: açık temada 80 ve üstü yeşil, altı ve koyu tema eskisi gibi
    kur();P=ac(b,w=360,h=740,**G);E=P.evaluate;W=P.wait_for_timeout;P.click('nav.tabs [data-t=comm]');P.wait_for_selector('[data-kp="f:p1"]');YS='rgb(30, 158, 106)'
    R_=lambda th,sc:E("([t,s])=>{__bh.U.th=t;__bh.applyTheme();const p=Object.assign({},__bh.KSF.pub.find(p=>p.id==='p1'),{sc:s});__bh.cmReport(p);const d=document.querySelector('#cmRp .scDot'),c=getComputedStyle(d);return [d.textContent,c.backgroundColor,c.color]}",[th,sc])
    for s in(80,84,100):x=R_('acik',s);chk(x==[str(s),YS,'rgb(255, 255, 255)'],f'açık tema {s}: yeşil {x}')
    R_('acik',84);W(300);P.screenshot(path=EK+'/kusur_rapor.png');x=[R_('acik',s)[1] for s in(79,60,49)];chk(x==['rgb(47, 116, 160)']*2+['rgb(46, 77, 107)'],f'80 altı değişmedi {x}');x=R_('gece',84);chk(x[1]=='rgb(245, 181, 68)',f'koyu tema değişmedi {x}');chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
    # İngilizce yarım çeviriler
    for pro in(1,0):
        kur();D['msgs/c1']={'f':'cemaydin','t':'me','p':'cemaydin_me','x':'Hi','ts':N()-6e4};P=ac(b,w=360,h=740,dil='en',pro=pro,**G);E=P.evaluate;W=P.wait_for_timeout;P.wait_for_function('__bh.FR.on');P.click('nav.tabs [data-t=add]');P.wait_for_selector('#llen');W(300);t=E("[...document.querySelectorAll('#lf .mute')].map(e=>e.innerText).find(t=>/Photo ava|photo is added|eklenir/i.test(t))||''").replace('\n',' ');chk(('The photo is added to your catch and the species is identified automatically · this week 5/5 left' if pro else 'The photo is added to your catch. ') in t and not TRH.search(t) and 'eklenir' not in t,f'Av ekle (Pro={pro}): {t[-130:]!r}');P.screenshot(path=f'{EK}/kusur_ekle_{pro}.png')
        W(600);E("__bh.openMsgs()");W(300);P.click('#rqGo');W(300);P.click('[data-rq="cemaydin"]');W(400);t=P.inner_text('#chv');chk("They won't know you have seen it until you accept." in t and "'and" not in t,f'mesaj isteği cümlesi {t[-130:]!r}');P.screenshot(path=EK+'/kusur_istek.png');chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
def kayit(b):
    CE=('cv','cd','cn','cc','vd','rd')
    def ekle(P,**k):
        n=P.evaluate("__bh.S.catches.length");P.click('nav.tabs [data-t=add]');P.wait_for_selector('#llen');P.evaluate("k=>{const g=__bh.S.log;Object.assign(g,{sp:'Levrek',len:'60',lat:36.858,lon:30.62,src:'map'},k);__bh.showTab('log')}",k);P.wait_for_timeout(100);P.evaluate("document.querySelector('#lf').requestSubmit()")
        for _ in range(60):
            if P.evaluate("__bh.S.catches.length")>n:break
            if P.query_selector('#bhYes'):P.click('#bhYes')
            P.wait_for_timeout(100)
        chk(P.evaluate("__bh.S.catches.length")==n+1,'av kaydedildi');P.wait_for_selector('#shX',timeout=8000);P.click('#shX');return "__bh.S.catches[__bh.S.catches.length-1]"
    dun=iso(dt.date.today()-dt.timedelta(3));kur();P=ac(b,**G);LOG=hava(P);E=P.evaluate;P.wait_for_function('__bh.KSF.on')
    s=ekle(P,day=dun,time='10:00',timeSet=True);chkB(P,lambda:'cv' in E(s+'.cx'),'deniz: ek şartlar arkadan geliyor');x=E(s+'.cx');chk({k:x.get(k) for k in CE}=={'cv':1.5,'cd':88,'cn':2.83,'cc':63,'vd':215,'rd':None},f'değerler doğru {({k:x.get(k) for k in CE})}');chk(x.get('p')==1012,'eski şartlar duruyor');m=[q for h,q in LOG if 'marine' in h and 'wave_direction' in q.get('hourly','')];chk(any((dt.date.fromisoformat(q['end_date'])-dt.date.fromisoformat(q['start_date'])).days==14 for q in m if 'start_date' in q),'14 gün önceye bakılıyor')
    chkB(P,lambda:any(k.startswith('users/me/catches/') and v.get('cx',{}).get('cv')==1.5 for k,v in D.items()),'hesaba eşitleniyor');chk(E("JSON.parse(localStorage.getItem('bit_cxq')||'[]').length")==0,'sıra boş')
    # gönderi ve Haber ver
    o=set(D);E("()=>{const c="+s+";c.score=70;return __bh.poPublish({c,to:'all',loc:'bolge',note:'',tg:[],bg:'',out:'',reg:''})}");P.wait_for_timeout(300);y=[D[k] for k in D if k not in o and k.startswith('posts/')];chk(len(y)==1 and not set(y[0]['cx'])&set(CE) and y[0]['cx'].get('p')==1012,f'gönderide yok {sorted(y[0]["cx"]) if y else None}')
    E("()=>{const p=__bh.cmPost97("+s+");p.id='hx';return __bh.hbTog(p)}");P.wait_for_timeout(300);chk(not any(set(l.get('cx',{}))&set(CE) for l in (D.get('hab/me') or {}).get('L',{}).values()),'"Haber ver"de yok')
    # fillCx ek alanları silmiyor
    x=E("()=>{const c=JSON.parse(JSON.stringify("+s+"));delete c.cx.sr;delete c.cx.p;return __bh.fillCx(c).then(()=>c.cx)}");chk(x.get('cv')==1.5,f'şartlar yeniden doldurulunca ek alanlar kalıyor')
    s=ekle(P,day=dun,time='10:00',timeSet=True,noloc=True);P.wait_for_timeout(800);chk(E(s+'.lat') is None and E("localStorage.getItem('bit_cxq')||'[]'")=='[]','konumsuz avın yeri hiçbir yere yazılmıyor');chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
    # nehir / göl
    kur();P=ac(b,**G);hava(P,sea=False);E=P.evaluate;s=ekle(P,day=dun,time='10:00',timeSet=True,lat=39.9,lon=32.8);chkB(P,lambda:'rd' in E(s+'.cx'),'tatlı su: debi');x=E(s+'.cx');chk(x['rd']==28 and x.get('cc')==63 and 'cv' not in x and 'vd' not in x,f'dokuz hücrenin en büyüğü {x.get("rd")}');P.context.close()
    # internetsiz: av kaydedilir, sonra tamamlanır
    kur();DUR={'kes':1};P=ac(b,**G);hava(P,DUR=DUR);E=P.evaluate;s=ekle(P,day=dun,time='10:00',timeSet=True);P.wait_for_timeout(700);x=E(s+'.cx')or{};chk(not set(x)&set(CE) and E("JSON.parse(localStorage.getItem('bit_cxq')).length")==1,'hava yokken av yine kaydediliyor, sırada');DUR['kes']=0;E("__bh.cxQ()");chkB(P,lambda:(E(s+'.cx')or{}).get('cv')==1.5,'bağlanınca tamamlanıyor');chk(E("localStorage.getItem('bit_cxq')")=='[]','sıra boşaldı')
    DUR['kes']=1;s=ekle(P,day=iso(dt.date.today()-dt.timedelta(5)),time='10:00',timeSet=True);P.wait_for_timeout(500);E("()=>{const S=__bh.S;__bh.csDel(S.catches[S.catches.length-1].id);S.catches.pop()}");DUR['kes']=0;E("__bh.cxQ()");P.wait_for_timeout(400);chk(E("localStorage.getItem('bit_cxq')")=='[]' and E("__bh.S.catches.length")==1,'silinen av sıradan düşüyor, geri gelmiyor');chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
def surum(b):
    for a in('index.html','sw.js'):
        t=open(os.path.join(os.path.dirname(_v100),'..','deneme',a),encoding='utf8').read();chk(int((re.search(r'BH_V=(\d+)',t) or re.search(r'bit-deneme-v(\d+)',t))[1])>=100,a+' sürümü')
B={'kart':kart,'disiplin':disiplin,'ulke':ulke,'cevrimdisi':cevrimdisi,'saat':saat,'bildirim':bildirim,'mesaj':mesaj,'rapor':rapor,'kayit':kayit,'kusur':kusur,'surum':surum}
exec(_t97[_t97.index('if len(sys.argv)<2:'):])
