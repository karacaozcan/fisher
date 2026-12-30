# Hesap değişince verilerin ayrılması testi: python3 testler/test_hesap.py
import os, sys, threading, functools, http.server
from playwright.sync_api import sync_playwright
KOK=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','deneme')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=KOK));threading.Thread(target=srv.serve_forever,daemon=True).start()
URL=f'http://127.0.0.1:{srv.server_port}/'
def route(r):
    from urllib.parse import urlparse
    h=urlparse(r.request.url).hostname
    if h in('127.0.0.1',): return r.continue_()
    return r.abort()
ok=True
def chk(c,m):
    global ok
    print(('✅ ' if c else '❌ ')+m); ok=ok and c
with sync_playwright() as p:
    b=p.chromium.launch(args=['--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1']);pg=b.new_page();pg.route('**/*',route)
    pg.add_init_script("""if(!sessionStorage.getItem('seeded')){sessionStorage.setItem('seeded',1);localStorage.clear();
     localStorage.setItem('bit_onb','1');localStorage.setItem('bit_accq','1');localStorage.setItem('bit_set',JSON.stringify({age:'adult',lang:'tr'}));
     localStorage.setItem('bit_catches',JSON.stringify([{id:'100',fish:'Levrek',date:'1 Ara'}]));localStorage.setItem('bit_gear',JSON.stringify({rod:[{id:'r1',brand:'Daiwa'}]}));localStorage.setItem('bit_kanca',JSON.stringify({k:500}));localStorage.setItem('bit_wl',JSON.stringify({b:500,t:500}))}""")
    pg.goto(URL);pg.wait_for_timeout(2500)
    E=pg.evaluate
    chk(E("__bh.store.get('bit_owner',null)")=='', 'ilk açılış: sahip boş (misafir)')
    chk(E("__bh.S.catches.length")==1,'misafirin 1 avı var')
    chk(E("__bh.acOn({uid:'A'})")==False,'misafir A hesabına bağlanınca yeniden açılmıyor')
    chk(E("__bh.store.get('bit_owner')")=='A' and E("__bh.S.catches.length")==1,'misafirin avı A hesabına geçti')
    def nav(js):
        try: E(js)
        except Exception as e: pass
        pg.wait_for_load_state('load');pg.wait_for_timeout(2500)
    nav("__bh.acOn(null)")
    chk(E("__bh.store.get('bit_owner')")=='' ,'çıkış: sahip boş')
    chk(E("__bh.S.catches.length")==0 and E("__bh.store.get('bit_gear',null)")==None and E("__bh.ACC.k")==0,'çıkış: avlar, ekipman, kanca görünmüyor')
    chk(E("!!document.getElementById('accg')"),'çıkış: giriş ekranı açıldı')
    chk(E("JSON.parse(localStorage.getItem('bit_catches@A')).length")==1,'A hesabının avları telefonda saklı')
    chk(E("__bh.IDB.get('kv','catches').then(x=>x.length)")==0,'IndexedDB yedeği de boş (eski avlar geri gelmiyor)')
    E("document.getElementById('accg')&&document.getElementById('accg').remove()")
    chk(E("__bh.acOn({uid:'B'})")==False and E("__bh.S.catches.length")==0,'B hesabı girince A’nın avlarını görmüyor')
    E("__bh.S.catches.push({id:'200',fish:'Çipura'});__bh.saveCatches(true)")
    pg.wait_for_timeout(500)
    nav("__bh.acOn({uid:'A'})")
    chk(E("__bh.store.get('bit_owner')")=='A' and E("__bh.S.catches.map(c=>c.id).join()")=='100','A’ya geçince A’nın kendi avı geri geldi')
    chk(E("__bh.gear().rod.length")==1 and E("__bh.ACC.k")==500,'A’nın ekipmanı ve kancası geri geldi')
    nav("__bh.acOn({uid:'B'})")
    chk(E("__bh.S.catches.map(c=>c.id).join()")=='200','B’ye dönünce B’nin avı duruyor')
    nav("__bh.acOn(null)")
    E("document.getElementById('accg')&&document.getElementById('accg').remove()")
    E("__bh.S.catches.push({id:'300',fish:'Sargoz'});__bh.saveCatches(true)");pg.wait_for_timeout(500)
    nav("__bh.acOn({uid:'B'})")
    chk(sorted(E("__bh.S.catches.map(c=>c.id)"))==['200','300'],'misafirken eklenen av, girince hesaba eklendi')
    b.close()
print('SONUC',ok);sys.exit(0 if ok else 1)
