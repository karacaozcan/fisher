# v99: Keşfet'te ülke filtresi, gönderiye ülke kodu, yeni kartların çevrimdışı resimleri: python3 testler/test_v99.py [bölüm…]
# Sahte sunucu ve yardımcılar test_v97'den alınır. Kart verisi: test_v98.py kart. Sunucu tarafı: test_bildirim.js, kurallar: kural_testi.js.
import os, sys
_v99=os.path.abspath(__file__);__file__=os.path.join(os.path.dirname(_v99),'test_v97.py');os.environ.setdefault('EK','/tmp/v99')
_t97=open(__file__,encoding='utf8').read();exec(_t97[:_t97.index('def kes(b):')]);_f=__file__=_v99
LI="[...document.querySelectorAll('#kpB [data-kp]')].map(s=>s.dataset.kp.slice(2)).sort()"
ANA=dict(bit_lastgps={'lat':36.88,'lon':30.7})
def veri():
    kur()
    for k in [k for k in D if k.startswith(('posts/','fposts/'))]:del D[k]
    D['posts/tr1']=P_('cemaydin',s=1);D['posts/tr2']=P_('denizakin',s=2,loc='yok',reg='Bölge');D['posts/de1']=P_('cemaydin',s=3,cc='DE',loc='yok',reg='Bölge',note='Almanyadan');D['posts/fr1']=P_('ay',s=4,cc='FR');D['posts/yok1']=P_('ay',s=5);del D['posts/yok1']['cc']
    D['posts/ben']=P_('me',s=6,cc='NO');D['fposts/ar1']=P_('mertkaya',s=7,rd=['me','mertkaya']);del D['fposts/ar1']['cc']
def kesf(P):P.wait_for_function('__bh.KSF.on');P.click('nav.tabs [data-t=comm]');P.wait_for_selector('#kpB')
def bek(P,L,m):chkB(P,lambda:P.evaluate("__bh.KSF.loaded") and P.evaluate(LI)==sorted(L),m);(None if P.evaluate(LI)==sorted(L) else print('   gelen',P.evaluate(LI)))
def sec(P,*K):
    P.click('#kpUl');P.wait_for_selector('#ulS')
    for k in K:P.click(f'#ulS [data-ul="{k}"]')
    P.click('#ulG');P.wait_for_function("!document.querySelector('#ulS')")
