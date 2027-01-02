# Telefonun bildirim çubuğu (öykünücüde, GitHub'da çalışır: apk-test.yml "bildirim").
# APK yerel sayfayı açar (BH_TEST_HOME). Bildirim sunucudan (FCM yayını) ya da uygulamadan (köprü) gelir, çubuktan dokunulur,
# sayfaya giden hedef (bhGo) okunur. Hedefin doğru ekranı açtığı tarayıcı testinde: testler/test_v101.py.
import base64,io,json,os,re,subprocess,sys,threading,time,urllib.request,http.server,functools,websocket
PARCA=os.environ.get('PARCA','')
from datetime import date,timedelta
PK='app.bluehook.deneme';KOK=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','deneme');os.makedirs('shots',exist_ok=True);ok=True
def chk(c,m):
    global ok;print(('✅ ' if c else '❌ ')+m,flush=True);ok=ok and bool(c)
def sh(c,t=60):
    try:r=subprocess.run(c,shell=True,capture_output=True,text=True,timeout=t);return (r.stdout+r.stderr).strip()
    except subprocess.TimeoutExpired:return 'ZAMAN'
# sayfanın sonuna eklenen kayıt: telefonun ilettiği her hedef. Keşfet'i açan hedefler yalnız kaydedilir: GitHub'ın öykünücüsü Keşfet çizilince çöküyor
# (yayındaki v100 sayfasında da; telefonda sorun yok). O ekranların açıldığı testler/test_v101.py içinde denenir
EK=b"""<script>(()=>{const g=window.bhGo;window.bhGo=function(a,b){const L=JSON.parse(localStorage.getItem('__go')||'[]');L.push([a,b||'']);localStorage.setItem('__go',JSON.stringify(L));if(/^(post|cmt|sto):|^st$/.test(a))return;return g.apply(this,arguments)};})()</script>"""
BAS=b"<script>if(!localStorage.getItem('bit_onb'))for(const[k,v]of Object.entries({bit_onb:1,bit_accq:1,bit_set:{age:'adult',lang:'tr'}}))localStorage.setItem(k,JSON.stringify(v))</script>"
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
    def do_GET(self):
        if self.path.split('?')[0] in('/','/index.html'):
            b=open(os.path.join(KOK,'index.html'),'rb').read().replace(b'<head>',b'<head>'+BAS,1)+EK;self.send_response(200);self.send_header('content-type','text/html; charset=utf-8');self.send_header('content-length',str(len(b)));self.end_headers();self.wfile.write(b);return
        if self.path.startswith('/sw.js'):self.send_error(404);return
        super().do_GET()
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8099),functools.partial(Q,directory=KOK));threading.Thread(target=srv.serve_forever,daemon=True).start()
pid=lambda:sh(f'adb shell pidof {PK}')
class W:
    def __init__(s):
        s.n=0;son=None
        for _ in range(40):
            try:
                sh(f'adb forward tcp:9222 localabstract:webview_devtools_remote_{pid()}');T=json.load(urllib.request.urlopen('http://127.0.0.1:9222/json',timeout=5));u=[t for t in T if t.get('type')=='page'][0]['webSocketDebuggerUrl'];s.w=websocket.create_connection(u,timeout=40,suppress_origin=True)
                if s.e("typeof window.bhGo==='function'&&!!window.__bh&&document.readyState==='complete'") is True:return
            except Exception as x:son=x
            time.sleep(1.5)
        raise RuntimeError(f'sayfaya bağlanılamadı {son}')
    def e(s,x):
        s.n+=1;s.w.send(json.dumps({'id':s.n,'method':'Runtime.evaluate','params':{'expression':x,'awaitPromise':True,'returnByValue':True,'userGesture':True}}))
        while 1:
            m=json.loads(s.w.recv())
            if m.get('id')==s.n:return m.get('result',{}).get('result',{}).get('value')
GO="localStorage.getItem('__go')||'[]'"
def bekle(f,sn=15):
    t=time.time()
    while time.time()-t<sn:
        if f():return True
        time.sleep(.5)
    return False
