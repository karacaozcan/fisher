# v87 · 27 Ara karşılıklı test düzeltmeleri: python3 testler/test_v87.py
import os, sys, functools, http.server, threading
from playwright.sync_api import sync_playwright
KOK=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','deneme')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=KOK));threading.Thread(target=srv.serve_forever,daemon=True).start()
URL=f'http://127.0.0.1:{srv.server_port}/'
ok=True
def chk(c,m):
    global ok;print(('✅ ' if c else '❌ ')+m);ok=ok and c
with sync_playwright() as p:
    b=p.chromium.launch(args=['--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1']);pg=b.new_page(viewport={'width':400,'height':860},device_scale_factor=2)
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url else r.abort())
    pg.add_init_script("""localStorage.setItem('bit_onb','1');localStorage.setItem('bit_accq','1');localStorage.setItem('bit_set',JSON.stringify({age:'adult',lang:'tr'}));""")
    pg.goto(URL);pg.wait_for_timeout(2500)
    E=pg.evaluate
    E("""(()=>{__bh.FB.user={uid:'me'};const F=__bh.FR;F.on=true;F.uid='me';F.acc=[{id:'me_fr1',f:'me',t:'fr1',fn:'Ben',fu:'ben',tn:'Ali Kaya',tu:'ali',st:'a',ts:Date.now()}];F.req=[];F.bo=[];F.bi=[];F.fo=[];F.fi=[];
      const now=Date.now();F.inM=[{id:'m1',f:'fr1',t:'me',x:'selam',ms:now-60e3},{id:'m2',f:'fr1',t:'me',x:'',k:'mera',nm:'Muratpaşa',lat:36.88,lon:30.70,sc:54,ms:now-30e3},{id:'m3',f:'x2',t:'me',x:'eski mesaj',ms:now-864e5}];F.outM=[];
      localStorage.setItem('bit_frn',JSON.stringify({fr1:{n:'Ali Kaya',u:'ali'},x2:{n:'Veli',u:'veli'}}))})()""")
    # 1 mera kartı
    E("__bh.frChat('fr1')");pg.wait_for_timeout(400)
    chk(E("!!document.querySelector('#chv .frMc[data-la] .frMh')"),'mera kartı dokunulabilir')
    pg.click('#chv .frMc[data-la] .frMh');pg.wait_for_timeout(1500)
    t=E("(document.querySelector('#mrvS')||{}).innerText||''")
    chk('Muratpaşa' in t and 'Haritada göster' in t and 'Yol tarifi' in t and 'Meralarıma kaydet' in t,'mera ayrıntı penceresi açılıyor')
    chk('Ali Kaya' in t,'pencerede gönderen görünüyor')
    pg.screenshot(path='/tmp/v87_mera.png')
    pg.click('#mvSave');pg.wait_for_timeout(300)
    chk(E("(document.querySelector('#merav #mrN')||{}).value")=='Muratpaşa','Meralarıma kaydet: başlık kutusu gönderenin adıyla dolu, değiştirilebilir')
    E("document.querySelector('#merav').remove();document.querySelector('#mrvS').remove()")
    chk(not E("document.querySelector('#chv .chNo')") and not E("document.querySelector('#chv .chI').hidden"),'arkadaşla yazı kutusu açık')
    # 2 sohbet listesi + not
    chk('x2' in E("__bh.frConvs(true).map(c=>c.f.uid).join(',')") and E("__bh.chReq('x2')"),'arkadaş olmayanın mesajı duruyor (v88: istek olarak)')
    E("__bh.frChat('x2')");pg.wait_for_timeout(300)
    chk('Kabul et' in (E("(document.querySelector('#chv .chRq')||{}).textContent")or'') and E("document.querySelector('#chv .chI').hidden"),'arkadaş değilse yazı kutusu yerine istek düğmeleri (v88)')
    E("__bh.FR.bo=[{t:'fr1'}];__bh.frChat('fr1')");pg.wait_for_timeout(300)
    chk('gönderemezsin' in (E("(document.querySelector('#chv .chNo')||{}).textContent")or''),'engelde eski sohbet açılıyor, not: Bu kişiye mesaj gönderemezsin')
    chk('fr1' in E("__bh.frConvs().map(c=>c.f.uid).join(',')"),'engellenen kişiyle eski sohbet listede kalıyor')
    pg.screenshot(path='/tmp/v87_engel_sohbet.png')
    E("document.querySelector('#chv').remove();__bh.FR.chat=null;document.body.style.overflow=''")
    # 3 engelde yorum gizli
    r=E("""(()=>{const KS=__bh.KSF;KS.cm['pX']=[{id:'a',uid:'fr1',u:'ali',x:'yorum',ts:1},{id:'b',uid:'u9',u:'can',x:'diğer',ts:2}];return __bh.cmCList({fs:true,id:'pX',col:'posts'}).map(c=>c.uid).join(',')})()""")
    chk(r=='u9','engellenenin yorumu gizli ('+r+')')
    E("__bh.FR.bo=[]")
    # 4 boş @yanıt
    r=E("""(async()=>{showTab('comm');const P=__bh.CM;__bh.KSF.on=true;__bh.KSF.pub=[Object.assign({},P[0],{fs:true,col:'posts',id:'p1',uid:'other',lk:0,cm:0,ts:Date.now()})];__bh.KSF.cm['p1']=[];__bh.KSF.cmUn['p1']=()=>{};__bh.renderComm();__bh.cmGoPost('p1',{cm:1});await new Promise(r=>setTimeout(r,700));
      const bx=document.querySelector('[data-cmbx="f:p1"]');bx.querySelector('.cmIn').value='@ali ';await __bh.cmCSend('f:p1');return (document.querySelector('#cmToast')||{}).textContent||''})()""")
    chk('Bir şey yaz' in r,'sadece @ad yazılan yanıt gönderilmiyor ('+r+')')
    # 5 Bildirimler
    E("""__bh.FR.req=[{id:'x_me',f:'x3',t:'me',fn:'Deniz',fu:'deniz',st:'p',ts:Date.now()}];__bh.openNotif()""");pg.wait_for_timeout(300)
    t=E("document.querySelector('#ntv').innerText")
    chk('Şimdilik bildirim yok' not in t,'istek varken "Şimdilik bildirim yok" yazmıyor')
    chk(E("document.querySelectorAll('#ntv [data-ntg^=\"fr|\"]').length")==0 and E("document.querySelectorAll('#ntv [data-frok]').length")==1,'istek tek kart olarak görünüyor')
    pg.screenshot(path='/tmp/v87_bildirim.png')
    E("document.querySelector('#ntv').hidden=true;__bh.FR.req=[];document.body.style.overflow=''")
    # 6 Arkadaşlıktan çıkar
    E("__bh.frUserMenu({uid:'fr1',n:'Ali Kaya',u:'ali'})");pg.wait_for_timeout(200)
    chk(E("!!document.querySelector('#frUm #umUnf')"),'kişi menüsünde Arkadaşlıktan çıkar var')
    pg.screenshot(path='/tmp/v87_menu.png')
    E("document.querySelector('#frUm').remove()")
    E("__bh.frUserMenu({uid:'x2',n:'Veli',u:'veli'})");pg.wait_for_timeout(200)
    chk(not E("!!document.querySelector('#frUm #umUnf')"),'arkadaş değilse Arkadaşlıktan çıkar yok')
    # 7 hata mesajı
    chk('İnternet' not in E("__bh.bhErrMsg('storage/unauthorized')"),'yetki hatasında "İnternetini kontrol et" denmiyor')
    chk('İnternet' in E("__bh.bhErrMsg('unavailable')"),'bağlantı hatasında internet uyarısı')
    chk(not errs,'sayfa hatası yok '+str(errs[:2]))
    b.close()
print('SONUC',ok);sys.exit(0 if ok else 1)
