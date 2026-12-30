# Yoruma yanıt ve bildirimden gönderi açma testi: python3 testler/test_yanit.py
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
    r=E("""__bh.cmThread([{id:1,u:'ali',x:'Güzel balık'},{id:2,u:'veli',x:'Hangi yem?'},{id:3,u:'can',x:'@ali teşekkürler'},{id:4,u:'ali',x:'@veli boru kurdu'},{id:5,u:'mehmet balik',x:'@ali katılıyorum'},{id:6,u:'zz',x:'@yok kimse'},{id:7,u:'ali',x:'@mehmet balik sağol'}]).map(c=>c.id+(c._re?'>'+c._re:''))""")
    print(r)
    chk(r==['1','3>ali','2','4>veli','5>ali','7>mehmet balik','6'],'yanıtlar doğru yorumun altına diziliyor')
    E("showTab('comm')");pg.wait_for_timeout(800)
    res=E("""(async()=>{const F=__bh.FR;F.on=true;F.uid='me';__bh.FB.user={uid:'me'};const P=__bh.CM;__bh.KSF.on=true;__bh.KSF.pub=[Object.assign({},P[0],{fs:true,col:'posts',id:'p1',uid:'other',lk:2,cm:3,ts:Date.now()-3600e3})];
      __bh.KSF.cm['p1']=[{id:'a',uid:'u1',u:'ali_surf',x:'Helal olsun, çok güzel!',ts:Date.now()-50*60e3},{id:'b',uid:'me',u:'ozcan',x:'@ali_surf sağol kardeşim 🙏',ts:Date.now()-40*60e3},{id:'c',uid:'u2',u:'deniz',x:'Hangi yemle aldın?',ts:Date.now()-20*60e3}];
      __bh.KSF.cmUn['p1']=()=>{};__bh.renderComm();window.scrollTo(0,0);__bh.cmGoPost('p1',{cm:1});await new Promise(r=>setTimeout(r,900));
      const bx=document.querySelector('[data-cmbx="f:p1"]');const c0=document.querySelector('[data-kp="f:p1"] .kpC');const o={txt:bx?bx.innerText:'YOK',ind:bx?bx.querySelectorAll('.cmR').length:0,sc:c0.style.boxShadow?1:0,fr:__bh.FR.uid,pos:document.querySelectorAll('.card').length};
      bx.querySelector('[data-cmre]').click();o.val=bx.querySelector('.cmIn').value;
      return o})()""")
    print(res)
    chk('Yanıtla' in res['txt'],'Yanıtla düğmesi görünüyor')
    chk(res['ind']==1,'yanıt girintili')
    chk(res['val']=='@ali_surf ','Yanıtla’ya basınca kutuya @kullanıcıadı geliyor')
    chk(res['sc']==1,'bildirimden gelince gönderi ve yorumları açılıp vurgulandı')
    chk(not errs,'sayfa hatası yok '+str(errs[:2]))
    b.close()
print('SONUC',ok);sys.exit(0 if ok else 1)
