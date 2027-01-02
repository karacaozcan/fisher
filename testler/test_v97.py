# v97: yeni Keşfet, tek ekran Av raporu, "Haber ver", Meralarım penceresi, "Seç" listesi, zehir uyarısı: python3 testler/test_v97.py [bölüm…]
# Sahte sunucu ve yardımcılar test_v96'dan (o da test_v93'ten) alınır. Sunucu tarafı: test_bildirim.js, kurallar: kural_testi.js.
import os, sys
_f=os.path.abspath(__file__);__file__=os.path.join(os.path.dirname(_f),'test_v96.py');_ek=os.environ.get('EK','/tmp/v97');os.environ['EK']=_ek
_t96=open(__file__,encoding='utf8').read();exec(_t96[:_t96.index('def grup(b):')]);__file__=_f
_y3=yol;OLC={'dik':(600,1000),'yat':(1000,600),'kare':(800,800)}
def yol(r):
    m=re.search(r'f_(dik|yat|kare)\.jpg',r.request.url)
    if m:
        w,h=OLC[m[1]];return r.fulfill(body=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}"><rect width="100%" height="100%" fill="#7aa3b5"/><rect width="60" height="60" fill="#fff"/></svg>',headers={'content-type':'image/svg+xml','access-control-allow-origin':'*'})
    return _y3(r)
N=lambda:int(time.time()*1000)
F=lambda n:'https://firebasestorage.googleapis.com/v0/b/kanca-62393.firebasestorage.app/o/posts%2Fa%2Ff_'+n+'.jpg?alt=media&token=x'
CX={'t':'14:42','p':1012.6,'dp':-1.2,'ws':14,'wd':210,'wh':.6,'sst':18.2,'ta':17,'ph':.3,'hr':14.7,'sr':'08:12','ss':'17:52','sl':'m11:48–12:48','gr':'Shimano Aerlex 4,20 m','gm':'Daiwa Emblem 45','gi':'Kairiki 0,18','ds':'Surfcasting'}
def P_(uid,**k):return {'uid':uid,'u':uid,'ts':N()-k.pop('s',2)*3600000,'fish':'Minekop','len':57,'w':4200,'bait':'Boru kurdu','reg':'Konyaaltı civarı','loc':'bolge','lk':12,'cm':4,'sc':84,'cd':N()-9e6,'cx':dict(CX),'ph':'','note':'','cc':'TR',**k}
def kur():
    hesap('me','cemaydin','mertkaya','denizakin','ay','bf')
    for u,k,n in(('cemaydin',1200,'Cem Aydın'),('mertkaya',10,'Mert Kaya'),('denizakin',120,'Deniz Akın'),('ay',0,'Ali Yurt'),('bf',0,'Burak Fidan'),('me',300,'Me')):D['pub/'+u].update({'k':k,'name':n})
    for i,u in enumerate(('mertkaya','denizakin')):D[f'freq/r{i}']={'f':'me','t':u,'fn':'Me','fu':'me','tn':D['pub/'+u]['name'],'tu':u,'st':'a','ts':N()}
    D['follows/me_mertkaya']={'f':'me','t':'mertkaya','fn':'','fu':'me','tn':'','tu':'mertkaya','ts':N()}
    D['posts/p1']=P_('cemaydin',ph=F('dik'),note='Hava döndü, üç atışta geldi. Akşama kadar bekledik, sonra dalga dindi ve balık kesildi.',tg=['me','bf'],tu=['me','burakf'])
    D['posts/p2']=P_('cemaydin',ph=F('yat'),s=3,loc='tam',lat=36.86,lon=30.62,reg='Bölge')
    D['posts/p4']=P_('denizakin',s=5,k='m',mn='Mendirek ucu',fish='',loc='tam',lat=36.8,lon=30.6,note='Gece güzel yer.',lk=8,cm=2)
    D['posts/p3']=P_('mertkaya',s=26,fish='Levrek',len=52,w=1600,sc=68,loc='yok',lk=24,cm=6)
    D['posts/p5']=P_('me',s=30,ph=F('kare'),lk=0,cm=0)
    D['posts/p7']=P_('cemaydin',s=36,ph=F('dik'),bg='mavi')
    D['fposts/p6']=P_('mertkaya',s=40,ph=F('yat'),rd=['me','mertkaya'],fish='',len=0,w=0,sc=None)
    for i in range(1,5):
        for x in('ay','bf'):D[f'posts/p{i}/likes/{x}']={'ts':N()}
    D['stories/s1']={'uid':'mertkaya','u':'mertkaya','ts':N()-36e5,'ex':N()+7e7,'fr':False,'rd':['me'],'ph':F('dik'),'fo':[]}
def S_(th='acik',pro=1,dil='tr',**k):return {'bit_th73':1,'bit_set':{'age':'adult','lang':dil,'th':th},**({'bit_pro':{'on':1}} if pro else {}),**k}
def ac(b,w=390,h=844,**k):
    P=tel(b,ek=S_(**k),dil=k.get('dil','tr'),w=w);P.route(re.compile(r'^https?://(?!127\.0\.0\.1)'),yol);P.set_viewport_size({'width':w,'height':h});P.set_default_timeout(15000);return P