def cubuk():
    # bu uygulamanın çubuktaki bildirimleri: {başlık}
    o=sh('adb shell dumpsys notification --noredact',60);o=o.split('Notification List:')[1] if 'Notification List:' in o else o;o=re.split(r'\n  [A-Z]\w.*?:\n',o)[0];r=set()
    for q in re.split(r'NotificationRecord\(',o)[1:]:
        if f'pkg={PK}' in q.split('\n')[0]:
            m=re.search(r'android\.title=\w+ \((.*?)\)\n',q);m and r.add(m[1])
    return r
def resim(ad):
    # çıktı dosyası indirilemeyen yerde de bakılabilsin diye küçük hâli günlüğe yazılır: RESIM ad base64
    from PIL import Image
    try:
        b=subprocess.run(['adb','exec-out','screencap','-p'],capture_output=True,timeout=30).stdout;open(f'shots/{ad}.png','wb').write(b);i=Image.open(io.BytesIO(b)).convert('RGB');i.thumbnail((300,660));o=io.BytesIO();i.save(o,'JPEG',quality=45);print('RESIM',ad,base64.b64encode(o.getvalue()).decode(),flush=True)
    except Exception as h:print('resim yok',ad,repr(h)[:120],flush=True)
tirnak=lambda s:"'"+s.replace("'","'\\''")+"'"
def sunucu(t,b,tag,go):
    c=f'am broadcast -a com.google.android.c2dm.intent.RECEIVE -n {PK}/com.google.firebase.iid.FirebaseInstanceIdReceiver --es t {tirnak(t)} --es b {tirnak(b)} --es tag {tirnak(tag)} --es go {tirnak(go)}';return subprocess.run(['adb','shell',c],capture_output=True,text=True).stdout
NR=[0]
# telefonun olay kaydı: dokunuş bildirime gerçekten ulaştı mı (ulaştıysa bir daha dokunulmaz; hedef gelmezse hata uygulamadadır)
tik=lambda:len(re.findall('notification_clicked.*'+re.escape(PK),sh('adb logcat -b events -d')))
def dokun(t):
    n=tik()
    for tur in range(3):
        sh('adb shell cmd statusbar expand-notifications');son=None
        for i in range(7):
            time.sleep(.6);sh('adb shell uiautomator dump /sdcard/u.xml');x=sh('adb shell cat /sdcard/u.xml');m=re.search(r'text="'+re.escape(t)+r'"[^>]*?bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"',x);a=[int(v) for v in m.groups()] if m else None
            # yer iki kez aynı çıkınca dokunulur: çubuk o sırada kaymıyor
            if a and a==son:break
            son=a;a=None
            if not son and i==2:sh('adb shell cmd statusbar expand-notifications')
        if a:
            if NR[0]<2:NR[0]+=1;resim(f'once{NR[0]}')
            X,Y=(a[0]+a[2])//2,(a[1]+a[3])//2;sh([f'adb shell input tap {X} {Y}',f'adb shell input swipe {X} {Y} {X} {Y} 90',f'adb shell input tap 160 {Y+4}'][tur])
            if bekle(lambda:tik()>n,5):return True
        print('  dokunuş ulaşmadı, yeniden',t,a,flush=True);print(sh("adb logcat -b all -d -t 300 | grep -iE 'falsing|clicker|StatusBarN|sysui|notification_|am_|wm_' | tail -12"),flush=True);resim(f'ulasmadi{tur}');sh('adb shell cmd statusbar collapse');time.sleep(1)
    print('  dump',sh('adb shell uiautomator dump /sdcard/u.xml')[:200],flush=True);resim('bulunamadi');return False
def coktu():
    # öykünücünün kendisi kapandı (uygulama değil): parça yeni öykünücüde bir kez daha koşulur
    return not re.search(r'emulator-\d+\s+device',sh('adb devices'))
def oldu():
    print('  PID',pid(),sh("adb logcat -b events -d | grep -E 'am_(proc_died|kill|crash|anr|proc_start|wtf|low_memory)' | grep -E 'bluehook|low_mem|webview' | tail -14",20),flush=True);print(sh("adb logcat -d | grep -E 'bluehook|Bluehook|libc  |DEBUG|lmkd|lowmemory|cr_|chromium|WebView' | grep -vE 'finsky|Finsky' | tail -45",20)[-7000:],flush=True);resim('teshis')
    print(sh('adb logcat -b crash -d | tail -25',20)[:2500],flush=True)

    # öykünücü kapandıysa nedeni
    print('  TEŞHİS',sh('adb devices').replace('\n',' '),'| qemu:',sh('pgrep -af qemu-system | cut -c1-90'),'| yük',sh('cat /proc/loadavg'),'| bellek',sh("free -m | sed -n 2p"),flush=True)
