# v89: hikaye katmanları, etiket balonu, + düğmesi, kırpma, gönderi düzenleme, paylaşma ekranı, Bildirimler, istek geri alma: python3 testler/test_v89.py [bölüm…]
import os, re, sys, functools, http.server, threading
from playwright.sync_api import sync_playwright
BU=os.path.dirname(os.path.abspath(__file__));KOK=os.path.join(BU,'..','deneme');EK=os.environ.get('EK','/tmp/v89');os.makedirs(EK,exist_ok=True)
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
def hikaye(yeni):
    pg=yeni(412,915);E=pg.evaluate;W=pg.wait_for_timeout;sc=lambda n:pg.screenshot(path=f'{EK}/{n}.png')
    g=E(FOTO%'minekop')
    chk(E("!!document.querySelector('.stMeW .stNew')"),'yayında hikaye varken halkada + var');b=E("(()=>{const n=document.querySelector('.stNew'),c=getComputedStyle(n),r=n.getBoundingClientRect();return [r.width,r.height,c.borderColor,c.backgroundColor]})()");chk(b[:2]==[22,22] and b[3]=='rgb(47, 127, 216)',f'+ 22 px, mavi {b[3]}');sc('h1_halka')
    with pg.expect_file_chooser() as fc:pg.click('.stNew')
    fc.value.set_files(FO);W(700);chk(E("!!document.querySelector('#sted')"),'+ yeni hikaye başlatıyor');pg.click('.seX');W(150)
    pg.click('[data-stme]');W(300);chk('Hikayen' in E("document.querySelector('#stv').innerText"),'halka mevcut hikayeyi açıyor');pg.click('#stX')
    # düzenleme düğmeleri
    pg.evaluate("g=>__bh.stEdit({ph:g})",g);W(300);chk(all(x=='none' for x in E("[...document.querySelectorAll('.seT span')].map(n=>getComputedStyle(n).display)")) and E("[...document.querySelectorAll('.seT')].map(n=>n.getAttribute('aria-label')).join()")=='Yazı,Konum,Etiketle,Arka fon','düğmelerde yalnız işaret var, aria-label duruyor')
    c=E("['.seX','.seT i'].map(q=>{const c=getComputedStyle(document.querySelector(q));return c.backgroundColor+c.borderTopColor}).join()");chk(c.count('rgba(8, 18, 30, 0.72)')==2 and c.count('rgba(255, 255, 255, 0.45)')==2,'düğme zemini ve çerçevesi');sc('h2_duzenle')
    # bütün ekranda sürükleme
    pg.click('#seA');W(150);pg.fill('#etT','Rastgele');pg.click('#etG');W(150);X=E(KUTU('#sted .sgX'));q=E(KUTU('#sted .ovt'));chk(X['y']>40,f"uzun ekranda üstte boşluk var ({round(X['y'])} px)")
    pg.mouse.move(q['cx'],q['cy']);pg.mouse.down();pg.mouse.move(q['cx'],300,steps=4);pg.mouse.move(q['cx'],30,steps=4);y=E(KUTU('#sted .ovt'))['cy'];chk(abs(y-30)<4,f'yazı en üste kadar geliyor {round(y)}');sc('h3_ust');pg.mouse.up();W(200)
    y=E(KUTU('#sted .ovt'));chk(-1<=y['y']<=12,f"v90: bırakılan yerde, en üstte kalıyor {round(y['y'])}");py=E("document.querySelector('#sted')._o.ov[0].py")
    pg.mouse.move(y['cx'],y['cy']);pg.mouse.down();pg.mouse.move(y['cx'],500,steps=4);pg.mouse.move(y['cx'],890,steps=4);z=E(KUTU('#sted .ovt'))['cy'];chk(abs(z-890)<4,f'yazı en alta kadar geliyor {round(z)}');pg.mouse.up();W(150);z=E(KUTU('#sted .ovt'));chk(z['b']<=915-73,f"bırakınca mesaj kutusunun üstüne oturuyor {round(z['b'])}")
    pg.mouse.move(z['cx'],z['cy']);pg.mouse.down();pg.mouse.move(z['cx'],400,steps=4);pg.mouse.move(z['cx'],20,steps=4);pg.mouse.up();W(150);k=E(KUTU('#sted .ovt'))
    o=E("document.querySelector('#sted')._o.ov");E("document.querySelector('#sted').remove()")
    # izleyen: aynı telefonda aynı yer, üstte ad satırının hizasına da gelebilir (v90)
    IZ="o=>{const s=__bh.ST.inn[0];s.ov=__bh.ovCl(o);__bh.ST.view=__bh.stGroups();__bh.stView(__bh.stGroups().findIndex(g=>g.uid==='cl'))}"
    pg.evaluate(IZ,o);W(300);v=E(KUTU('#stv .ovt'));chk(abs(v['cy']-k['cy'])<2 and abs(v['cx']-k['cx'])<2,f"izleyen aynı yerde görüyor {round(v['cy'])}/{round(k['cy'])}");sc('h4_izle');pg.click('#stX')
    for (w,h) in [(360,640),(320,568),(412,915)]:
        pg.set_viewport_size({'width':w,'height':h});W(100)
        for py in (-.3,1.4):
            pg.evaluate(IZ,[{'t':'t','x':'Uzun bir yazı','px':.5,'py':py,'s':1,'r':0,'c':'#FFFFFF','z':False}]);W(250);r=E("(()=>{const n=document.querySelector('#stv .ovt').getBoundingClientRect(),a=document.querySelector('#stX').parentNode.getBoundingClientRect(),i=document.querySelector('#stv .stF').getBoundingClientRect();return [n.top,i.top-n.bottom]})()")
            chk(r[0]>=-1 and r[1]>=0,f'{w}x{h} py={py}: yazı ekranda, mesaj kutusu örtmüyor {[round(x) for x in r]}');E("document.querySelector('#stX').click()")
    pg.set_viewport_size({'width':412,'height':915});W(100)
    # etiket balonu
    L=[{'t':'m','x':'tarik','u':'ta','px':.5,'py':.5,'s':1.1,'r':0,'c':'#FFFFFF','z':False}]
    pg.evaluate(IZ,L);W(900);q=E(KUTU('#stv .ovm'));pg.touchscreen.tap(q['cx'],q['cy']);W(200);B=E(KUTU('.stBl'));chk(B['b']<q['y'] and 'tarik' in E("document.querySelector('.stBl').innerText") and '›' in E("document.querySelector('.stBl').innerText") and not E("!!document.querySelector('#upv:not([hidden])')"),'etikete dokununca üstünde balon');sc('h5_balon')
    p1=E(KUTU('#stProg'))['w'];W(700);p2=E(KUTU('#stProg'))['w'];chk(abs(p1-p2)<1,'balon açıkken süre duruyor')
    pg.touchscreen.tap(60,250);W(200);chk(not E("!!document.querySelector('.stBl')") and 'claude' in E("document.querySelector('#stv').innerText"),'boşa dokununca balon kapanıyor, hikaye aynı');W(400);p3=E(KUTU('#stProg'))['w'];chk(p3>p2+5,'süre kaldığı yerden sürüyor')
    pg.touchscreen.tap(q['cx'],q['cy']);W(200);pg.click('.stBl');W(300);chk(E("(()=>{const u=document.querySelector('#upv');return !!u&&!u.hidden&&document.elementFromPoint(200,300).closest('#upv')===u})()"),'balona dokununca profil açılıyor');sc('h6_profil');p4=E("document.querySelector('#stProg').style.width")
    W(5500);E("history.back()");W(600);chk(E("(()=>{const s=document.querySelector('#stv'),u=document.querySelector('#upv');return !!s&&!s.hidden&&(!u||u.hidden)})()") and 'claude' in E("document.querySelector('#stv').innerText"),'telefonun geri tuşuyla hikayeye dönülüyor');p5=E(KUTU('#stProg'));bar=E("document.querySelector('#stProg').parentNode.getBoundingClientRect().width");chk(p3<p5['w']<bar*.95,f"hikaye kaldığı yerden sürüyor %{round(p5['w']/bar*100)}")
    pg.click('#stX');chk(not pg.E,f'sayfa hatası yok {pg.E[:2]}')