TIK="[...document.querySelectorAll('#ulS [aria-checked=true]')].map(b=>b.dataset.ul)"
def filtre(b):
    veri();P=ac(b,**ANA);E=P.evaluate;W=P.wait_for_timeout;kesf(P);TRB=['tr1','tr2','ben','ar1'];TUM=['tr1','tr2','de1','fr1','yok1','ben','ar1']
    bek(P,TRB,'başta yalnız kendi ülkesi; kendi gönderin ve arkadaş gönderisi hep var, ülkesi bilinmeyen yok');chk(E("[__bh.ulOwn(),localStorage.getItem('bit_ulf')]")==['TR',None],'ülke konumdan bulundu, seçim boş')
    x=E("['#kpUl','#cmShare'].map(q=>{const r=document.querySelector(q).getBoundingClientRect();return [r.x,r.y,r.width,r.height]})");chk(x[0][1:]==x[1][1:]==[x[0][1],40,40] and x[1][0]-x[0][0]==48,f'dünya simgesi "+"nın solunda, aynı boyda {x}');P.screenshot(path=EK+'/kapali.png')
    P.click('#kpUl');P.wait_for_selector('#ulS');W(400);t=P.inner_text('#ulS');chk(E(TIK)==['TR'] and 'Ülke seç' in t and 'Keşfet’te paylaşımları görünecek ülkeler' in t,'pencere açılıyor, yalnız Türkiye işaretli')
    r=E("[...document.querySelectorAll('#ulS [data-ul]')].slice(0,3).map(b=>b.innerText.replace(/\\n/g,'|'))");chk(r[0].startswith('Türkiye') and 'Senin ülken' in r[0] and r[1]=='Tüm dünya',f'sıra: kendi ülken, Tüm dünya, ülkeler {r}')
    n=E("[...document.querySelectorAll('.ulL [data-ul] b')].map(b=>b.textContent)");chk(len(n)>200 and len(set(n))==len(n) and n==E("n=>[...n].sort((a,b)=>a.localeCompare(b,'tr'))",n) and 'Almanya' in n and 'Türkiye' not in n and not [x for x in n if re.fullmatch('[A-Z]{2}',x)],f'{len(n)} ülke, Türkçe ve sıralı')
    g=E("(()=>{const s=document.querySelector('#ulS .shS'),l=s.querySelector('.ulL'),q=s.getBoundingClientRect(),b=document.querySelector('#ulG').getBoundingClientRect();return [q.top>=0,b.bottom<=innerHeight,l.scrollHeight>l.clientHeight,l.clientHeight>120,document.documentElement.scrollWidth<=innerWidth]})()");chk(all(g),f'düğmeler ekranda, liste kayıyor {g}');P.screenshot(path=EK+'/pencere.png')
    P.fill('#ulQ','alman');W(100);V="[...document.querySelectorAll('.ulL [data-ul]')].filter(b=>b.offsetParent).map(b=>b.dataset.ul)";chk(E(V)==['DE'],'arama');P.fill('#ulQ','İSPANYA');W(60);chk(E(V)==['ES'],'büyük harfle arama');P.fill('#ulQ','abd');W(60);chk('US' in E(V) and 'UM' not in E(V),f'"abd" yazınca ABD bulunuyor {E(V)}');P.fill('#ulQ','ingil');W(60);chk(E(V)==['GB'],'"ingil" yazınca Birleşik Krallık');P.fill('#ulQ','zzz');W(60);chk(E(V)==[] and P.is_visible('#ulN'),'bulunamadı yazısı');P.fill('#ulQ','')
    P.click('#ulS [data-ul=DE]');chk(E(TIK)==['TR','DE'],'iki ülke');P.click('#ulS [data-ul="*"]');chk(E(TIK)==['*'],'Tüm dünya ötekileri kaldırıyor');P.click('#ulS [data-ul=DE]');chk(E(TIK)==['DE'],'ülke seçince Tüm dünya kalkıyor');E("__bh.bhStep()");W(200);chk(not P.query_selector('#ulS') and E("localStorage.getItem('bit_ulf')") is None,'geri tuşu kapatıyor, seçim değişmiyor')
    sec(P,'DE');bek(P,TRB+['de1'],'Türkiye + Almanya; konumu gizli gönderi de ülkesine göre');y=E("document.querySelector('[data-kp=\"f:de1\"]').innerText+document.querySelector('[data-kp=\"f:de1\"]').outerHTML");chk(not re.search(r'Deutschland|Germany|Almanya(?!dan)|"DE"',y),'kartta ülke adı yazmıyor')
    E("__bh.cmReport(__bh.CM.find(p=>p.id==='de1'))");W(400);y=P.inner_text('#cmRp');chk(not re.search(r'Germany|Almanya(?!dan)',y),'av raporunda ülke adı yazmıyor');E("__bh.bhStep()");W(200)
    P.reload();P.wait_for_function('window.__bh');kesf(P);bek(P,TRB+['de1'],'seçim hatırlanıyor');P.click('#kpUl');P.wait_for_selector('#ulS');chk(E(TIK)==['TR','DE'],'pencerede de işaretli');P.click('#ulO');bek(P,TRB,'"Yalnız ülkem"')
    sec(P,'*');bek(P,TUM,'Tüm dünya: ülkesi bilinmeyen de çıkıyor');P.reload();P.wait_for_function('window.__bh');kesf(P);bek(P,TUM,'Tüm dünya hatırlanıyor')
    sec(P,'*','FR');bek(P,['fr1','ben','ar1'],'yalnız Fransa');sec(P,'FR','IT');bek(P,TRB,'gönderisi olmayan ülke: kendi ülkesinin gönderileri');chk(not re.search('Tüm dünyayı göster|İtalya',P.inner_text('#tab-comm')),'ek düğme ya da açıklama yok')
    D['posts/it1']=P_('cemaydin',s=0,cc='IT');bek(P,['it1','ben','ar1'],'o ülkeden gönderi gelince o çıkıyor');del D['posts/it1'];bek(P,TRB,'silinince yine kendi ülkesi')
    sec(P,'IT');bek(P,TRB,'hiçbiri işaretli değilken Göster: kendi ülkesi');D['prefs/me']={'blk':['cemaydin'],'ts':N()};chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