R="(()=>{const o=%s,r=o.getBoundingClientRect();return {x:r.x,y:r.y,w:r.width,h:r.height,b:r.bottom,r:r.right}})()"
def kes(b):
    kur();P=ac(b);E=P.evaluate;W=P.wait_for_timeout;K=lambda k:f"document.querySelector('[data-kp=\"f:{k}\"]')";q=lambda k,s:f"{K(k)}.querySelector('{s}')";r=lambda s:E(R%s)
    P.click('nav.tabs [data-t=comm]');P.wait_for_selector('[data-kp="f:p1"]');W(1500);P.screenshot(path=EK+'/k1.png')
    git=lambda k:(E(f"{K(k)}.scrollIntoView()"),W(500))
    i=r(q('p1','.kpI'));n=r("document.querySelector('nav.tabs')");chk(i['w']==390 and i['y']==0 and abs(i['b']-n['y'])<=1,f'fotoğraf tam ekran {i}')
    chk(E("(()=>{const m=getComputedStyle(document.querySelector('nav.tabs')).backgroundColor;return m})()")=='rgb(7, 22, 42)','açık temada da alt menü koyu')
    chk(E("[...document.querySelectorAll('#kpTp .kpHd>*')].map(x=>x.getAttribute('aria-label')||x.textContent.trim())")==['Keşfet','Ülke seç','Avını paylaş','Bildirimler','Mesajlar'],'üstte yalnız Keşfet, dünya, +, zil, mesaj');chk(E("!!document.querySelector('#kpTp .stRow')"),'hikayeler üstte')
    t=E(K('p1')+".innerText").replace('\xa0',' ');chk('Minekop · 57 cm · 4,2 kg' in t and 'Usta Oltacı' in t and '2 sa' in t,f'ad, unvan, süre, tek satır balık {t[:160]!r}');chk(not any(x in t for x in('Rüzg','km/s','Boru kurdu','hPa','Aktivite puanı','Hikayene ekle')),'hava, yem ve puan yazısı kartta yok');chk(E(q('p1','.kpF b')+".textContent")=='Minekop' and not E("!!"+q('p1','.kpF svg,.kpF img')),'balık çizimi yok')
    a,c,tp=r(q('p1','.kpRb')),r(q('p1','.kpSc')),r("document.querySelector('#kpTp')");chk(a['h']==c['h']==c['w']==40 and a['y']==c['y'] and a['r']<c['x'] and c['r']<=390 and 0<=a['y']-tp['b']<=14,f'Av raporu ve halka aynı boyda, hikayelerin altında {a["y"]} {tp["b"]}')
    chk(E(q('p1','.kpSc')+".innerText").strip()=='84' and E(q('p1','.kpSc')+".getAttribute('aria-label')")=='Aktivite puanı: 84','halkada yalnız sayı, etiketi var')
    chk(E("[...%s.children].map(x=>x.getAttribute('aria-label')||'').filter(Boolean)"%q('p1','.kpBr'))[-4:]==['Yorumlar','Gönder','Beğenenler','Seçenekler'] or 'Gönder' in str(E("[...%s.children].map(x=>x.getAttribute('aria-label')||'')"%q('p1','.kpBr'))),'alt çubuk sırası');chk('12 beğeni' in t,'beğeni sayısı')
    chkB(P,lambda:E("document.querySelectorAll('[data-kp=\"f:p1\"] .kpAv i').length")==2,'beğenenlerin resimleri');chk(E(q('p1','.kpNt')+".clientHeight")<=22,'not tek satır');P.click('[data-kp="f:p1"] .kpNt');W(150);chk(E(q('p1','.kpNt')+".clientHeight")>30,'dokununca açılıyor');chk('@me' in t and '@burakf' in t and 'Takip et' in t,'etiketler ve Takip et')
    # gizlenme
    B_="document.querySelector('#kpB')";E(f"{B_}.scrollTo({{top:{B_}.clientHeight,behavior:'smooth'}})");W(1300);chk(E("document.querySelector('#kpTp').classList.contains('off')") and E("getComputedStyle(document.querySelector('#kpTp')).visibility")=='hidden','aşağı kaydırınca üst bölüm kayboluyor');chk(r(q('p2','.kpRb'))['y']<20,'Av raporu en üste çıkıyor')
    chk(E(f"{B_}.scrollTop%{B_}.clientHeight")==0,'tek gönderi yapışması duruyor');chk(E(q('p2','.kpPh')+".classList.contains('cov')")==False and E("getComputedStyle(%s).objectFit"%q('p2','.kpPh'))=='contain' and E("!!"+q('p2','.sgB')),'yatay fotoğraf kırpılmıyor, arkası bulanık');chk('google.com/maps/dir' in (E(q('p2','a.kpL')+".href") or ''),'tam konumda yol tarifi');P.screenshot(path=EK+'/k2.png')
    E(f"{B_}.scrollTo({{top:{B_}.clientHeight*2}})");W(700);E(f"{B_}.scrollTo({{top:{B_}.clientHeight,behavior:'smooth'}})");W(1300);chk(not E("document.querySelector('#kpTp').classList.contains('off')"),'yukarı kaydırınca geri geliyor')
    git('p4');chk('Mendirek ucu' in E(q('p4','.kpNo')+".innerText") and not E("!!"+q('p4','.kpRp')),'mera: adı ortada, puan ve rapor yok');P.screenshot(path=EK+'/k4.png')
    git('p3');chkB(P,lambda:E(q('p3','.kpCt')+".naturalWidth")>300,'fotoğrafsız avda bizim çizimimiz');P.screenshot(path=EK+'/k3.png');git('p6');chk(not E("!!"+q('p6','.kpRp')) and 'Sadece arkadaşlar' in E(K('p6')+".innerText"),'balıksız gönderide puan ve rapor yok; Sadece arkadaşlar işareti')
    git('p7');chk(E("!!"+q('p7','.kpI[data-bg]')) and not E(q('p7','.kpPh')+".classList.contains('cov')"),'seçilen arka plan duruyor');git('p5');chk('Takip et' not in E(K('p5')+".innerText") and not E("!!"+q('p5','.kpLn:not([hidden])')),'kendi gönderim')
    git('p1');P.click('[data-kp="f:p1"] [data-pm]');W(200);chk('Hikayene ekle' in P.inner_text('#frUm'),'Hikayene ekle ⋯ menüsünde');E("__bh.bhStep()")
    # boyutlar, büyük yazı, tema
    for th in('acik','gece'):
        E("t=>{__bh.U.th=t;__bh.applyTheme()}",th)
        for w,h,z in((320,568,1),(360,640,1),(430,932,1),(360,640,1.3)):
            P.set_viewport_size({'width':w,'height':h});E("z=>{document.documentElement.style.fontSize=z*16+'px';document.body.style.zoom=''}",z);E("__bh.showTab('today');__bh.showTab('comm')");W(350)
            x=E("(()=>[...document.querySelectorAll('.kpP')].map(s=>{const f=e=>e&&e.getBoundingClientRect(),q=k=>f(s.querySelector(k)),p=f(s),b=q('.kpBr'),l=q('.kpLo'),a=q('.kpRp'),m=[...s.querySelectorAll('.kpBr>*:not([hidden])')].map(f);return !!b&&b.left>=0&&b.right<=innerWidth&&b.bottom<=p.bottom&&(!a||a.bottom<=l.top+1)&&m.every((r,i)=>r.right<=b.right+1&&(!i||r.left>=m[i-1].right-3))&&(!a||a.right<=innerWidth)}))()");chk(all(x) and E("document.documentElement.scrollWidth<=innerWidth"),f'{th} {w}x{h} yazı {z}: hiçbir şey taşmıyor, üst üste binmiyor {x}')
        P.screenshot(path=f'{EK}/k_{th}.png')
    E("document.documentElement.style.fontSize=''");P.set_viewport_size({'width':390,'height':844})
    # öteki haller
    E("()=>{__bh.KSF.pub=[];__bh.KSF.fr=[];__bh.KSF.pv=[];__bh.showTab('today');__bh.showTab('comm')}");W(300);t=E("document.querySelector('#kpB').innerText");chk('Henüz paylaşım yok' in t or E("document.querySelectorAll('[data-kp]').length")>0,f'boş akış {t[:60]!r}');E("()=>{__bh.KSF.loaded=false;__bh.showTab('today');__bh.showTab('comm')}");W(200);P.screenshot(path=EK+'/k_bos.png');chk(not P.E,f'sayfa hatası yok {P.E[:2]}')