def gonderi(yeni):
    pg=yeni();E=pg.evaluate;W=pg.wait_for_timeout;sc=lambda n:pg.screenshot(path=f'{EK}/{n}.png');g=E(FOTO%'minekop')
    im=E("async g=>{const i=new Image();i.src=g;await i.decode();return [i.width,i.height]}",g)
    pg.evaluate("g=>__bh.poStart({img:g})",g);W(400);chk(not E("!!document.querySelector('#poed [data-rt]')"),'oranlar düzenleme ekranında görünmüyor');sc('g1_duzenle')
    pg.click('#peC');W(250);h=E("document.querySelector('#pocr .poH').innerText").split();chk(h==['Vazgeç','Kırp','Bitti'] and E("[...document.querySelectorAll('#pocr [data-rt]')].map(b=>b.textContent).join()")=='Asıl hali,Serbest,Kare,Dikey,Yatay',f'kırpma ekranı {h}');sc('g2_kirp')
    pg.click('[data-rt="s"]');c=E(KUTU('[data-ck="lt"]'));w0=E(KUTU('.pcW'));pg.mouse.move(c['cx'],c['cy']);pg.mouse.down();pg.mouse.move(c['cx']+90,c['cy']+40,steps=4);pg.mouse.up();w1=E(KUTU('.pcW'));chk(abs(w1['x']-w0['x']-90)<2 and abs(w1['y']-w0['y']-40)<2 and abs(w1['r']-w0['r'])<1,'serbest: köşeden çekiliyor, karşı köşe sabit');sc('g3_serbest')
    pg.mouse.move(w1['cx'],w1['cy']);pg.mouse.down();pg.mouse.move(w1['cx']-40,w1['cy'],steps=3);pg.mouse.up();w2=E(KUTU('.pcW'));chk(abs(w2['x']-w1['x']+40)<2 and abs(w2['w']-w1['w'])<1,'çerçeve içinden taşınıyor')
    pg.click('#pcX');W(150);r=E(KUTU('#peW'));chk(abs(r['w']/r['h']-im[0]/im[1])<.02,'Vazgeç: eski haline dönüyor')
    pg.click('#peC');W(200);pg.click('[data-rt="k"]');c=E(KUTU('[data-ck="rb"]'));pg.mouse.move(c['cx'],c['cy']);pg.mouse.down();pg.mouse.move(c['cx']-60,c['cy']-10,steps=4);pg.mouse.up();w=E(KUTU('.pcW'));chk(abs(w['w']-w['h'])<1.5,'Kare: köşeden çekince oran korunuyor');sc('g4_kare');pg.click('#pcG');W(200);r=E(KUTU('#peW'));chk(abs(r['w']/r['h']-1)<.01,'Bitti: uygulanıyor');sc('g5_uygulandi')
    pg.click('#peC');W(200);pg.click('[data-rt="d"]');w=E(KUTU('.pcW'));chk(abs(w['w']/w['h']-.8)<.01,'Dikey 4:5');pg.click('[data-rt="y"]');w=E(KUTU('.pcW'));chk(abs(w['w']/w['h']-1.91)<.02,'Yatay 1,91:1');E("history.back()");W(400);chk(not E("!!document.querySelector('#pocr')") and E("!!document.querySelector('#poed')"),'geri tuşu yalnız kırpmayı kapatıyor')
    pg.click('#peN');W(400);d=E("(()=>{const i=document.querySelector('#pocp .poN img');return [i.naturalWidth,i.naturalHeight]})()");chk(d[0]==d[1],f'çıktı kare {d}');E("document.querySelector('#pocp').remove();document.querySelector('#poed').remove();document.body.style.overflow=''")
    # yayındaki gönderiyi düzenleme
    E("""(()=>{const t=Date.now()-4*36e5,d={uid:'me',u:'bluefisher',ts:{toMillis:()=>t},k:'c',fish:'Levrek',len:61,w:2400,bait:'Silikon',reg:'Konyaaltı civarı',rg:'Akdeniz',loc:'tam',lat:36.8,lon:30.6,sc:80,cd:1,cx:{t:'06:10'},ph:__U('dik1'),lk:5,cm:2,note:'Eski açıklama',tg:['ta'],tu:['tarik'],cid:'k1'};__D['posts/p4']=d;
      const p=__bh.KSF.pub.find(p=>p.id==='p4');Object.assign(p,{fish:'Levrek',len:61,w:2400,bait:'Silikon',loc:'tam',lat:36.8,lon:30.6,sc:80,note:d.note,tg:['ta'],tu:['tarik'],cid:'k1',lk:5,cm:2});__bh.S.catches.push({id:'k1',fish:'Levrek',len:'61',w:2400,bait:'Silikon',date:'20 Ara 2026',time:'06:10',lat:36.8,lon:30.6,place:'Konyaaltı, Antalya',score:80,cx:{p:1,ta:1}},{id:'k3',fish:'Çipura',len:'32',date:'21 Ara 2026',time:'07:10',lat:36.8,lon:30.6,place:'Konyaaltı, Antalya',score:66,cx:{p:1,ta:1}});__bh.csRender()})()""");W(200)
    E("document.querySelector('[data-csdel=\"posts/p4\"]').click()");W(250);t=E("document.querySelector('#csDel').innerText");chk(t.index('Gönderiyi düzenle')<t.index('Gönderiyi sil'),'menüde Gönderiyi düzenle, Sil’in üstünde');sc('g6_menu')
    pg.click('#cdEd');W(300);t=E("document.querySelector('#pocp').innerText");chk(all(x in t for x in ['Vazgeç','Düzenle','Önizleme','Kaydet','tarik','Tam konum','Levrek']) and 'Paylaş' not in t.replace('paylaş','') and E("document.querySelector('#pfN').value")=='Eski açıklama','düzenleme ekranı dolu geliyor');chk(E("document.querySelector('#pfW').disabled"),'"Kimler görsün?" değişmiyor');sc('g7_gonderi_duzenle')
    E("__W.length=0");pg.fill('#pfN','Yeni açıklama');pg.click('#pfT');W(200);chk(E("!!document.querySelector('#tgL [data-tu=\"ta\"] .tgO.on')"),'arkadaş olmayan eski etiket listede, seçili');pg.click('[data-tu="cl"]');pg.click('#tgG');W(150);pg.click('#pfV');W(300);t=E("document.querySelector('#pvv').innerText");chk('Yeni açıklama' in t and '@claude' in t and 'Levrek' in t,'önizleme güncel');sc('g8_onizleme');pg.click('#pvX');pg.click('#pfG');W(400)
    w=E("__W.find(w=>w[0]==='upd'&&w[1]==='posts/p4')");chk(w and set(w[2])=={'note','tg','tu'} and sorted(zip(w[2]['tg'],w[2]['tu']))==[('cl','claude'),('ta','tarik')],f'yalnız değişen alanlar yazılıyor {w and list(w[2])}');chk(not E("!!document.querySelector('#pocp')") and 'Kaydedildi' in E("document.querySelector('#cmToast').textContent"),'kaydedince kapanıyor')
    E("document.querySelector('[data-csdel=\"posts/p4\"]').click()");W(200);pg.click('#cdEd');W(200);E("__W.length=0");pg.click('#pfL');W(200);pg.click('#plN');W(150);pg.click('#pfA');W(200);pg.click('[data-pa="k3"]');W(300);pg.click('#pfG');W(700);w=E("__W.find(w=>w[0]==='upd')");chk(w and w[2]['loc']=='yok' and w[2]['reg']=='Bölge' and w[2]['lat']=='__SIL' and w[2]['fish']=='Çipura' and w[2]['cid']=='k3' and 'ph' not in w[2] and 'rd' not in w[2] and 'ts' not in w[2],'konum kaldırılıyor, av bilgisi değişiyor; fotoğraf ve görünürlük aynı');chk(E("__bh.wlP().length")==0,'düzenleme kanca kazandırmıyor')
    E("window.__RED='posts'");E("document.querySelector('[data-csdel=\"posts/p4\"]').click()");W(200);pg.click('#cdEd');W(200);pg.fill('#pfN','olmaz');pg.click('#pfG');W(300);chk(E("!!document.querySelector('#pocp')") and E("document.querySelector('#pfG').textContent")=='Kaydet' and E("document.querySelector('#pfN').value")=='olmaz','kaydedilemezse ekran ve yazı duruyor');E("window.__RED='';document.querySelector('#pocp').remove();document.body.style.overflow=''")
    # yorum kutusu
    E("""(()=>{const Fs=__bh.FB.m.Fs,o=Fs.writeBatch;window.__n=0;Fs.writeBatch=()=>{const b=o();return Object.assign({},b,{commit:()=>new Promise((r,j)=>{window.__n++;setTimeout(()=>window.__bad?j({code:'unavailable'}):r(),400)})})};__bh.showTab('today');__bh.showTab('comm');__bh.cmtOpen('f:p3')})()""");W(300);pg.fill('#cmtS .cmIn','Eline sağlık');pg.click('#cmtS .cmGo');pg.click('#cmtS .cmGo');W(50);chk(E("document.querySelector('#cmtS .cmIn').value")=='','yorum gönderilir gönderilmez kutu boşalıyor');W(500);chk(E("window.__n")==1,'iki kez basınca tek yorum gidiyor')
    E("window.__bad=1");pg.fill('#cmtS .cmIn','Gitmeyen yorum');pg.click('#cmtS .cmGo');W(600);chk(E("document.querySelector('#cmtS .cmIn').value")=='Gitmeyen yorum','gönderilemezse yazı geri geliyor')
    chk(not pg.E,f'sayfa hatası yok {pg.E[:2]}')