def bos(b):
    veri()
    for k in [k for k in D if k.startswith(('posts/','fposts/'))]:del D[k]
    P=ac(b,**ANA);kesf(P);bek(P,[],'boş akış');chkB(P,lambda:P.inner_text('.kpEm').strip().split('\n')[-1]=='Henüz paylaşım yok' and 'İlk avını' not in P.inner_text('.kpEm'),'yalnız kısa "Henüz paylaşım yok"');P.screenshot(path=EK+'/bos.png');sec(P,'DE');P.wait_for_timeout(500);chkB(P,lambda:'Henüz paylaşım yok' in P.inner_text('.kpEm'),'iki ülke de boşsa da');chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
    # dizin kurulmadıysa (sunucu hatası) akış yine süzülür
    veri();P=ac(b,t_dizin=1,**ANA);kesf(P);bek(P,['tr1','tr2','ben','ar1'],'dizin yokken de süzülüyor');sec(P,'DE');bek(P,['tr1','tr2','de1','ben','ar1'],'dizin yokken iki ülke');sec(P,'TR','DE','IT');bek(P,['tr1','tr2','ben','ar1'],'dizin yokken boş ülke: kendi ülkesi');chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
    # başka ülkedeki kullanıcı, İngilizce
    P=ac(b,dil='en',bit_lastgps={'lat':52.5,'lon':13.4});kesf(P);bek(P,['de1','ben','ar1'],'Almanya\'daki kullanıcı yalnız Almanya\'yı görüyor');P.click('#kpUl');P.wait_for_selector('#ulS');t=P.inner_text('#ulS');chk(all(x in t for x in('Choose countries','Countries whose posts you see in Explore','Germany','Your country','Worldwide','Only my country','Show')) and not re.search('[ğışİŞĞ]',t) and P.get_attribute('#ulQ','placeholder')=='Search countries…' and P.get_attribute('#kpUl','aria-label')=='Choose countries',f'İngilizce tam {re.findall("[^ ]*[ğışİŞĞ][^ ]*",t)[:4]}');P.screenshot(path=EK+'/en.png')
    P.set_viewport_size({'width':320,'height':480});P.wait_for_timeout(200);g=P.evaluate("(()=>{const b=document.querySelector('#ulG').getBoundingClientRect(),l=document.querySelector('.ulL');return [b.bottom<=innerHeight,b.right<=innerWidth,l.clientHeight]})()");chk(g[0] and g[1] and g[2]>=60,f'küçük ekranda sığıyor {g}');P.screenshot(path=EK+'/kucuk.png');P.click('#ulS .shX')
    P.evaluate("()=>{__bh.S.gps={lat:36.88,lon:30.7};return __bh.ulUp()}");bek(P,['tr1','tr2','ben','ar1'],'ülke değişince akış yenileniyor');chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
    # temalar
    for th in('acik','gece'):
        P=ac(b,th=th,**ANA);kesf(P);P.click('#kpUl');P.wait_for_selector('#ulS');P.wait_for_timeout(400);c=P.evaluate("(()=>{const c=q=>getComputedStyle(document.querySelector(q));return [c('#ulS .shS').backgroundColor,c('#ulS .ulR').color]})()");chk(c[0]!=c[1],f'{th}: {c}');P.screenshot(path=f'{EK}/tema_{th}.png');P.context.close()