ev=lambda:(sh('adb shell input keyevent 3'),time.sleep(1))
def ac():sh(f'adb shell am start -n {PK}/{PK}.MainActivity');time.sleep(1)
d=lambda i:(date.today()+timedelta(i)).isoformat();gecen=lambda:int(time.time()*1000)
# ad, kaynak (s sunucu, u uygulama), etiket, hedef
L=[('Mesaj','s','msgu1','msg:u1'),('Mesaj istegi','s','msgu2','msg:u2'),('Arkadaslik istegi','s','frr1','fr'),('Yeni arkadas','s','far2','fr'),('Yeni takipci','s','fou3','fol'),('Begeni','s','lkp1','post:p1'),('Yorum','s','cmp1','cmt:p1'),('Yanit','s','rpp1','cmt:p1'),('Yorumda etiket','s','mnp1','cmt:p1:c9'),('Gonderide etiket','s','tpp1','post:p1'),('Hikaye etiketi','s','tss1','sto:s1'),('Hikaye begenisi','s','sls1u4','st'),('Sert hava',"s",f'wx{d(0)}_same','wx'),('Benzer tek','s',f'hb{d(1)}','hb:m1:123'),('Benzer cok','s',f'hb{d(2)}','hb'),('Takip doldu','s','hbxk1','hb'),
 ('Uyg mesaj','u','msgu5','msg:u5'),('Uyg istek','u','frr5','fr'),('Gunun geliyor','u','pnLevrek','pn:Levrek'),('Mera tek','u','sn','mera:m1'),('Mera cok','u','sn','mera:m1,m2,m3'),('Hatirlatici','u','remr1','rem')]
def gonder(w,x,t):
    if x[1]=='s':sunucu(t,'deneme yazisi',x[2],x[3])
    else:w.e('BluehookAndroid.note('+json.dumps(json.dumps({'t':t,'b':'deneme yazisi','tag':x[2],'go':x[3],'x':gecen()+36*10**5}))+')')
def _son(tip,h,iz):
    import traceback;traceback.print_exception(tip,h,iz)
    if coktu() and os.environ.get('TUR')=='1':print('ÖYKÜNÜCÜ ÇÖKTÜ, yeniden denenecek',flush=True);open('coktu','w').write('1');os._exit(0)
    oldu();os._exit(1)
sys.excepthook=_son
print(sh('adb root'));time.sleep(4);print(sh('adb wait-for-device; adb reverse tcp:8099 tcp:8099'),sh('adb install -r test.apk',180))
for p in('ACCESS_FINE_LOCATION','ACCESS_COARSE_LOCATION','CAMERA','POST_NOTIFICATIONS'):sh(f'adb shell pm grant {PK} android.permission.{p}')
sh('adb shell settings put global heads_up_notifications_enabled 0');sh('adb shell svc power stayon true');ac();time.sleep(20)
try:w=W()
except RuntimeError:
    # öykünücü ilk açılışta çok yoğun, sayfa siyah kalabiliyor
    resim('ilk');sh(f'adb shell am force-stop {PK}');time.sleep(3);ac();time.sleep(15);w=W()