def paylas(yeni):
    pg=yeni();E=pg.evaluate;W=pg.wait_for_timeout;sc=lambda n:pg.screenshot(path=f'{EK}/{n}.png');g=E(FOTO%'levrek')
    pg.evaluate("g=>{__bh.S.catches.push({id:'k1',fish:'Levrek',len:'61',w:2400,bait:'Silikon',date:'20 Ara 2026',time:'06:10',lat:36.8,lon:30.6,place:'Konyaaltı, Antalya',photo:g,score:80,cx:{p:1,ta:1}},{id:'k2',fish:'Çipura',len:'32',date:'21 Ara 2026',time:'07:10',place:'',photo:'',score:60,cx:{p:1,ta:1}},{id:'k9',fish:'Levrek',len:'10',date:'20 Ara 2026',photo:g})}",g)
    AC="k=>__bh.shareFlow(__bh.S.catches.find(c=>c.id===k))";t=lambda q='#shFl':E(f"(document.querySelector('{q}')||{{}}).innerText||''")
    pg.evaluate(AC,'k1');W(300);x=t();chk(all(a in x for a in ['Avını nerede paylaşalım?','Keşfet’te paylaş','Kimlerin göreceğini sonraki ekranda seçersin','Hikayende paylaş','24 saat görünür','Başka uygulamada','+10']) and 'Herkes' not in x and 'Sadece arkadaşlar' not in x and 'kanca yok' not in x,'paylaşma listesi');chk('ilk 3 paylaşımı' in x and x.count('+')==1,'kanca yalnız Keşfet satırında, günde 3');sc('p1_nerede')
    pg.click('#shGo');W(500);chk(E("!!document.querySelector('#poed')") and not E("!!document.querySelector('#shFl')"),'Keşfet: ayrı konum penceresi yok, doğrudan düzenleme');pg.click('#peN');W(300);x=t('#pocp');chk('Herkes' in x and 'Yok' in E("document.querySelector('#pfL').innerText"),'varsayılan Herkes, konum burada seçiliyor');pg.click('#pfW');W(200);x=t('#pfWs');chk('+10' in x and '+5' in x,'Kimler görsün: +10 / +5');sc('p2_kimler');pg.click('#pwA');W(150);pg.click('#pfL');W(200);chk('Tam konum' in t('#pfLs'),'konum seçenekleri Yeni gönderi içinde');pg.click('#plB');W(150)
    E("__W.length=0");pg.click('#pfG');W(700);w=E("__W.find(w=>w[0]==='set'&&w[1].startsWith('posts/'))");chk(w and w[2]['cid']=='k1' and w[2]['loc']=='bolge','gönderi avın kimliğini saklıyor');chk('+10' in E("document.querySelector('#cmToast').textContent") and E("__bh.S.catches.find(c=>c.id==='k1').kn")==1,'+10 kanca, av işaretlendi')
    # yeniden paylaşma
    pg.evaluate(AC,'k1');W(300);x=t();chk('+10' not in x and 'kanca' not in x,'daha önce paylaşılmış avda kanca sayısı ve yazısı yok');sc('p3_tekrar_liste');pg.click('#shGo');W(300);x=t('#shDu');chk(all(a in x for a in ['Bu avı daha önce paylaştın','Önceki gönderiyi aç','Yine de paylaş','Vazgeç']) and 'kanca' not in x,'daha önce paylaştın uyarısı');sc('p4_uyari')
    pg.click('#duO');W(900);chk('Levrek' in E("(document.querySelector('#pvv')||document.querySelector('#kpB')).innerText") and not E("!!document.querySelector('#shDu')"),'Önceki gönderiyi aç');E("(document.querySelector('#pvX')||{click(){}}).click()")
    pg.evaluate(AC,'k1');W(200);pg.click('#shGo');W(300);pg.click('#duG');W(500);pg.click('#peN');W(300);pg.click('#pfW');W(150);chk('+' not in t('#pfWs'),'yeniden paylaşımda kanca görünmüyor');pg.click('#pwA');W(150);pg.click('#pfG');W(700);x=E("document.querySelector('#cmToast').textContent");chk('Paylaşıldı' in x and 'kanca' not in x and E("__bh.wlP().length")==1,f'yeniden paylaşım kanca kazandırmıyor: {x}')
    E("Object.keys(__D).filter(k=>k.startsWith('posts/')).forEach(k=>delete __D[k])");pg.evaluate(AC,'k1');W(200);chk('+10' not in t(),'gönderi silinse de kanca yok');pg.click('#shGo');W(500);chk(not E("!!document.querySelector('#shDu')") and E("!!document.querySelector('#poed')"),'silinmiş gönderi için uyarı çıkmıyor');E("document.querySelector('#poed').remove();document.body.style.overflow=''")
    # günlük sınır 3
    r=E("(()=>{const k=[1,2,3,4].map(i=>__bh.csKanca('all',{id:'x'+i}));return k})()");chk(r==[10,10,0,0],f'günde 3 paylaşım kanca kazandırıyor {r}');E("__bh.S.catches.find(c=>c.id==='k2').kn=0");pg.evaluate(AC,'k2');W(200);chk('+10' not in t() and 'kanca' not in t(),'hak dolunca sayı görünmüyor');E("document.querySelector('#shFl').remove()")
    # hikayende paylaş
    pg.evaluate(AC,'k1');W(200);pg.click('[data-v="st"]');sc('p5_hikaye_secili');pg.click('#shGo');W(300);x=t('#shSt');chk('Hikayende görünsün mü?' in x and 'Konumsuz' in x and 'Sadece bölge' in x and 'Tam konum' not in x,'hikaye: konum sorusu');sc('p6_hikaye_konum');pg.click('#ssB');W(500);x=t('#sted');chk('Konyaaltı' in x and '61' not in x and 'Levrek' not in x,'düzenleme avın fotoğrafıyla, konum etiketi hazır');sc('p7_hikaye_duzenle');E("__W.length=0");pg.click('#seG');W(500);w=E("__W.find(w=>w[0]==='set'&&w[1].startsWith('stories/'))");chk(w and w[2]['ov'][0]['x']=='Konyaaltı' and not any(k in w[2] for k in ('fish','len','w','lat')),'hikayede av bilgisi yok')
    pg.evaluate(AC,'k1');W(200);pg.click('[data-v="st"]');pg.click('#shGo');W(200);pg.click('#ssN');W(300);chk(E("document.querySelector('#sted')._o.ov.length")==0,'Konumsuz: etiket yok');pg.click('.seX');W(100)
    pg.evaluate(AC,'k2');W(200);pg.click('[data-v="st"]')
    with pg.expect_file_chooser() as fc:pg.click('#shGo')
    fc.value.set_files(FO);W(700);chk(E("!!document.querySelector('#sted')"),'fotoğrafsız avda önce fotoğraf seçtiriyor');pg.click('.seX');W(100)
    pg.evaluate(AC,'k9');W(200);pg.click('[data-v="st"]');pg.click('#shGo');W(200);chk('boyun altında' in t(),'boy altı av hikayede de paylaşılamıyor');E("document.querySelector('#shFl').remove()")
    # yasak bölge: yalnız Konumsuz, Keşfet'te de konum açılmıyor
    r=E("""(()=>{let q=null;for(const B of __bh.BANS){if(B.rod||!B.poly)continue;const P=B.poly.flat(3),L=[];for(let i=0;i+1<P.length;i+=2)L.push([P[i],P[i+1]]);const m=[0,1].map(k=>L.reduce((a,x)=>a+x[k],0)/L.length);for(const [a,b] of [m,[m[1],m[0]]]){const c={lat:a,lon:b};if(__bh.catchBan(c)){q=c;break}}if(q)break}
      if(!q)return 'yasak nokta bulunamadı';const c=Object.assign(q,{id:'kb',fish:'Levrek',len:'61',date:'20 Ara 2026',time:'06:10',place:'X',photo:''});__bh.S.catches.push(c);__bh.shareFlow(c);document.querySelector('[data-v="st"]').click();document.querySelector('#shGo').click();return [!!document.querySelector('#ssN'),!!document.querySelector('#ssB')]})()""");W(200);chk(r==[True,False],f'yasak bölge avında hikayede yalnız Konumsuz {r}');sc('p8_yasak');E("(document.querySelector('#shSt')||{remove(){}}).remove()")
    pg.evaluate(AC,'kb');W(200);pg.click('#shGo');W(500);pg.click('#pfL');W(300);chk(not E("!!document.querySelector('#plT')"),'yasak bölge avı Keşfet’te tam konumla paylaşılamıyor');E("document.querySelectorAll('#edLo,#pocp').forEach(n=>n.remove());document.body.style.overflow=''")
    # başka uygulamada
    pg.evaluate(AC,'k1');W(200);pg.click('[data-v="ext"]');pg.click('#shGo');W(200);chk(E("!!document.querySelector('#shAsk')"),'Başka uygulamada: eski akış duruyor');E("document.querySelector('#shAsk').remove()")
    chk(not pg.E,f'sayfa hatası yok {pg.E[:2]}')