def yayin(b):
    veri()
    AV=[{'id':'k1','fish':'Levrek','len':'45','w':'','bait':'Silikon','time':'09:00','date':'1 Ocak 2027','lat':52.5,'lon':13.4,'place':'Berlin','priv':True,'score':70,'cx':{}},{'id':'k2','fish':'Levrek','len':'46','w':'','bait':'Silikon','time':'09:00','date':'1 Ocak 2027','lat':None,'lon':None,'place':'','score':70,'cx':{}},{'id':'k3','fish':'Levrek','len':'47','w':'','bait':'Silikon','time':'09:00','date':'1 Ocak 2027','lat':36.85,'lon':30.65,'place':'Konyaaltı','score':70,'cx':{}}]
    P=ac(b,bit_catches=AV,**ANA);E=P.evaluate;P.wait_for_function("__bh.KSF.on")
    def pay(cid,to,loc):
        once=set(D);E("([i,to,loc])=>{const c=__bh.S.catches.find(c=>c.id===i)||null;if(c)c.cx={p:1};return __bh.poPublish({c,to,loc,note:'',tg:[],bg:'',out:'',reg:''})}",[cid,to,loc]);P.wait_for_timeout(200);y=[k for k in D if k not in once and k.startswith(('posts/','fposts/'))];return D[y[0]] if y else None
    d=pay('k1','all','yok');chk(d and d.get('cc')=='DE',f'konumu gizli av: avın ülkesi yazılıyor {d and d.get("cc")}');Y={'uid','u','n','ts','ct','k','fish','len','w','bait','reg','loc','sc','cd','cx','ph','lk','cm','cid','cc'};chk(d and set(d)<=Y and d['reg']=='Bölge' and not re.search('Berlin|52[.]5|13[.]4',json.dumps(d)),f'ülke kodundan başka yer bilgisi yok {set(d)-Y}')
    d=pay('k2','all','yok');chk(d and d.get('cc')=='TR','konumsuz av: kendi ülkesi');d=pay('k3','all','bolge');chk(d and d.get('cc')=='TR','bölgeli av');d=pay('k1','fr','yok');chk(d and 'cc' not in d,'"Sadece arkadaşlar" gönderisine yazılmıyor');d=pay('','all','yok');chk(d and d.get('cc')=='TR','avsız fotoğraf: kendi ülkesi')
    E("__bh.ulD().then(()=>{__bh.KU.D=null;__bh.KU.p=Promise.resolve(null)})");d=pay('k3','all','yok');chk(d and d.get('cc')=='TR','ülke dosyası yokken Türkiye suları yine bulunuyor');d=pay('k1','all','yok');chk(d and 'cc' not in d,'bulunamazsa boş kalıyor, yanlış ülke yazılmıyor (sunucu doldurur)')
    chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
def cevrimdisi(b):
    Y=json.load(open(os.path.join(os.path.dirname(_v99),'..','notlar','yeni-kartlar.json'),encoding='utf8'))['kartlar'];cx=b.new_context();cx.route(re.compile(r'^https?://(?!127\.0\.0\.1)'),lambda r:r.abort());g=cx.new_page();g.goto(URL);L=['img/'+k['img']+'.jpg' for k in Y]+['ulke.json']
    chkB(g,lambda:g.evaluate("async L=>{const c=await caches.open((await caches.keys()).find(k=>/v\\d+$/.test(k)));for(const u of L)if(!await c.match(u))return false;return !!navigator.serviceWorker.controller}",L),f'{len(L)} dosya telefona indi',40);cx.set_offline(True);r=g.evaluate("async L=>{const y=[];for(const u of L)try{const r=await fetch(u);if(!r.ok||!(await r.blob()).size)y.push(u)}catch(e){y.push(u)}return y}",L);chk(not r,f'çevrimdışı hepsi açılıyor {r}');cx.close()
def surum(b):
    for a in('index.html','sw.js'):
        t=open(os.path.join(os.path.dirname(_v99),'..','deneme',a),encoding='utf8').read();chk(int((re.search(r'BH_V=(\d+)',t) or re.search(r'bit-deneme-v(\d+)',t))[1])>=99,a+' sürümü')
B={'filtre':filtre,'bos':bos,'yayin':yayin,'cevrimdisi':cevrimdisi,'surum':surum}
exec(_t97[_t97.index('if len(sys.argv)<2:'):])