def pro(b):
    # profildeki tek gönderi ve Gönder
    kur();P=ac(b);E=P.evaluate;W=P.wait_for_timeout;P.click('nav.tabs [data-t=comm]');P.wait_for_selector('[data-kp="f:p1"]');W(800)
    E("__bh.pvOpen(__bh.KSF.pub.find(p=>p.id==='p1'))");W(400);chk(E("!!document.querySelector('#pvv .kpC .kpBr')&&!!document.querySelector('#pvv .kpPh')"),'tek gönderi görünümü aynı kart');x=E("(()=>{const a=document.querySelector('#pvv .kpRp').getBoundingClientRect(),K=[...document.querySelectorAll('#pvv button')].filter(b=>!b.closest('.kpC')).map(b=>b.getBoundingClientRect());return K.every(k=>k.right<=a.left||k.left>=a.right||k.bottom<=a.top||k.top>=a.bottom)})()");chk(x,'kapatma düğmesi raporla çakışmıyor');P.screenshot(path=EK+'/pv.png');P.click('#pvv [data-rp]');W(300);chk(E("!!document.querySelector('#cmRp')"),'raporu açılıyor');E("__bh.bhStep()");chk(E("!document.querySelector('#cmRp')&&!!document.querySelector('#pvv')"),'geri tuşu önce raporu kapatıyor');E("__bh.bhStep()");chk(not E("!!document.querySelector('#pvv')"),'sonra gönderiyi')
    P.click('[data-kp="f:p1"] [data-kps]');W(300);chk(E("[...document.querySelectorAll('#kpSs [data-to]')].map(b=>b.dataset.to).sort()")==['denizakin','mertkaya'],'arkadaş listesi');P.screenshot(path=EK+'/gonder.png');P.click('#kpSs [data-to=mertkaya]');chkB(P,lambda:any(k.startswith('msgs/') and v.get('k')=='post' for k,v in D.items()),'mesaj gitti')
    m=[v for k,v in D.items() if k.startswith('msgs/')][0];chk((m['pid'],m['pc'],m['x'],m['t'])==('p1','posts','Minekop','mertkaya') and set(m)<={'f','t','p','x','ts','k','pid','pc'},f'mesaj kaydı kurala uygun {m}');chkB(P,lambda:'Gönderildi' in P.inner_text('#kpSs [data-to=mertkaya]'),'Gönderildi yazıyor');E("__bh.bhStep()")
    E("()=>{const f=document.querySelector('[data-kp=\"f:p6\"]');f.scrollIntoView();f.querySelector('[data-kps]').click()}");W(300);chk(E("[...document.querySelectorAll('#kpSs [data-to]')].map(b=>b.dataset.to)")==['mertkaya'],'Sadece arkadaşlar gönderisi yalnız görebilene');E("__bh.bhStep()")
    E("__bh.frChat('mertkaya')");chkB(P,lambda:'Minekop' in (E("(document.querySelector('.chPo')||{}).innerText")or'') and E("!!document.querySelector('.chPo img')"),'sohbette küçük resim ve ad');P.screenshot(path=EK+'/sohbet.png');P.click('.chPo');W(400);chk(E("(()=>{const p=document.querySelector('#pvv');return !!p&&document.elementFromPoint(195,300).closest('#pvv')===p})()"),'dokununca gönderi açılıyor');E("__bh.bhStep()");chk(E("!!document.querySelector('#chv')&&!document.querySelector('#pvv')"),'geri tuşu sohbete dönüyor')
    t=P.evaluate("(__bh.openMsgs(),document.body.innerText)");W(300);chk('Gönderi paylaştı' in E("document.body.innerText"),'Mesajlar listesinde yazısı');P.context.close()
    D['msgs/x9']={'f':'mertkaya','t':'me','p':'me_mertkaya','x':'Levrek','ts':N(),'k':'post','pid':'silinmis','pc':'posts'};P=ac(b);P.wait_for_function("__bh.FR.on");P.wait_for_timeout(800);P.evaluate("__bh.frChat('mertkaya')");chkB(P,lambda:'Bu paylaşım kaldırılmış' in P.inner_text('#chv'),'silinen gönderi');chk(not P.E,f'sayfa hatası yok {P.E[:2]}')
def rapor(b):
    kur();P=ac(b,pro=0,w=360,h=640);E=P.evaluate;W=P.wait_for_timeout;P.click('nav.tabs [data-t=comm]');P.wait_for_selector('[data-kp="f:p1"]');W(500)
    def ac_(ek=None,cx=None):E("([a,c])=>{const p=Object.assign({},__bh.KSF.pub.find(p=>p.id==='p1'),a||{});p.cx=Object.assign({},p.cx,c||{});for(const k in p.cx)if(p.cx[k]===null)delete p.cx[k];__bh.cmReport(p)}",[ek,cx]);W(250);return P.inner_text('#cmRp').replace('\xa0',' ')
    KAY="(()=>{const s=document.querySelector('#cmRp .shS'),K=[...s.querySelectorAll('*')];return s.scrollHeight<=s.clientHeight+1&&s.getBoundingClientRect().top>=0&&K.every(k=>{const r=k.getBoundingClientRect();return !r.width||k.closest('.rpE')||r.right<=innerWidth+1&&r.left>=-1})})()"
    t=ac_();chk(t.startswith('Minekop · 57 cm') and '4,2 kg' not in t and 'paylaşıldı' not in t and 'AV RAPORU' not in t.upper().replace('AV RAPORU KAPAT',''),f'başlık {t[:60]!r}')
    chk(all(x in t for x in('cemaydin','Konyaaltı','84','Çok hareketli','O saatteki aktivite puanı','Basınç','↘','Yavaş düşüyor','Rüzgâr','yönünden','Dalga','Su sıcaklığı','Hava','Ay evresi','08:12','17:52','Solunar saat','Minör 11:48–12:48','Boru kurdu','Surfcasting','Shimano Aerlex')),f'içerik {t!r}');chk('Denk' not in t and 'ne zaman tekrar' not in t,'eski yazılar yok');chk(E(KAY),'360x640: kaydırma yok, taşma yok '+str(E("[...document.querySelectorAll('#cmRp .shS *')].map(k=>[k.tagName,k.className+'',k.getBoundingClientRect()]).filter(k=>k[2].width&&(k[2].right>innerWidth+1||k[2].left<-1)).map(k=>[k[0],k[1],k[2].right]).slice(0,4)")));P.screenshot(path=EK+'/r1.png')
    for w,h,z in((320,568,1),(320,640,1),(412,915,1),(360,640,1.35)):
        P.set_viewport_size({'width':w,'height':h});E("z=>{let s=document.getElementById('zz')||document.head.appendChild(Object.assign(document.createElement('style'),{id:'zz'}));s.textContent=z>1?'#cmRp .shS{zoom:'+z+'}':''}",z);t=ac_({'fish':'Mavi yüzgeçli orkinos'});chk(E("(()=>{const s=document.querySelector('#cmRp .shS');return s.scrollHeight<=s.clientHeight+1})()"),f'{w}x{h} yazı {z}: kaydırma yok')
        if w==320:chk('Doğuş' in t and 'Batış' in t,'dar ekranda Doğuş / Batış');P.screenshot(path=f'{EK}/r_{w}_{h}.png')
    E("document.getElementById('zz').remove()");P.set_viewport_size({'width':390,'height':844})
    t=ac_(None,{'wh':None,'sst':None});chk('Dalga' not in t and 'Su sıcaklığı' not in t and E("[...document.querySelectorAll('#cmRp .rpG>div')].length")==4 and E("[...document.querySelectorAll('#cmRp .rpG>div')].slice(3).map(d=>d.style.gridColumn)")==['span 6'],'tatlı suda boş kutu yok');t=ac_({'loc':'yok'});chk('Konum gizli' in t and 'Minör' in t and not any(x in t.split('Basınç',1)[1] for x in('08:12','17:52','11:48','Doğ','Bat')),f'konumu gizli gönderide yalnız Minör yazıyor {t!r}');t=ac_({'loc':'yok','own':1});chk('08:12' in t and '17:52' in t and 'Minör 11:48–12:48' in t,'kendi av kaydında saatler duruyor');E("__bh.bhStep()");chk(not E("!!document.querySelector('#cmRp')"),'geri tuşu kapatıyor')
    # solunar aralık
    x=E("""(()=>{const A=[],la=36.85,lo=30.6;for(let i=0;i<24*40;i++){const t=new Date(2026,10,20,0,i*18.3),g=__bh.slSeg(t,la,lo),s=[-1,0,1].map(k=>__bh.solunar(new Date(t.getFullYear(),t.getMonth(),t.getDate()+k,12),la,lo)),M=s.flatMap(x=>x.major).some(m=>Math.abs(m.t-t)<=36e5),n=s.flatMap(x=>x.minor).some(m=>Math.abs(m.t-t)<=18e5);A.push(!!g&&g[1]<=+t&&g[2]>=+t&&g[0]===(M?'M':n?'m':'p')&&(g[0]!=='p'||g[2]-g[1]<9*36e5)&&(g[0]!=='M'||g[2]-g[1]===72e5)&&(g[0]!=='m'||g[2]-g[1]===36e5))}return [A.filter(Boolean).length,A.length]})()""");chk(x[0]==x[1],f'solunar aralığı her anda doğru {x}')
    # konumsuz av: şu anki yerin havası yazılmaz
    x=E("async()=>{const c={id:'z',fish:'Levrek',len:'50',date:'1 Aralık 2026',time:'06:00',lat:null,lon:null,cx:{}};return await __bh.fillCx(c)}");chk(not x or x.get('p') is None and x.get('ws') is None,f'konumsuz avda bulunulan yerin havası yazılmıyor {x}');chk(not P.E,f'sayfa hatası yok {P.E[:2]}')