def bildirim(yeni):
    pg=yeni();E=pg.evaluate;W=pg.wait_for_timeout;sc=lambda n:pg.screenshot(path=f'{EK}/{n}.png');t=lambda:E("document.querySelector('#ntv').innerText")
    E("""(()=>{const F=__bh.FR,n=Date.now(),K=(id,k,f,nm,u,m,o)=>Object.assign({id,k,f,n:nm,u,ts:n-m*6e4,pid:'',col:'posts',sid:'',x:'',im:'',fr:false},o);
      F.nt=[K('lk_p4_cl','lk','cl','Claude','claude',2,{pid:'p4',im:__U('dik1')}),K('fo_x','fo','de','Deniz Akın','denizakin',5),K('rp_c1','rp','ce','Cem Aydın','cemaydin',9,{pid:'p1',x:'sağol abi'}),
       K('tp_p1_me','tp','cl','Claude','claude',60*24*3,{pid:'p1',im:__U('dik1')}),K('cm_1','cm','ta','Tarık','tarik',60*24*45,{pid:'p4',x:'Helal'}),K('sl_s_ce','sl','ce','Cem Aydın','cemaydin',60*24*50,{sid:'eski'}),K('ms_cl_me','ms','cl','Claude','claude',60*24*60)];
      F.inM=[];F.acc=F.acc.map(a=>Object.assign(a,{ts:{toMillis:()=>n-30*864e5}}));F.nt.forEach(x=>__D['ntf/'+x.id]={t:'me'});__D['ntf/cok_eski']={t:'me'};__bh.store.set('bit_ntfs',n-864e5)})()""")
    E("document.querySelector('[data-bell]').click()");W(300);x=t();i=x.index('Daha önce');chk(x.index('Yeni')<x.index('gönderini beğendi')<i and x.index('seni takip etmeye başladı')<i and i<x.index('seni bir gönderide etiketledi'),'Yeni / Daha önce başlıkları')
    chk(all(a in x for a in ['gönderine yorum yaptı: Helal','hikayeni beğendi','sana mesaj gönderdi','Tümünü sil']),'30 günden eski kayıtlar da duruyor');chk(E("[...document.querySelectorAll('.ntW')].every(w=>w.classList.contains('nw')===!!w.querySelector('.ntO'))") and E("document.querySelectorAll('.ntO').length")==3,'okunmamışlarda mavi nokta');sc('b1_liste')
    # kaydırma
    r=E(KUTU('[data-k="fo_x"] .ntR'));chk(E("getComputedStyle(document.querySelector('[data-k=\"fo_x\"] .ntDl')).visibility")=='hidden','Sil kaydırmadan görünmüyor')
    pg.mouse.move(r['r']-40,r['cy']);pg.mouse.down();pg.mouse.move(r['r']-140,r['cy']+3,steps=5);pg.mouse.up();W(300);chk(E("document.querySelector('[data-k=\"fo_x\"]').classList.contains('op')") and not E("!!document.querySelector('#upv:not([hidden])')"),'sola kaydırınca Sil açılıyor, profil açılmıyor');sc('b2_kaydir')
    E("__bh.FR.nt[0].x='';window.__ntBusy=1;__bh.openNotif();window.__ntBusy=0");chk(E("document.querySelector('[data-k=\"fo_x\"]').classList.contains('op')"),'yeni veri gelince açık satır kapanmıyor')
    E("__W.length=0");pg.click('[data-ntdl="fo_x"]');W(300);chk('takip etmeye' not in t() and E("__W.some(w=>w[0]==='del'&&w[1]==='ntf/fo_x')"),'satır ve sunucudaki kaydı siliniyor');chk('gönderini beğendi' in t().split('Daha önce')[0],'silince Yeni başlığı korunuyor')
    r=E(KUTU('[data-k="cm_1"] .ntR'));pg.mouse.move(r['cx'],r['cy']);pg.mouse.down();pg.mouse.move(r['cx']-30,r['cy'],steps=3);pg.mouse.up();W(300);chk(not E("!!document.querySelector('.ntW.op')"),'az kaydırınca geri kapanıyor');W(300)
    # v91: sayfayı açmak okundu saymaz, zil sayısı yine sıfırlanır
    pg.click('#ntv [data-x]');W(200);chk(E("[...document.querySelectorAll('[data-bell] .bdg')].every(b=>b.hidden)"),'zil sayısı sıfırlanıyor');E("document.querySelector('[data-bell]').click()");W(300);chk('gönderini beğendi' in t().split('Daha önce')[0],'yeniden açınca dokunulmayan Yeni altında kalıyor')
    pg.click('[data-ntg="n|lk_p4_cl"]');W(700);chk(E("document.querySelector('#ntv').hidden") and not E("!!document.querySelector('#cmtS')"),'beğeni bildirimi gönderiyi açıyor')
    # sunucu kaydı yokken son hareketler
    E("__bh.FR.fi=[{id:'zz_me',f:'zz',t:'me',fn:'Zeki',fu:'zeki',ts:{toMillis:()=>Date.now()-6e4}}];__bh.FR.inM=[{id:'q',f:'cl',t:'me',x:'selam',ms:Date.now()-3e4}];document.querySelector('[data-bell]').click()");W(300);x=t().split('Daha önce')[0];chk('Zeki' in x and 'sana mesaj gönderdi' in x and E("document.querySelectorAll('[data-k=\"ms_cl_me\"]').length")==1,'sunucu kaydı olmayan yeni takipçi ve mesaj da listede, tek satır')
    # tümünü sil
    pg.click('.ntAll');W(200);chk('silinsin mi' in E("document.querySelector('#bhAsk').innerText"),'Tümünü sil onay soruyor');sc('b3_tumu');pg.click('#bhNo');W(100);chk(E("document.querySelectorAll('.ntW').length")>3,'Vazgeç: silmiyor');E("__W.length=0");pg.click('.ntAll');W(100);pg.click('#bhYes');W(500);chk('Şimdilik bildirim yok' in t() and E("document.querySelectorAll('.ntW').length")==0 and E("__W.some(w=>w[0]==='del'&&w[1]==='ntf/cok_eski')"),'hepsi siliniyor (listede olmayanlar da)');chk(not E("!!document.querySelector('.ntAll')"),'boşken Tümünü sil yok');sc('b4_bos')
    pg.click('#ntv [data-x]')
    # istek geri alma
    E("__bh.FR.fi=[];__bh.FR.req=[{id:'me_de',f:'me',t:'de',fn:'Özcan',fu:'bluefisher',tn:'Deniz Akın',tu:'denizakin',st:'p',ts:Date.now()}];__bh.upOpen({uid:'de',n:'Deniz Akın',u:'denizakin'})");W(500);pg.click('#upv [data-frud]');W(250);x=E("document.querySelector('#frUd').innerText");chk('İsteği geri al' in x and 'Vazgeç' in x,'profilde istek düğmesi pencere açıyor');sc('b5_istek');pg.click('#udX');W(100);chk(E("__bh.FR.req.length")==1,'Vazgeç: istek duruyor');pg.click('#upv [data-frud]');W(150);E("__W.length=0");pg.click('#udG');W(300);chk(E("__W.some(w=>w[0]==='del'&&w[1]==='freq/me_de')"),'İsteği geri al siliyor');chk('Arkadaş ekle' in E("(()=>{__bh.upOpen({uid:'de'});return document.querySelector('#upv').innerText})()"),'düğme Arkadaş ekle’ye dönüyor')
    chk(not pg.E,f'sayfa hatası yok {pg.E[:2]}')