print('APK',w.e('BluehookAndroid.ver()'),'sayfa',w.e('BH_V'));chk(w.e('BluehookAndroid.ver()')=='1.10' and w.e('BH_V')>=101,'sürümler')
w.e("localStorage.setItem('__go','[]')");resim('acilis')
temiz=lambda:w.e("BluehookAndroid.clearNotes('[\"*\"]')")
def sina(durum,X):
    global w
    for i,x in enumerate(X):
        t=f'{x[0]} {durum}'
        try:
            # önceki satırın ekranı kapanır: bakılan ekranın bildirimi kural gereği çubuktan kalkar
            w.e("(()=>{for(let i=0;i<4;i++)__bh.bhStep();__bh.showTab('fish')})()");w.e("localStorage.setItem('__go','[]')");temiz();gonder(w,('','u','msgkal','msg:kal'),'Kalan')
            if durum=='arkada' and x[1]=='s':ev()
            gonder(w,x,t);g=bekle(lambda:t in cubuk(),10)
            if durum=='arkada' and x[1]!='s':ev()
            if durum=='kapali':
                ev();
                for _ in range(8):
                    sh(f'adb shell am kill {PK}');time.sleep(1)
                    if not pid():break
                if pid():sh(f'adb shell kill -9 {pid()}');time.sleep(1)
                g=g and not pid() and t in cubuk()
            k=dokun(t)
            if durum=='kapali':w=W()
            v=bekle(lambda:json.loads(w.e(GO) or '[]')==[[x[3],x[2]]],15);k=k or v;c=cubuk();chk(g and k and v and t not in c and 'Kalan' in c,f'{t}: {w.e(GO)}'+('' if g and k and t not in c and 'Kalan' in c else f' geldi={g} dokunuldu={k} çubuk={c}'))
            if not(g and k and v and t not in c and 'Kalan' in c):resim('hata_'+re.sub(r'\W','_',t));print(sh("adb logcat -d -t 400 | grep -E 'Bluehook|ActivityTaskManager|AndroidRuntime|NotificationService|chromium' | tail -14"),flush=True)
        except Exception as h:
            if coktu():raise
            chk(False,f'{t}: {h!r}');oldu();sh('adb shell cmd statusbar collapse');ac();w=W()
if PARCA[:-1] in('acik','arkada','kapali'):
    sina(PARCA[:-1],L[int(PARCA[-1])-1::3]);print('SONUC',ok);sys.exit(0 if ok else 1)
if not PARCA:sina('acik',L);sina('arkada',L);sina('kapali',L)
# son uygulamalardan açınca eski hedef yeniden açılmaz
w.e("localStorage.setItem('__go','[]')");ev();ac();time.sleep(4);chk(w.e(GO)=='[]','simgeden açınca eski hedef yeniden açılmıyor')
# uygulama açıkken sistem kapatırsa: yeniden açılınca telefon son dokunuşu bir daha verir, hedef yinelenmez; sonraki bildirim yine çalışır
temiz();ev();sunucu('Son dokunus','x','msgs','msg:s');bekle(lambda:'Son dokunus' in cubuk());dokun('Son dokunus');chk(bekle(lambda:json.loads(w.e(GO))==[['msg:s','msgs']]),'dokunuş geldi');w.e("localStorage.setItem('__go','[]')");time.sleep(1);sh(f'adb shell kill -9 {pid()}');time.sleep(2);ac();w=W();time.sleep(4);chk(w.e(GO)=='[]',f'uygulama kapanıp açılınca eski hedef yeniden açılmıyor {w.e(GO)}')
sunucu('Yeni dokunus','x','msgs','msg:s');bekle(lambda:'Yeni dokunus' in cubuk());dokun('Yeni dokunus');chk(bekle(lambda:json.loads(w.e(GO))==[['msg:s','msgs']]),'aynı kişiden sonraki bildirim yine açılıyor')
# hedefler karışmaz: birlikte duran bildirimler
temiz();w.e("localStorage.setItem('__go','[]')");ev()
for a,g,t in(('msga','msg:a','Kisi A'),('fra','fr','Kisi D'),('fob','fol','Kisi E'),('msgb','msg:b','Kisi B'),('lkz','post:z','Kisi C')):sunucu(t,'x',a,g)
bekle(lambda:len(cubuk())>=5);dokun('Kisi B');chk(bekle(lambda:json.loads(w.e(GO))==[['msg:b','msgb']]) and {'Kisi A','Kisi C','Kisi D','Kisi E'}<=cubuk(),f'birlikte duran beş bildirimden dokunulanın hedefi {w.e(GO)}')
if PARCA=='kalan':
    # telefonun kendi denetimi: başka bir uygulamanın (kabuk) bildirimleriyle aynı dokunuş
    temiz();ev()
    for q in 'abc':sh(f"adb shell cmd notification post -t 'Kabuk {q}' -c broadcast k{q} deneme")
    time.sleep(2);sh('adb shell cmd statusbar expand-notifications');time.sleep(2);sh('adb logcat -b events -c');sh('adb shell uiautomator dump /sdcard/u.xml');x=sh('adb shell cat /sdcard/u.xml')
    for q in 'abc':
        m=re.search(r'text="Kabuk '+q+r'"[^>]*?bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"',x)
        if m:a=[int(v) for v in m.groups()];sh(f'adb shell input tap {(a[0]+a[2])//2} {(a[1]+a[3])//2}');time.sleep(2);print('  kabuk',q,a,sh('adb logcat -b events -d | grep notification_clicked'),flush=True);sh('adb logcat -b events -c');sh('adb shell cmd statusbar expand-notifications');time.sleep(1.5)
    sh('adb shell cmd statusbar collapse')
    for a,g,t in(('msga','msg:a','Kisi A'),('fob','fol','Kisi E'),('lkz','post:z','Kisi C')):sunucu(t,'x',a,g)
    time.sleep(3)