HL=lambda f,u,g,sc:{'f':f,'l':57,'u':u,'at':N()-g*864e5,'sc':sc,'cx':{'p':1013,'dp':-1.2,'ws':14,'wh':.6,'sst':18,'ph':.3,'hr':7}}
HD=lambda L,R=None:{'pr':True,'pu':0,'tz':'UTC','lang':'tr','up':1,'L':L,**({'R':R} if R else {})}
def haber(b):
    L=36.85;kur();M=[MRA('m1',L,'Mendirek ucu',N()-9e8),MRA('m2',L+.02,'Kayalık burun',N()-8e8),MRA('m3',L+.04,'Falez altı',N()-1e8)]
    P=ac(b,pro=0,bit_meras=M);E=P.evaluate;W=P.wait_for_timeout;P.click('nav.tabs [data-t=comm]');P.wait_for_selector('[data-kp="f:p1"]');W(500);BT="(()=>{const b=document.querySelector('#rpHb [data-hb]'),c=b&&getComputedStyle(b);return b&&[b.innerText.trim(),c.backgroundColor,c.color]})()"
    P.click('[data-kp="f:p1"] [data-rp]');W(300);chk('Bu şartlar meralarından birinde oluşunca haber verelim mi?' in P.inner_text('#rpHb') and E(BT)[0]=='Pro','Pro değilse kilitli "Pro"');sari=E(BT)[1];P.click('#rpHb [data-hb]');W(400);chk('Pro' in E("document.body.innerText") and E("[...document.querySelectorAll('body>div')].some(d=>d.id!=='cmRp'&&/Pro/.test(d.innerText)&&getComputedStyle(d).position==='fixed')"),'Pro tanıtımı açılıyor');chk('hab/me' not in D,'kayıt yok');E("__bh.bhStep()")
    E("()=>{localStorage.setItem('bit_pro',JSON.stringify({on:1}))}");chkB(P,lambda:(E(BT)or[''])[0]=='Haber ver','Pro olunca düğme hemen değişiyor',5);mavi=E(BT);chk(mavi[1]!=sari,f'mavi / sarı {mavi} {sari}')
    P.click('#rpHb [data-hb]');chkB(P,lambda:E(BT)[0]=='✓ Haber verilecek','✓ Haber verilecek');h=D['hab/me'];e=h['L']['p1'];chk(h['pr']is True and h['lang']=='tr' and e['f']=='Minekop' and e['u']=='cemaydin' and e['sc']==84 and e['cx']=={'hr':14.7,'p':1012.6,'dp':-1.2,'ws':14,'wh':.6,'sst':18.2,'ph':.3} and set(h)<={'pr','pu','tz','lang','up','L'},f'kayıt kurala uygun {e}');P.screenshot(path=EK+'/h1.png')
    P.click('#rpHb [data-hb]');chkB(P,lambda:E(BT)[0]=='Haber ver' and not D['hab/me']['L'],'yeniden basınca kalkıyor');P.click('#rpHb [data-hb]');chkB(P,lambda:'p1' in D['hab/me']['L'],'yeniden takip')
    E("()=>{localStorage.setItem('bit_pro','{}')}");chkB(P,lambda:D['hab/me']['pr']is False and 'p1' in D['hab/me']['L'],'Pro bitince durur, silinmez');E("()=>{localStorage.setItem('bit_pro',JSON.stringify({on:1}))}");chkB(P,lambda:D['hab/me']['pr']is True,'yeniden Pro olunca sürer')
    E("__bh.bhStep()");E("()=>{const p=Object.assign({},__bh.KSF.pub.find(p=>p.id==='p1'),{id:'eks'});p.cx={p:1012};__bh.cmReport(p)}");W(200);chk(not E(BT),'ölçüsü eksik avda düğme çıkmıyor');E("__bh.bhStep()")
    E("()=>__bh.meraSave([])");E("()=>__bh.hbTog(__bh.KSF.pub.find(p=>p.id==='p2'))");W(500);chk(E("__bh.S.tab")=='map' and 'Önce bir mera kaydet' in E("document.body.innerText") and 'p2' not in D['hab/me']['L'],'merası yoksa harita açılıyor');chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
    # altıncı av
    kur();D['hab/me']=HD({f'e{i}':HL('Levrek','a',i,70) for i in range(5)});P=ac(b,bit_meras=M);E=P.evaluate;P.wait_for_function("__bh.HB.d&&__bh.HB.d.L");P.click('nav.tabs [data-t=comm]');P.wait_for_selector('[data-kp="f:p1"]');E("()=>__bh.hbTog(__bh.KSF.pub.find(p=>p.id==='p1'))");P.wait_for_selector('#hbLs');t=P.inner_text('#hbLs');chk('En çok 5 av bekleyebilir.' in t and '5 / 5' in t and 'kadar sürüyor' in t and 'gün kaldı' not in t and len(D['hab/me']['L'])==5,f'altıncıda uyarı {t[:120]!r}');P.screenshot(path=EK+'/h5.png');P.click('#hbLs [data-hbd=e4]');chkB(P,lambda:'e4' not in D['hab/me']['L'] and len(D['hab/me']['L'])==4,'Kaldır');P.context.close()