def etiket(yeni):
    pg=yeni();E=pg.evaluate;W=pg.wait_for_timeout;sc=lambda n:pg.screenshot(path=f'{EK}/{n}.png')
    E("(()=>{const F=__bh.FR,n=Date.now();F.acc.push({id:'me_mb',f:'me',t:'mb',tn:'Mehmet Işık',tu:'mehmet balik',st:'a',ts:{toMillis:()=>n}});__bh.KSF.cm.p3=[{id:'c1',uid:'cl',u:'claude',x:'Helal olsun',ts:n-36e5},{id:'c2',uid:'de',u:'denizakin',x:'@claude Konyaaltı tarafı',ts:n-18e5}];__bh.cmtOpen('f:p3')})()");W(400)
    I='#cmtS .cmIn';G=lambda:E("[...document.querySelectorAll('.cmSg [data-cmp]')].map(b=>b.dataset.cmp)");V=lambda:E(f"document.querySelector('{I}').value")
    pg.click(I);pg.keyboard.type('Eline sağlık ');chk(G()==[],'@ yokken öneri yok');pg.keyboard.type('@');W(100);x=G();chk({'claude','cemaydin','mehmet balik'}==set(x),f'@ yazınca yalnız arkadaşlar {x}');sc('m1_oneri')
    r=E("(()=>{const g=document.querySelector('.cmSg').getBoundingClientRect(),i=document.querySelector('#cmtS .cmIr').getBoundingClientRect();return g.bottom<=i.top+1&&g.top>0&&i.bottom<=innerHeight})()");chk(r,'öneri kutunun üstünde, ekranda')
    pg.keyboard.type('ce');W(100);chk(G()==['cemaydin'],'harfle daralıyor');sc('m2_dar');pg.click('[data-cmp="cemaydin"]');W(100);chk(V()=='Eline sağlık @cemaydin ' and G()==[] and E(f"document.activeElement===document.querySelector('{I}')"),'seçince ad yazılıyor, imleç kutuda');pg.keyboard.type('sen de gel');W(50);chk(G()==[],'seçimden sonra öneri kapanıyor')
    pg.fill(I,'');pg.keyboard.type('@ışı');W(100);chk(G()==['mehmet balik'],'soyadıyla bulunuyor');pg.click('.cmSg button');E("__W.length=0");pg.click('#cmtS .cmGo');W(200);chk(not E("__W.some(w=>w[1]&&w[1].includes('/cmts/'))") and V()=='@mehmet balik ','yalnız etiket gönderilmiyor')
    pg.fill(I,'yarın gel');E(f"document.querySelector('{I}').setSelectionRange(5,5)");pg.keyboard.type(' @cl');W(100);chk(G()==['claude'],'yorumun ortasında da öneriyor');pg.click('.cmSg button');chk(V()=='yarın @claude gel','ortaya ekliyor: '+V())
    pg.fill(I,'a@c');chk(G()==[],'e-posta gibi yazıda öneri yok');pg.fill(I,'')
    E("(()=>{__bh.KSF.cm.p3.push({id:'c3',uid:'me',u:'bluefisher',x:'Gel @cemaydin, @mehmet balik de <b>gelsin</b> a@claude',ts:Date.now()});document.querySelector('#cmtS .shX').click();__bh.cmtOpen('f:p3')})()");W(300);x=E("[...document.querySelectorAll('[data-cid=c3] .cmAt')].map(a=>a.textContent)");chk(x==['@cemaydin','@mehmet balik'] and '<b>gelsin</b>' in E("document.querySelector('[data-cid=c3]').innerText"),f'etiketler renkli, metin güvenli {x}');sc('m3_gonderi')
    pg.click('[data-cid=c3] .cmAt');W(500);x=E("[...document.querySelectorAll('body>div')].filter(d=>d.id!=='cmtS'&&d.offsetParent!==null||getComputedStyle(d).position==='fixed'&&!d.hidden).map(d=>d.innerText).join(' ')");chk('Takipçi' in x and '@cemaydin' in x and 'Profil bulunamadı' not in x and not E("!!document.querySelector('#cmtS')"),'etiket profili açıyor');sc('m7_profil');E("document.querySelectorAll('#cmtS,#upv').forEach(n=>n.remove());document.body.style.overflow=''")
    # yalnız görebilenler ve engellenen
    E("(()=>{const p=Object.assign(__P('fp','me','bluefisher',{mine:1}),{col:'fposts',fo:true,rd:['me','ce']});__bh.KSF.fr=[p];__bh.csRender();__bh.cmtOpen('f:fp')})()");W(300)
    if E("!!document.querySelector('#cmtS .cmIn')"):pg.click(I);pg.keyboard.type('@');W(100);chk(G()==['cemaydin'],f'"Sadece arkadaşlar": yalnız görebilenler {G()}')
    else:chk(False,'arkadaş gönderisi yorumu açılmadı')
    E("document.querySelector('#cmtS').remove()")
    # bildirim o yorumu açıyor
    E("(()=>{const n=Date.now();__bh.KSF.cm.p3=Array.from({length:40},(_,i)=>({id:'k'+i,uid:'cl',u:'claude',x:'yorum '+i,ts:n-(50-i)*6e4}));__bh.FR.nt=[{id:'mn_x',k:'mn',f:'ce',n:'Cem Aydın',u:'cemaydin',ts:n,pid:'p3',col:'posts',cid:'k12',x:'Eline sağlık @bluefisher gel',im:'',sid:''}];__bh.openNotif()})()");W(300);chk('yorumunda senden bahsetti: Eline sağlık @bluefisher gel' in E("document.querySelector('#ntv').innerText"),'Bildirimler satırı');sc('m4_bildirim')
    OK="(()=>{const c=document.querySelector('#cmtS [data-cid=k12]');if(!c)return 0;const r=c.getBoundingClientRect(),b=c.closest('.cmBx').getBoundingClientRect();return c.classList.contains('cmHi')&&r.top>=b.top&&r.bottom<=b.bottom-50})()"
    pg.click('[data-ntg="n|mn_x"]');W(900);chk(E(OK),'bildirim o yorumu gösteriyor');sc('m5_yorum');pg.click(I);pg.keyboard.type('@');W(100);chk(E("(()=>{const g=document.querySelector('.cmSg').getBoundingClientRect(),i=document.querySelector('#cmtS .cmIr').getBoundingClientRect();return g.bottom<=i.top+1&&g.top>0})()"),'uzun listede de öneri görünür');sc('m6_uzun');E("document.querySelector('#cmtS').remove()")
    W(3000);E("window.bhGo('cmt:p3:k12')");W(900);chk(E(OK),'telefon bildirimi de o yorumu açıyor')
    chk(not pg.E,f'sayfa hatası yok {pg.E[:2]}')