# silme: tek etiket, önek
w.e("BluehookAndroid.clearNotes('[\"msga\"]')");chk(bekle(lambda:'Kisi A' not in cubuk() and 'Kisi C' in cubuk(),8),'görülen bildirim tek başına kalkıyor');w.e("BluehookAndroid.clearNotes('[\"lk*\"]')");chk(bekle(lambda:'Kisi C' not in cubuk(),8),'önekle kalkıyor')
# aynı etiket üst üste: tek bildirim; aynı olay sunucudan ve uygulamadan: tek bildirim, görüldükten sonra ötekinden gelen çıkmaz
temiz();gonder(w,('','u','msgk','msg:k'),'Ikiz uyg');sunucu('Ikiz sun','x','msgk','msg:k');time.sleep(3);c=cubuk();chk(len([x for x in c if x.startswith('Ikiz')])==1,f'aynı olay tek bildirim {c}')
temiz();gonder(w,('','u','msgq','msg:q'),'Gor uyg');bekle(lambda:'Gor uyg' in cubuk());w.e("BluehookAndroid.clearNotes('[\"msgq\"]')");time.sleep(1);sunucu('Gor sun','x','msgq','msg:q');time.sleep(3);chk(not [x for x in cubuk() if x.startswith('Gor')],'görülmüş olayın öteki bildirimi çıkmıyor');sunucu('Gor yeni','x','msgq','msg:q');chk(bekle(lambda:'Gor yeni' in cubuk(),8),'sonraki yeni mesaj çıkıyor')
# süre: uygulama kapalıyken de kalkar
temiz();w.e('BluehookAndroid.note('+json.dumps(json.dumps({'t':'Sureli','b':'x','tag':'sn','go':'mera:m1','x':gecen()+25000}))+')');gonder(w,('','u','pnA','pn:A'),'Suresiz');g=bekle(lambda:'Sureli' in cubuk(),8);ev();sh(f'adb shell am kill {PK}');time.sleep(1);p=pid();chk(g and bekle(lambda:'Sureli' not in cubuk(),60) and 'Suresiz' in cubuk(),f'zamanı geçen bildirim kendiliğinden kalkıyor (uygulama {"açık" if p else "kapalı"})')
ac();w=W();w.e('BluehookAndroid.note('+json.dumps(json.dumps({'t':'Gecmis','b':'x','tag':'sn','go':'mera:m1','x':gecen()-1000}))+')');time.sleep(2);chk('Gecmis' not in cubuk(),'zamanı geçmiş olan hiç çıkmıyor')
# eski sayfa: hedefsiz köprü
temiz();w.e("localStorage.setItem('__go','[]')");w.e("BluehookAndroid.notify('Eski','x','eski1')");bekle(lambda:'Eski' in cubuk());k=dokun('Eski');time.sleep(3);chk(k and w.e(GO)=='[]' and 'Eski' not in cubuk(),'hedefsiz eski çağrı uygulamayı açıyor, hata yok')
c=sh("adb logcat -d | grep -E 'FATAL EXCEPTION|Bluehook: .*failed' | head");chk(not c,f'çökme ve hata yok {c[:300]}');print('SONUC',ok);sys.exit(0 if ok else 1)