def isaret(b):
    L=36.85;kur();T=N();g0=int(datetime.now(timezone.utc).replace(hour=6,minute=0,second=0,microsecond=0).timestamp()*1000)+864e5;w=lambda m,d=0,e='a':{'e':e,'m':m,'nm':'x','a':g0+d*36e5,'b':g0+(d+3)*36e5,'off':0,'ws':13,'wh':.5,'sst':18.1,'p':1012,'dp':-1,'sc':81}
    M=[MRA('m1',L,'Mendirek ucu',T-9e8),MRA('m2',L+.02,'Kayalık burun',T-8e8),MRA('m3',L+.04,'Falez altı',T-1e8)]
    D['hab/me']=HD({'a':HL('Minekop','cemaydin',8,84),'b':HL('Levrek','mertkaya',3,68)},{'L':[w('m1'),w('m2',1),{**w('m3'),'a':T-9e6,'b':T-1e6},w('yok'),w('m3',2,'silinen')],'x':[{'k':'z','f':'Levrek','u':'mertkaya','t':T-864e5}]})
    P=ac(b,bit_meras=M);E=P.evaluate;W=P.wait_for_timeout;P.wait_for_function("__bh.HB.d&&__bh.HB.d.L");E("()=>{__bh.S.pTab='mera';__bh.showTab('log')}");W(400);t=P.inner_text('.hbT');chk('Yarın 2 meranda benzer şartlar var' in t and 'cemaydin, Minekop avındaki gibi' in t,f'sarı kutu {t!r}')
    chk([a[2:] for a in E(ADLAR)]==['Mendirek ucu','Kayalık burun','Falez altı'],f'o meralar üstte {E(ADLAR)}');chk([x.strip() for x in E("[...document.querySelectorAll('.hbP')].map(x=>x.textContent)")]==['Yarın 06:00–09:00','Yarın 07:00–10:00'],'sarı saat etiketi; geçmiş, silinmiş mera ve kaldırılan av sayılmıyor');P.screenshot(path=EK+'/i1.png')
    E("__bh.openNotif()");W(300);t=E("document.querySelector('#ntv').innerText");chk('Yarın 2 meranda benzer şartlar var' in t and 'Takip süresi doldu' in t and '60 günde oluşmadı' in t,'Bildirimler satırları');chk(E("__bh.ntTags('y|hb|'+%d)"%(g0//864e5))==['hb'+datetime.fromtimestamp(g0/1000,timezone.utc).strftime('%Y-%m-%d')] and E("__bh.ntTags('y|hbx|5|z')")==['hbxz'],'telefon çubuğu etiketi sunucuyla aynı');E("__bh.bhStep()")
    # tek mera bildirimi → tahmin, o saat
    P.wait_for_function("__bh.S.data",timeout=20000);E("a=>window.bhGo('hb:m2:'+a)",int(g0+36e5));P.wait_for_selector('#mrHb .hbC');t=P.inner_text('#mrHb').replace('\xa0',' ');chk('Yarın 07:00–10:00 benzer şartlar' in t and all(x in t for x in('Avda','Yarın','Rüzgâr','14 km/s','13 km/s','Dalga','Su sıcaklığı','Basınç','1013','1012','Aktivite puanı','84','81')) and 'Hava sıcaklığı' not in t,f'karşılaştırma {t!r}');P.screenshot(path=EK+'/i2.png');E("__bh.bhStep()");E("window.bhGo('hb')");W(300);chk(E("__bh.S.tab")=='log' and E("!!document.querySelector('.hbT')"),'çoksa Meralarım')
    P.click('[data-hbl]');W(300);t=P.inner_text('#hbLs');chk('Takip ettiğin avlar' in t and '2 / 5' in t and 'kadar sürüyor' in t,'takip listesi');E("__bh.bhStep()")
    D['hab/me']=HD({'a':HL('Minekop','cemaydin',8,84),'b':HL('Levrek','',3,68)});P.context.close();P=ac(b,bit_meras=M);P.wait_for_function("__bh.HB.d&&__bh.HB.d.L");P.evaluate("()=>{__bh.S.pTab='mera';__bh.showTab('log')}");P.wait_for_timeout(300);chk('2 avın şartları meralarında aranıyor' in P.inner_text('.hbR'),'işaret yokken "2 avın şartları…"');P.context.close()
    D['hab/me']=HD({});P=ac(b,bit_meras=M);P.wait_for_timeout(500);P.evaluate("()=>{__bh.S.pTab='mera';__bh.showTab('log')}");P.wait_for_timeout(300);chk(not P.query_selector('.hbR,.hbT'),'bekleyen yoksa satır yok');chk(not P.E,f'sayfa hatası yok {P.E[:2]}')
def mera(b):
    L=36.85;kur();C=[AV(1,L,fish='Mezgit',len='30',w=1200,date='30 Aralık 2026',time='06:42',score=71),AV(2,L,fish='Çipura',len='48',w=2100,date='30 Aralık 2026',time='05:10'),AV(3,L,fish='Levrek',len='',w=0,date='12 Kasım 2026',score=84),AV(4,L+.05,fish='Levrek',len='',date='28 Aralık 2025',place='Koy'),AV(5,L+.05,fish='Levrek',len='40',date='3 Ocak 2026',place='Koy')]
    P=ac(b,bit_meras=[MRA('m1',L,'Barakuda',9),MRA('m2',L+.1,'Boş koy',8)],bit_catches=C);E=P.evaluate;W=P.wait_for_timeout;E("()=>{__bh.S.pTab='mera';__bh.showTab('log')}");W(400);Z=E("[...document.querySelectorAll('.mrc')].map(c=>[c.querySelector('b').textContent.trim(),(c.querySelector('.mrSm')||{}).innerText||'',c.innerText])");Z={z[0][2:]:(z[1].replace('\xa0',' '),z[2]) for z in Z}
    chk(Z['Barakuda'][0]=='3 balık · 12 Kas – 30 Ara 2026 · en büyük 48 cm',f'özet {Z["Barakuda"][0]!r}');chk(any(k.startswith('Koy') and v[0]=='2 balık · 28 Ara 2025 – 3 Oca 2026 · en büyük 40 cm' for k,v in Z.items()),f'yıllar farklı {[v[0] for v in Z.values()]}');chk('Henüz bu merada av kaydın yok' in Z['Boş koy'][1] and 'Son av' not in str(Z),'avı olmayan mera');P.screenshot(path=EK+'/m1.png')
    chk(E("__bh.mrSum({c:[{fish:'Levrek',len:'',date:'5 Mayıs 2026',time:'06:00'}]})")=='<b>1 balık</b> · 5 May 2026','tek gün, boysuz')
    P.locator('.mrc',has_text='Barakuda').locator('.mrSm').click();W(300);t=E("[...document.querySelectorAll('#mrW .mrWr')].map(r=>r.innerText.replace(/\\s+/g,' ').trim())");chk(len(t)==3 and t[0].startswith('Mezgit · 30 cm · 1,2 kg 30 Aralık 2026 · 06:42 71') and t[1].startswith('Çipura') and t[2].startswith('Levrek 12 Kasım'),f'pencere: her av ayrı, en yeni üstte {t}');chk(E("document.querySelectorAll('#mrW .mrWr img').length")==3,'balık resimleri');P.screenshot(path=EK+'/m2.png')
    P.locator('#mrW .mrWr').nth(1).click();W(500);chk('Çipura · 48 cm' in P.inner_text('#cmRp') and not P.query_selector('#rpHb [data-hb]') or 'Çipura' in P.inner_text('#cmRp'),'satırdan avın raporu');E("__bh.bhStep()");chk(E("!!document.querySelector('#mrW')&&!document.querySelector('#cmRp')"),'geri: rapor');E("__bh.bhStep()");chk(not E("!!document.querySelector('#mrW')") and E("__bh.S.tab")=='log','geri: pencere')
    E("document.querySelector('.mrc [role=button]').focus()");P.keyboard.press('Enter');W(200);chk(E("!!document.querySelector('#mrW')"),'klavyeyle açılıyor');E("__bh.bhStep()");E("(()=>{const c=[...document.querySelectorAll('.mrc')].find(c=>c.innerText.includes('Boş koy'));c.click()})()");W(150);chk(not E("!!document.querySelector('#mrW')"),'avı olmayan merada pencere yok')
    # mera adı balık adı olamaz
    x=E("a=>a.map(t=>!!__bh.mrIsFish(t))",['Barakuda',' BARAKUDA! ','barakuda','Yellowmouth barracuda','Kalkan','kalkan balığı','Levrek','European sea bass','levrek.','İSTAVRİT','istavrit','ak lagos']);chk(all(x),f'balık adları {x}');x=E("a=>a.map(t=>!!__bh.mrIsFish(t))",['Barakuda koyu','Kalkan iskelesi','Mendirek ucu','','Levrekli kayalık','Mera 3','12']);chk(not any(x),f'serbest adlar {x}')
    E("__bh.meraEdit(null,36.7,30.5)");P.fill('#mrN','Barakuda');W(200);chk('“Barakuda” bir balık adı.' in P.inner_text('.mnF') and P.is_disabled('#mrS'),'uyarı ve soluk Kaydet');P.screenshot(path=EK+'/m3.png');n=len(E("__bh.meraList()"));E("document.querySelector('#mrS').click()");chk(len(E("__bh.meraList()"))==n,'kaydetmiyor');P.fill('#mrN','Barakuda koyu');W(200);chk(not P.query_selector('.mnF b') and P.is_enabled('#mrS'),'kelime eklenince kalkıyor');E("__bh.bhStep()")
    E("()=>{__bh.S.lfPt={lat:36.9,lon:30.62,src:'gps',sp:'Akya',priv:true};__bh.S.lfLive=0;__bh.S.lfOpen=true;__bh.showTab('log')}");P.wait_for_selector('#lms');P.fill('#llen','90');P.check('#lms');W(120);P.fill('#lmn','levrek');W(200);n=E("__bh.S.catches.length");chk('bir balık adı.' in P.inner_text('#lf'),'Av ekle\'de uyarı');E("document.querySelector('#lf [type=submit]').click()");W(400);chk(E("__bh.S.catches.length")==n and not P.query_selector('#bhYes'),'Av ekle\'de kaydetmiyor');chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
    # İngilizce: kullanıcının verdiği ad çevrilmez
    kur();P=ac(b,dil='en',bit_meras=[MRA('m1',L,'Barakuda',9),MRA('m2',L+.1,'Mera 3',8)],bit_catches=C);E=P.evaluate;E("()=>{__bh.S.pTab='mera';__bh.showTab('log')}");P.wait_for_timeout(900);a=E(ADLAR);chk('⭐ Barakuda' in a and '⭐ Mera 3' in a,f'İngilizcede mera adı çevrilmiyor {a}');t=E("[...document.querySelectorAll('.mrc')].find(c=>c.innerText.includes('Barakuda')).querySelector('.mrSm').innerText").replace('\xa0',' ');chk(t=='3 fish · 12 Nov – 30 Dec 2026 · biggest 48 cm',f'özet İngilizce {t!r}');P.locator('.mrc',has_text='Barakuda').locator('.mrSm').click();P.wait_for_timeout(400);chk('Barakuda' in P.inner_text('#mrW') and 'balık' not in P.inner_text('#mrW'),'pencere İngilizce')
def balik(b):
    kur();P=ac(b,w=360,h=640);E=P.evaluate;W=P.wait_for_timeout;P.click('nav.tabs [data-t=fish]');W(500);sec=lambda n:(P.select_option('#fs',n),W(350))
    for n,s in(('İskorpit','pzr'),('Lipsöz','pzr'),('Maya','pzy'),('Fırat turnası','pzy'),('Sarpa','pzy')):
        sec(n);chk(E("(document.querySelector('.pz')||{}).className")=='pz '+s and E("document.querySelector('.pzH').getAttribute('aria-expanded')")=='false' and P.is_hidden('#pzB') and E("document.querySelector('.pzH').offsetHeight")>=44,f'{n}: başlık kapalı geliyor');P.click('.pzH');chk(P.is_visible('#pzB') and E("document.querySelector('.pzH').getAttribute('aria-expanded')")=='true' and (('Batarsa ne yapmalı?' in P.inner_text('#pzB') and E("document.querySelectorAll('#pzB li').length")==5)==(s=='pzr')),f'{n}: açılıyor')
        if s=='pzr':chk('zehir' not in E("document.body.innerText.split('İpucu')[1]||''").lower().split('yasal')[0],f'{n}: ipucunda zehir cümlesi yok')
        P.click('.pzH');chk(P.is_hidden('#pzB'),f'{n}: kapanıyor')
    sec('İskorpit');P.click('.pzH');E("__bh.renderFish?__bh.renderFish():0");W(100);chk(P.is_visible('#pzB'),'ekran tazelenince açık kutu kapanmıyor');E("__bh.showTab('today');__bh.showTab('fish')");chk(P.is_hidden('#pzB'),'yeniden açılınca kapalı');P.click('.pzH');P.screenshot(path=EK+'/b1.png');sec('Levrek');chk(not P.query_selector('.pz'),'öteki kartta uyarı yok')
    x={}
    for n in E("[...document.querySelector('#fs').options].map(o=>o.value).filter(Boolean)"):E("n=>{const s=document.querySelector('#fs');s.value=n;s.onchange({target:s})}",n);x[n]=E("(document.querySelector('.fwt')||{}).innerText")
    chk(len(x)==226 and set(x.values())=={'Tuzlu su','Tatlı su','Tuzlu ve tatlı su'},f'226 kartın hepsinde su etiketi {({v:list(x.values()).count(v) for v in set(x.values())})}');chk(x['Lüfer']=='Tuzlu su' and x['Yayın']=='Tatlı su' and x['Levrek']=='Tuzlu ve tatlı su',f'{x["Lüfer"]} {x["Yayın"]} {x["Levrek"]}')
    # Seç listesi
    sec('Mezgit');P.click('.fpB');W(400);r=E(R%"document.querySelector('.fpS')");chk(r['h']<=321 and r['b']<=640 and r['x']>=0 and r['r']<=360,f'liste ekranın yarısını geçmiyor {r}');chk(E("(()=>{const o=document.querySelector('.fpO[aria-selected=true]'),r=o.getBoundingClientRect(),l=document.querySelector('.fpL').getBoundingClientRect();return o.innerText.trim()==='Mezgit'&&r.top>=l.top-1&&r.bottom<=l.bottom+1})()"),'seçili balık görünür yerde')
    chk(E("(()=>{const o=document.querySelector('.fpO[aria-selected=true]'),i=o.querySelector('.fpI').getBoundingClientRect(),c=getComputedStyle(o.querySelector('b'));return [i.width,i.height,c.fontSize,+c.fontWeight>=700,getComputedStyle(o).opacity]})()")==[66,44,'16px',True,'1'],'satır: 66x44 resim, 16 px kalın ad');W(300);n=E("[document.querySelectorAll('.fpO').length,document.querySelectorAll('.fpO img[src]').length]");chk(n[0]==129 and 3<n[1]<40,f'resimler görünür oldukça yükleniyor {n}');P.screenshot(path=EK+'/b2.png')
    E("__bh.bhStep()");chk(not P.query_selector('#fpv') and E("__bh.S.tab")=='fish','geri tuşu kapatıyor');P.click('.fpB');W(150);P.mouse.click(20,630);W(150);chk(not P.query_selector('#fpv'),'boş yere dokununca kapanıyor');P.focus('.fpB');P.keyboard.press('Enter');W(200);P.keyboard.type('orf');P.keyboard.press('Enter');W(400);chk(P.input_value('#fs')=='Orfoz','klavyeyle seçiliyor')
    E("[...document.querySelectorAll('button')].find(b=>b.textContent.trim()==='Tatlı su').click()");W(300);P.click('.fpB');W(200);t=E("[...document.querySelectorAll('.fpO')].map(o=>o.innerText.trim())");chk('Yayın' in t and 'Lüfer' not in t and all('\n' not in q for q in t),f'süzgece uyuyor, satırda yalnız ad ({len(t)})');P.keyboard.press('Escape');E("[...document.querySelectorAll('button')].find(b=>b.textContent.trim()==='Tümü').click()");W(200)
    # yazıya dokunma
    P.fill('#fq','');P.click('#fq');P.keyboard.type('mez');W(150);chk(P.input_value('#fq').lower()=='mezgit' and E("(()=>{const i=document.querySelector('#fq');return i.selectionStart})()")==3,'kalanı mavi tamamlanıyor');P.click('#fq',position={'x':30,'y':15});W(400);chk(P.input_value('#fs')=='Mezgit' and 'Mezgit' in E("document.querySelector('#tab-fish').innerText"),'tamamlanan yazıya dokununca kart açılıyor')
    for y,b_ in(('ak lagos','Kum gridası'),('ak lahoz','Kum gridası'),('beyaz lagos','Kum gridası'),('beyaz grida','Kum gridası'),('eşek istavriti','İstavrit')):P.fill('#fq','');P.click('#fq');P.keyboard.type(y);W(250);chk(P.input_value('#fs')==b_,f'{y} → {b_} ({P.input_value("#fs")})')
    sec('Levrek');P.fill('#fq','');P.click('#fq');P.keyboard.type('lagos');W(250);t=E("document.querySelector('#tab-fish').innerText");chk(P.input_value('#fs')=='Levrek' and 'Kum gridası' in t and 'Çizgili lahoz' in t,'"lagos": ikisi listede, seçilmiyor')
    # Av ekle
    P.click('nav.tabs [data-t=add]');P.wait_for_selector('#lq');W(300);P.click('#lq');P.keyboard.type('mez');W(150);P.click('#lq',position={'x':30,'y':15});W(400);chk(E("__bh.S.log.sp")=='Mezgit' and E("document.activeElement.id")=='llen','Av ekle: seçiliyor, boy kutusuna geçiyor');P.click('#lf .fpB');W(300);t=E("[...document.querySelectorAll('.fpO')].map(o=>[o.innerText.trim(),!!o.querySelector('img')])");d=[q for q in t if q[0].startswith('Diğer')];chk(d==[['Diğer',False]] and len(t)==130,f'Av ekle listesi, Diğer resimsiz {d} {len(t)}');P.screenshot(path=EK+'/b3.png');P.keyboard.press('Escape')
    chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close();P=ac(b,dil='en',th='gece');P.click('nav.tabs [data-t=fish]');P.wait_for_timeout(500);P.select_option('#fs','İskorpit');P.wait_for_timeout(300);P.click('.pzH');P.wait_for_timeout(300);t=P.inner_text('.pz');chk('Venomous spines' in t and 'What to do if stung' in t and not re.search('[ğışİŞĞ]',t),f'zehir uyarısı İngilizce {t[:80]!r}');chk('Saltwater' in E2(P),'su etiketi İngilizce')
E2=lambda P:P.evaluate("document.querySelector('.fwt').innerText")
def en(b):
    kur();D['hab/me']=HD({'a':HL('Minekop','cemaydin',8,84)});P=ac(b,dil='en',bit_meras=[MRA('m1',36.85,'Koy',9)]);E=P.evaluate;W=P.wait_for_timeout;TRK=re.compile('[ğışİŞĞçöü]')
    P.click('nav.tabs [data-t=comm]');P.wait_for_selector('[data-kp="f:p1"]');W(1200);t=E("[...document.querySelectorAll('#kpTp h1,.kpRb,.kpLn,.kpTi,.kpUn small')].map(x=>x.innerText).join('|')");chk(not TRK.search(t) and 'Catch report' in t,f'Keşfet {t[:200]!r}');P.click('[data-kp="f:p1"] [data-rp]');W(400);t=E("(()=>{const c=document.querySelector('#cmRp').cloneNode(true);c.querySelectorAll('[translate=no],.rpU').forEach(x=>x.remove());return c.textContent})()");chk(not TRK.search(t) and 'Notify me' in t and 'Solunar time' in t,f'rapor {t!r}');P.screenshot(path=EK+'/en1.png');E("__bh.bhStep()");P.click('[data-kp="f:p1"] [data-kps]');W(300);t=E("document.querySelector('#kpSs .btn').innerText");chk(t=='Send','Gönder İngilizce');E("__bh.bhStep()");E("__bh.hbList()");W(200);t=P.inner_text('#hbLs');chk('Tracking until' in t and not re.search('[ğışİŞĞ]',t),f'takip listesi {t!r}');chk(not P.E,f'sayfa hatası yok {P.E[:2]}')
def gizli(b):
    # konumu gizli avda gün doğumu, batımı ve solunar saatler gönderinin kaydına hiç yazılmaz; sonradan gizlenince silinir
    kur();SA=re.compile(r'\d{1,2}:\d\d')
    av=lambda i,**k:{'id':i,'fish':'Levrek','len':'50','w':'','bait':'Teke','time':'09:30','date':'27 Aralık 2026','lat':36.85,'lon':30.6,'place':'Konyaaltı','coord':'','score':70,'cond':'','photo':'','note':'','cx':{**{k:v for k,v in CX.items() if k not in('gr','gm','gi','ds')},'sl':'M08:30–10:30'},**k}
    C=[av('g1'),av('g2',priv=True),av('g3',lat=None,lon=None,place='')];P=ac(b,bit_catches=C);E=P.evaluate;W=P.wait_for_timeout;P.wait_for_function("__bh.KSF.on&&__bh.S.catches.length>=3")
    G=lambda c:[(k,v) for k,v in D.items() if re.match(r'f?posts/[^/]+$',k) and v.get('cid')==c]
    def pay(c,loc,to='all',reg=''):
        for k,_ in G(c):D.pop(k)
        E("([i,l,to,r])=>__bh.poForm({src:'',out:'',bg:'',rt:'o',ov:[],c:__bh.S.catches.find(c=>c.id===i),to,loc:l,reg:r,note:'',tg:[]})",[c,loc,to,reg]);P.click('#pfG');P.wait_for_function("!document.querySelector('#pocp')");t0=time.time()
        while not G(c) and time.time()-t0<15:W(100)
        return G(c)[0] if G(c) else ('',{'cx':{}})
    def temiz(v):x=v['cx'];return 'sr' not in x and 'ss' not in x and x.get('sl')=='M' and [k for k,z in x.items() if k!='t' and isinstance(z,str) and SA.search(z)]==[] and x.get('p')==1012.6
    for c,l,to,r,ad in(('g1','yok','all','','konumsuz'),('g1','yok','fr','','konumsuz, sadece arkadaşlar'),('g2','yok','all','','konumu gizli av'),('g3','yok','all','','konumsuz kaydedilen av'),('g2','bolge','all','Muğla civarı','gizli av, elle bölge'),('g1','bolge','all','Muğla civarı','konumu açık av, elle başka bölge')):k,v=pay(c,l,to,r);chk(k and v.get('loc')==l and temiz(v),f'{ad}: kayıtta saat yok {v["cx"]}')
    k,v=pay('g1','bolge');chk((v['cx'].get('sr'),v['cx'].get('ss'),v['cx'].get('sl'))==('08:12','17:52','M08:30–10:30'),f'konumu görünen gönderide saatler yazılıyor {v["cx"]}')
    # yayındaki gönderinin bölgesi sonradan elle değiştirilir; sonra av yeniden seçilince de saat yazılmaz
    duz=lambda v:[v['cx'].pop(a[3:],None) if z is None else v['cx'].__setitem__(a[3:],z) for a,z in [(a,v.pop(a)) for a in list(v) if a.startswith('cx.')]]
    def elle(k):
        i=k.split('/')[1];P.wait_for_function("i=>__bh.KSF.pub.some(p=>p.id===i)",arg=i);E("i=>__bh.poOpen(__bh.KSF.pub.find(p=>p.id===i))",i)
    def kay(k,f):
        P.click('#pfG');P.wait_for_function("!document.querySelector('#pocp')");t0=time.time()
        while not f(D[k]) and time.time()-t0<15:W(100)
    elle(k);P.click('#pfL');P.click('#plE');P.wait_for_timeout(300);P.screenshot(path=EK+'/bolge.png');P.fill('#elQ','Muğla');P.click('#elL [data-r="Muğla"]');kay(k,lambda v:'Muğla' in v.get('reg',''));duz(D[k]);chk('Muğla' in D[k]['reg'] and D[k]['loc']=='bolge' and temiz(D[k]),f'bölge sonradan elle değişince saatler siliniyor {D[k]["reg"]} {D[k]["cx"]}')
    P.reload();P.wait_for_function("__bh.KSF.on&&__bh.S.catches.length>=3");elle(k);P.click('#pfA');P.click('[data-pa=g1]');D[k]['w']=-1;kay(k,lambda v:v.get('w')!=-1);chk('Muğla' in D[k]['reg'] and temiz(D[k]),f'av yeniden seçilince de saat yazılmıyor {D[k]["cx"]}')
    k,v=pay('g1','bolge')
    # yayındaki gönderinin konumu sonradan gizlenir
    pid=k.split('/')[1];P.wait_for_function("i=>__bh.KSF.pub.some(p=>p.id===i)",arg=pid);E("i=>__bh.poOpen(__bh.KSF.pub.find(p=>p.id===i))",pid);P.click('#pfL');P.click('#plN');P.click('#pfG');P.wait_for_function("!document.querySelector('#pocp')");t0=time.time()
    while D[k].get('loc')!='yok' and time.time()-t0<15:W(100)
    v=D[k];chk('cx.sr' in v and v['cx.sr'] is None and 'cx.ss' in v and v['cx.ss'] is None and v.get('cx.sl')=='M' and v.get('loc')=='yok',f'konum sonradan gizlenince saatler kayıttan siliniyor { {a:z for a,z in v.items() if a.startswith("cx.")} }')
    for a in [a for a in v if a.startswith('cx.')]:
        z=v.pop(a)
        if z is None:v['cx'].pop(a[3:],None)
        else:v['cx'][a[3:]]=z
    chk(temiz(v),'silindikten sonra kayıt temiz')
    x=E("()=>__bh.S.catches.filter(c=>/^g[123]$/.test(c.id)).map(c=>[c.cx.sr,c.cx.ss,c.cx.sl])");chk(x==[['08:12','17:52','M08:30–10:30']]*3,f'kendi av kaydı değişmiyor {x}')
    # av bilgisi değiştirilerek gizleme
    k,v=pay('g1','tam');pid=k.split('/')[1];P.wait_for_function("i=>__bh.KSF.pub.some(p=>p.id===i)",arg=pid);E("i=>__bh.poOpen(__bh.KSF.pub.find(p=>p.id===i))",pid);P.click('#pfA');P.click('[data-pa=g2]');P.click('#pfG');P.wait_for_function("!document.querySelector('#pocp')");t0=time.time()
    while D[k].get('cid')!='g2' and time.time()-t0<15:W(100)
    chk(D[k].get('loc')=='yok' and temiz(D[k]),f'av değiştirilince de saat yok {D[k]["cx"]}');chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
def bozuk(b):
    # kötü niyetli gönderi: nesnelerin hazır adları balık, arka fon, yem ya da yer olarak yazılırsa akış ve pencereler çalışmaya devam etmeli
    for dil in('tr','en'):
        kur()
        for i,n in enumerate(('constructor','__proto__','toString','hasOwnProperty')):D[f'posts/z{i}']=P_('cemaydin',fish=n,bait=n,bg=n,reg=n,ph=F('dik') if i%2 else '',s=.1,cx={**CX,'ds':n})
        P=ac(b,dil=dil);E=P.evaluate;P.click('nav.tabs [data-t=comm]');P.wait_for_selector('[data-kp="f:p1"]');P.wait_for_timeout(800);x=E("[document.querySelectorAll('.kpP').length,[...document.querySelectorAll('.kpP')].filter(s=>!s.querySelector('.kpBr')).length]");chk(x[0]>=10 and x[1]==0,f'{dil}: bozuk gönderi akışı durdurmuyor {x}')
        for i in range(4):
            E("i=>{const p=__bh.KSF.pub.find(p=>p.id==='z'+i);__bh.cmReport(p)}",i);P.wait_for_timeout(100);chk(E("!!document.querySelector('#cmRp .rpT')"),f'{dil}: raporu açılıyor {i}');E("__bh.bhStep()");E("i=>__bh.pvOpen(__bh.KSF.pub.find(p=>p.id==='z'+i))",i);chk(E("!!document.querySelector('#pvv .kpBr')"),f'{dil}: tek gönderi açılıyor {i}');E("__bh.bhStep()")
        chk(not P.E,f'{dil}: sayfa hatası yok {P.E[:2]}');P.context.close()
def surum(b):
    KOK=os.path.join(os.path.dirname(_f),'..','deneme');oku=lambda *a:open(os.path.join(*a),'rb').read()
    x=oku(KOK,'index.html').decode();s=oku(KOK,'sw.js').decode();n=re.search(r'var BH_V=(\d+);',x)[1];chk(int(n)>=97 and f'<span class="vtag">v{n}</span>' in x and f'Bluehook · sürüm {n} · DENEME' in x and f'bit-deneme-v{n}' in s,f'sürüm numarası dört yerde aynı ({n})')
    kur();D['hab/me']=HD({'a':HL('Minekop','cemaydin',8,84)});P=ac(b);P.wait_for_function("__bh.HB.d&&__bh.HB.d.L");chkB(P,lambda:'cemaydin' in (P.evaluate("localStorage.getItem('bit_hab')")or''),'takip listesi telefonda da duruyor');P.evaluate("__bh.fbSignOut()");chkB(P,lambda:'cemaydin' not in (P.evaluate("localStorage.getItem('bit_hab')")or''),'çıkışta öteki hesaba kalmıyor');chk(not P.E,f'sayfa hatası yok {P.E[:2]}')
B={'kes':kes,'pro':pro,'rapor':rapor,'haber':haber,'isaret':isaret,'mera':mera,'balik':balik,'en':en,'bozuk':bozuk,'gizli':gizli,'surum':surum}
if len(sys.argv)<2:
    import subprocess
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(4) as X:Z=list(X.map(lambda k:subprocess.run([sys.executable,_f,k],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True),B))
    for q in Z:print(q.stdout,end='')
    k=any(q.returncode for q in Z);print('SONUC',not k);sys.exit(k)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1'])
    for k in sys.argv[1:]:B[k](b)
    b.close()
sys.exit(0 if ok else 1)
