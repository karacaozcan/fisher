# Kapatılan ekran yeni veri gelince kendiliğinden açılmamalı: python3 testler/test_ekran.py
import os, sys, functools, http.server, threading
from playwright.sync_api import sync_playwright
KOK=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..',sys.argv[1] if len(sys.argv)>1 else 'deneme')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=KOK));threading.Thread(target=srv.serve_forever,daemon=True).start()
ok=True
def chk(c,m):
    global ok;print(('✅ ' if c else '❌ ')+m);ok=ok and bool(c)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1']);pg=b.new_page(viewport={'width':400,'height':860});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url else r.abort())
    pg.add_init_script("localStorage.setItem('bit_onb','1');localStorage.setItem('bit_accq','1');localStorage.setItem('bit_set',JSON.stringify({age:'adult',lang:'tr'}));")
    pg.goto(f'http://127.0.0.1:{srv.server_port}/');pg.wait_for_timeout(2000)
    # sahte oturum: ali arkadaş, bir mesajı var
    pg.evaluate("""()=>{const F=__bh.FR;__bh.FB.user={uid:'me'};F.on=true;F.uid='me';__bh.store.set('bit_fbu',{uid:'me',uname:'ozcan',name:'Özcan'});
      F.acc=[{id:'x',f:'ali',t:'me',fn:'Ali',fu:'ali_x',tn:'Özcan',tu:'ozcan',st:'a'}];F.inM=[{id:'1',f:'ali',t:'me',x:'Selam',ms:Date.now()-6e4}];showTab('comm')}""")
    veri=lambda i:pg.evaluate("i=>{__bh.FR.inM.push({id:'n'+i,f:'ali',t:'me',x:'Yeni '+i,ms:Date.now()});frRefresh();v77Ref()}",i)
    gor=lambda s:pg.locator(s).count()>0 and pg.locator(s).is_visible()
    ac={'msgv':("document.querySelector('#tab-comm [data-msg],[data-msg]').click()",'Mesajlar'),'ntv':("document.querySelector('[data-bell]').click()",'Bildirimler'),'frv':('frOpen()','Arkadaş bul'),'folv':("folOpen('fo')",'Takip listesi'),'setv':("document.querySelector('#setTop,#gearAll').click()",'Ayarlar')}
    for i,(k,(js,ad)) in enumerate(ac.items()):
        pg.evaluate(js);pg.wait_for_timeout(150);a=gor('#'+k);veri(i);a2=gor('#'+k)
        if k=='msgv':chk('Yeni 0' in pg.inner_text('#msgv'),'Mesajlar açıkken yeni mesaj listede görünüyor')
        pg.locator('#'+k+' [aria-label="Geri"]').first.click();pg.wait_for_timeout(150);z=gor('#'+k);veri(i+10);pg.wait_for_timeout(150)
        chk(a and a2 and not z and not gor('#'+k),ad+': kapatınca yeni veriyle açılmıyor')
        pg.evaluate("document.querySelectorAll('#msgv,#ntv,#frv,#folv,#setv').forEach(e=>{e.hidden=true});document.body.style.overflow=''")
    pg.evaluate(ac['msgv'][0]);pg.click('#msgv [data-frm="ali"]');pg.click('.chBk');chk(gor('#msgv'),'sohbetten geri: Mesajlar listesine döner')
    pg.click('#msgv [data-x]');pg.evaluate("frChat('ali')");pg.click('.chBk');chk(not gor('#msgv'),'Mesajlar kapalıyken açılan sohbetten geri: Mesajlar açılmıyor')
    chk(not errs,'sayfa hatası yok '+str(errs[:2]));b.close()
print('SONUC',ok);sys.exit(0 if ok else 1)