def ingilizce(yeni):
    pg=yeni(400,860,'en');E=pg.evaluate;W=pg.wait_for_timeout;sc=lambda n:pg.screenshot(path=f'{EK}/{n}.png');TR=re.compile(r'[ğşıİĞŞ]');g=E(FOTO%'levrek');ad=re.compile(r'Konyaaltı|Cem Aydın|Muratpaşa|Deniz Akın|sağol abi')
    def en(q,m):x=ad.sub('',E(f"document.querySelector('{q}').innerText"));chk(not TR.search(x),f'İngilizce: {m} {[l for l in x.splitlines() if TR.search(l)][:3]}')
    pg.evaluate("g=>{__bh.S.catches.push({id:'k1',fish:'Levrek',len:'61',w:2400,date:'20 Ara 2026',time:'06:10',lat:36.8,lon:30.6,place:'Konyaaltı, Antalya',photo:g,score:80,cx:{p:1,ta:1}});__bh.shareFlow(__bh.S.catches[0])}",g);W(400);en('#shFl','paylaşma');sc('en_paylas');pg.click('[data-v="st"]');pg.click('#shGo');W(300);en('#shSt','hikaye konumu');E("document.querySelector('#shSt').remove()")
    pg.evaluate("g=>__bh.poStart({img:g})",g);W(400);pg.click('#peC');W(200);en('#pocr','kırpma');sc('en_kirp');pg.click('#pcX');E("document.querySelector('#poed').remove();__bh.openNotif()");W(400);en('#ntv','bildirimler');sc('en_bildirim');E("document.querySelector('#ntv').hidden=true;__bh.poOpen(__bh.KSF.pub.find(p=>p.id==='p4'))");W(300);en('#pocp','gönderi düzenleme');chk(not pg.E,f'sayfa hatası yok {pg.E[:2]}')
B={f.__name__:f for f in (hikaye,gonderi,paylas,bildirim,etiket,ingilizce)}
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
