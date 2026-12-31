# v94: silinen kayıt geri gelmiyor, internetsiz paylaşım sırası, "Meralarıma da kaydet", yeni resimler: python3 testler/test_v94.py [bölüm…]
# Sahte sunucu ve yardımcılar test_v93'ten alınır.
import os, sys, shutil, signal, tempfile
_t=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'test_v93.py'),encoding='utf8').read();exec(_t[:_t.index('def esitle(b):')]);EK=os.environ.get('EK','/tmp/v94');os.makedirs(EK,exist_ok=True)
# __kes: bağlantı yok (hata döner) · __as: bağlantı ölü (hiç yanıt gelmez); ikisi de yeniden açılışta sürer
MOD['firestore']=FS.replace("if(window.__kes)throw","if(window.__as)await new Promise(()=>{});if(window.__kes)throw",1)
# sorgu sonucundaki kayıtların adresi (d.ref): hesap silme bununla siler
FS=MOD['firestore'];assert 'getDocs=async q=>window.__kes' in FS
MOD['firestore']=FS.replace("getDocs=async q=>window.__kes","getDocs=async q=>rf(q,await gd0(q)),rf=(q,r)=>{(r.docs||[]).forEach(d=>{try{d.ref={path:q.path+'/'+d.id}}catch(e){}});return r},gd0=async q=>window.__kes",1)
MOD['storage']=MOD['storage'].replace("uploadString=async()=>{}","uploadString=async r=>{if(window.__as)await new Promise(()=>{});if(window.__kes)throw {code:'storage/retry-limit-exceeded'};window.__yuk=(window.__yuk||[]).concat(r.p)}")
_sun=sunucu;RED=set();ILK={}
def sunucu(op,p,v=None):
    if op=='set' and p.startswith(('posts/','fposts/','stories/')):
        if p.split('/')[0] in RED or p in D:return {'e':'permission-denied'} # kurallar: var olan gönderi yeniden yazılamaz
        ILK[p]=ILK.get(p,0)+1
    return _sun(op,p,v)
AGJ="Object.defineProperty(navigator,'onLine',{get:()=>!window.__kes});window.__kes=localStorage.getItem('t_kes')==='1';window.__as=localStorage.getItem('t_as')==='1';"
_tel=tel
def tel(b,*a,**k):
    class B: # her sayfada ağ durumu açılıştan itibaren geçerli
        def new_context(s,**x):
            cx=b.new_context(**x);cx.add_init_script(AGJ);return cx
    return _tel(B(),*a,**k)
def ag(pg,on,olu=False):pg.evaluate("([k,a])=>{localStorage.setItem('t_kes',k?'1':'0');localStorage.setItem('t_as',a?'1':'0');window.__kes=k;window.__as=a;if(!k&&!a)window.dispatchEvent(new Event('online'))}",[not on and not olu,olu])
def ac(pg):pg.reload();pg.wait_for_function('window.__bh');pg.wait_for_timeout(900)
F='data:image/jpeg;base64,/9j/4AAQSkZJRgABAQAAAQABAAD/2wBDAP//////////////////////////////////////////////////////////////////////////////////////wAALCAABAAEBAREA/8QAFAABAAAAAAAAAAAAAAAAAAAAA//EABQQAQAAAAAAAAAAAAAAAAAAAAD/2gAIAQEAAD8AN//Z'
AV=lambda i,**k:{'id':i,'fish':'Levrek','len':'50','w':1000,'bait':'Karides','date':'1 Aralık 2026','time':'06:00','cx':{'t':'06:00','p':1012,'ta':15},'score':70,'photo':F,**k}
U_=lambda p:D.get('users/me/'+p);IDL=lambda pg:pg.evaluate("__bh.S.catches.map(c=>c.id).join()")
YEDEK="JSON.stringify(Object.fromEntries(Object.entries(localStorage).filter(([k])=>!k.startsWith('t_'))))"
GERI="j=>{Object.keys(localStorage).filter(k=>!k.startsWith('t_')).forEach(k=>localStorage.removeItem(k));const o=JSON.parse(j);for(const k in o)localStorage.setItem(k,o[k])}" # diske yazılmadan kapanan uygulama: localStorage eski haline döner
def silme(b):
    hesap('me');A=tel(b,ek={'bit_catches':[AV('5'),AV('6'),AV('7')],'bit_meras':[{'id':'m1','lat':36.8,'lon':30.6,'nm':'Koy','nt':'','at':5}],'bit_gear':{'own':['Kurt'],'rod':[{'id':'1','md':'Emblem'}]}});E=A.evaluate;W=A.wait_for_timeout
    chkB(A,lambda:U_('meras/m1') and all(U_('catches/'+i) for i in '567') and E("!__bh.CS.busy&&!!__bh.store.get('bit_cs_me',{})['7']"),'başlangıç: hepsi hesapta')
    # Özcan'ın adımları: internetsiz aç, mera ve av kaydet, bağlan, aynı oturumda sil
    ag(A,False);ac(A);E(EKLE,['m2','Yeni mera']);E(GE,['rod',{'id':'2','md':'Yeni kamış'}]);E("c=>{__bh.S.catches.push(c);__bh.saveCatches(true)}",AV('8'));W(900);chk(U_('meras/m2')is None and U_('catches/8')is None,'internetsizken gitmiyor');ag(A,True)
    chkB(A,lambda:U_('meras/m2') and U_('gear/rod_2') and U_('catches/8') and E("!__bh.HS.busy&&!__bh.CS.busy&&!Object.keys(__bh.store.get('bit_hsu',{})).length"),'bağlanınca kendiliğinden gidiyor')
    j=E(YEDEK);SA="()=>{__bh.meraSave(__bh.meraList().filter(m=>m.id!=='m2'));const G=__bh.gear();G.rod=G.rod.filter(x=>x.id!=='2');G.own=[];__bh.gearSave(G);__bh.csDel('8');__bh.S.catches=__bh.S.catches.filter(c=>c.id!=='8');__bh.S.catches.find(c=>c.id==='5').note='değişti';__bh.saveCatches(false)}"
    ag(A,True,olu=True);E(SA);W(900);chk(not U_('meras/m2').get('del') and MR(A)==['Koy'],'bağlantı ölüyken silinen telefonda kalkıyor, sunucuya henüz gitmiyor')
    E(GERI,j);ag(A,True);ac(A);hazir(A);chkB(A,lambda:MR(A)==['Koy'] and GR(A,'rod')==['Emblem'] and GR(A,'own')==[] and IDL(A)=='5,6,7','uygulama kapanıp açılınca silinen mera, ekipman, yem ve av geri gelmiyor')
    chkB(A,lambda:U_('meras/m2').get('del') and U_('gear/rod_2').get('del') and U_('catches/8')is None and U_('catches/5').get('note')=='değişti','silme ve değişiklik açılınca sunucuya da gidiyor')
    # silme sunucuya gitmiş, telefondaki kayıt eskiye dönmüş
    j=E(YEDEK);E("()=>{__bh.meraSave([]);__bh.csDel('7');__bh.S.catches=__bh.S.catches.filter(c=>c.id!=='7');__bh.saveCatches(false)}");chkB(A,lambda:U_('meras/m1').get('del') and U_('catches/7')is None and E("!__bh.CS.busy&&!__bh.HS.busy"),'bağlıyken silme gidiyor');W(300);E(GERI,j);ac(A);hazir(A);W(1200);chk(MR(A)==[] and IDL(A)=='5,6' and U_('catches/7')is None,'silinen av sunucuya yeniden yüklenmiyor')
    # öteki telefonda silinen av da eski kopyadan dönmez; gönderilmemiş av ise kaybolmaz
    j=E(YEDEK);D.pop('users/me/catches/6');E("__bh.csSync()");chkB(A,lambda:IDL(A)=='5','öteki telefonda silinen kalkıyor');W(300);E(GERI,j);ac(A);hazir(A);W(900);chk(IDL(A)=='5' and U_('catches/6')is None,'o da geri gelmiyor')
    ag(A,False);j=E(YEDEK);E("c=>{__bh.S.catches.push(c);__bh.saveCatches(true)}",AV('9'));E(EKLE,['m3','Son']);W(500);E(GERI,j);ac(A);W(500);chk(IDL(A)=='5,9' and MR(A)==['Son'],'diske yazılmadan kapanınca yeni av ve mera da kaybolmuyor');ag(A,True);chkB(A,lambda:U_('catches/9') and U_('meras/m3'),'ve hesaba gidiyor')
    # yanıtı gelmeyen istek eşitlemeyi kilitlemez
    E("__bh.HS.wait=500;__bh.CS.wait=600");ag(A,True,olu=True);E("()=>{__bh.meraSave([]);__bh.csDel('9');__bh.S.catches=__bh.S.catches.filter(c=>c.id!=='9');__bh.saveCatches(false)}");W(900);E("localStorage.setItem('t_as','0');window.__as=false");chkB(A,lambda:U_('meras/m3').get('del') and U_('catches/9')is None,'yanıt gelmeyen istekten sonra kendiliğinden yeniden deneniyor')
    # hesap değiştikten sonra eskiye dönen telefon
    hesap2=D.update({'users/x':{'age':'adult','lang':'tr','uname':'x'},'usernames/x':{'uid':'x'},'pub/x':{'uname':'x','name':'X'},'users/x/meras/mx':{'lat':1,'lon':2,'nm':'X merası','nt':'','up':5}});E(EKLE,['m4','Me merası']);chkB(A,lambda:U_('meras/m4') and E("!__bh.HS.busy"),'iki hesap: hazırlık');W(300);j=E(YEDEK);git(A,"__giris('x')");chkB(A,lambda:MR(A)==['X merası'],'öteki hesap kendi merasını görüyor');W(400)
    E(GERI,j);ac(A);hazir(A);chkB(A,lambda:MR(A)==['X merası'] and E("__bh.store.get('bit_owner')")=='x','hesap değişimi diske yazılmadan kapanınca hesaplar karışmıyor');W(600);chk(not any(k.startswith('users/x/') and ('m4' in k or '/catches/' in k) for k in D),'önceki hesabın kaydı yeni hesaba gitmiyor')
    git(A,"__giris('me')");chkB(A,lambda:MR(A)==['Me merası'] and IDL(A)=='5','geri dönünce kendi kayıtları yerinde');chk(not A.E,f'sayfa hatası yok {A.E[:2]}')
def oldur(b):
    # gerçek tarayıcı süreci öldürülür: localStorage diske yazılmamış olur
    hesap('me');d=tempfile.mkdtemp(prefix='bhv94');pw=b
    def yeni():
        cx=pw.chromium.launch_persistent_context(d,viewport={'width':400,'height':860},service_workers='block');cx.add_init_script(AGJ)
        class B:new_context=lambda s,**k:cx
        return _tel(B(),ek={'bit_meras':[{'id':'m1','lat':36.8,'lon':30.6,'nm':'Koy','nt':'','at':5}],'bit_catches':[AV('5'),AV('6')]})
    A=yeni();A.wait_for_timeout(6000);A.evaluate("f=>{__bh.S.catches[0].photo=f;__bh.saveCatches(false)}",'data:image/jpeg;base64,'+'A'*600000);A.wait_for_timeout(1500);ag(A,True,olu=True);A.evaluate("localStorage.setItem('t_as','0')")
    A.evaluate("()=>{__bh.meraEdit('m1')}");A.click('#mrD');A.click('#mrD');A.evaluate("()=>{__bh.csDel('6');__bh.S.catches=__bh.S.catches.filter(c=>c.id!=='6');__bh.saveCatches(false)}");A.wait_for_timeout(1500);chk(MR(A)==[] and not U_('meras/m1').get('del'),'mera iki dokunuşla silindi, sunucuya gitmeden')
    for p in os.listdir('/proc'):
        try:
            if p.isdigit() and ('user-data-dir='+d).encode() in open(f'/proc/{p}/cmdline','rb').read():os.kill(int(p),signal.SIGKILL)
        except OSError:pass
    time.sleep(1);A=yeni();chkB(A,lambda:MR(A)==[] and IDL(A)=='5' and U_('meras/m1').get('del') and U_('catches/6')is None,'uygulama öldürülüp açılınca silinen mera ve av geri gelmiyor, silme sunucuya gidiyor');A.context.close();shutil.rmtree(d,ignore_errors=True)
PAY="([i,to,st,note])=>{const c=i==null?null:__bh.S.catches.find(c=>c.id===i),f=c?c.photo:'"+F+"';__bh.poForm({src:f,out:f,bg:'',rt:'o',ov:[],c,to,loc:'yok',reg:'',note:note||'',tg:[],st})}"
def sira(b):
    hesap('me');D['wallet/me']={'b':20,'t':20,'d':'','n':0};P=tel(b,ek={'bit_catches':[AV(f'10{i}') for i in range(7)],'bit_pro':{'on':1}});E=P.evaluate;W=P.wait_for_timeout
    PS=lambda c='posts/':[k for k in list(D) if k.startswith(c) and k.count('/')==1];KU=lambda:E("__bh.IDB.get('kv','shq').then(L=>(L||[]).length)");TO=lambda:E("window.__to||''")
    def pay(*a):P.wait_for_function("__bh.KSF.on");E("()=>{window.__to='';if(!window.__tm){window.__tm=1;new MutationObserver(()=>{const t=document.querySelector('#cmToast');if(t&&t.textContent)window.__to=t.textContent}).observe(document.documentElement,{childList:true,subtree:true,characterData:true})}}");E(PAY,list(a));P.click('#pfG');P.wait_for_function("!document.querySelector('#pocp')||(document.querySelector('#pfG')&&!document.querySelector('#pfG').disabled)",timeout=15000)
    P.wait_for_function("__bh.KSF.on&&__bh.ACC.b===20")
    pay('100','all',False,'');P.wait_for_function("window.__to",timeout=8000);chk(len(PS())==1 and KU()==0 and 'Paylaşıldı' in TO() and E("__bh.S.catches[0].kn")==1,f'internet varken eskisi gibi hemen gidiyor {TO()!r}');E("__bh.store.set('bit_wlp',[])")
    ag(P,False);pay('101','all',True,'not');t=TO();chk(t=='İnternete bağlanınca kendiliğinden paylaşılacak.',f'internetsiz: {t!r}');chk(len(PS())==1 and KU()==1,'sırada, henüz gitmedi')
    E("__bh.showTab('log')");W(300);r=lambda:E("(document.querySelector('.pfw')||{}).textContent||''").strip();chk(r()=='+10 kanca bekliyor · internete bağlanınca eklenecek',f'Profil satırı {r()!r}');P.screenshot(path=EK+'/sirada.png')
    E("__bh.shDup(__bh.S.catches.find(c=>c.id==='101'))");W(100);chk('sırada bekliyor' in TO(),'aynı av ikinci kez sıraya girmiyor');pay('102','fr',False,'');pay('103','all',False,'');E("__bh.showTab('log')");W(200);chk(KU()==3 and r().startswith('+25 '),f'arka arkaya paylaşımlar toplanıyor {r()!r}')
    ac(P);P.wait_for_function("__bh.KSF.on",timeout=15000);W(1800);chk(KU()==3 and len(PS())==1,'uygulama kapanıp açılınca sıra duruyor');E("__bh.store.set('bit_wlp',__bh.store.get('bit_wlp',[]).map(p=>({...p,at:Date.now()-5*864e5})));__bh.showTab('log')");W(200);chk(r().startswith('+25 '),'günler geçse de sıradakinin kancası düşmüyor')
    # sıradayken silinen av
    E("__bh.csDel('103');__bh.S.catches=__bh.S.catches.filter(c=>c.id!=='103');__bh.saveCatches(false)");chkB(P,lambda:KU()==2,'silinen av sıradan çıkıyor');E("__bh.csDel('102');__bh.S.catches=__bh.S.catches.filter(c=>c.id!=='102');__bh.saveCatches(false)");chkB(P,lambda:KU()==1 and r().startswith('+10 '),'bekleyen kancası da kalkıyor')
    # başka hesap
    D.update({'users/x':{'age':'adult','lang':'tr','uname':'x'},'usernames/x':{'uid':'x'},'pub/x':{'uname':'x','name':'X'}});E("localStorage.setItem('t_kes','0')");git(P,"__giris('x')");P.wait_for_function("__bh.KSF.on",timeout=15000);W(2500);chk(len(PS())==1 and KU()==1,'başka hesaptan gitmiyor')
    E("__bh.showTab('log')");W(200);chk(r()=='','başka hesapta bekleyen satırı yok');git(P,"__giris('me')");chkB(P,lambda:len(PS())==2,'kendi hesabına dönünce kendiliğinden gidiyor',20);chkB(P,lambda:KU()==0,'sıra boşalıyor')
    n=[D[k] for k in PS() if D[k].get('cid')=='101'];chk(len(n)==1 and n[0]['uid']=='me' and n[0]['note']=='not' and n[0]['fish']=='Levrek' and n[0]['ph'] and n[0]['cx'],'gönderi eksiksiz: açıklama, av, fotoğraf');chkB(P,lambda:len(PS('stories/'))==1,'"Hikayende de paylaş" açıksa hikaye de gidiyor')
    chk(E("__bh.wlP().length")==1 and E("!__bh.wlP()[0].q&&Date.now()-__bh.wlP()[0].at<60000"),'kanca artık sunucunun onayını bekliyor');D['wallet/me/aw/101']={'a':10};D['wallet/me']={'b':30,'t':30,'d':time.strftime('%Y-%m-%d',time.gmtime()),'n':1};E("__bh.showTab('log')");chkB(P,lambda:r()=='' and '30' in P.inner_text('.pft b'),'sunucu verince satır kalkıyor, sayı artıyor')
    ac(P);hazir(P);W(2500);chk(len(PS())==2 and all(v==1 for v in ILK.values()),'yeniden açılınca ikinci kez gitmiyor')
    # bağlantı var görünüyor ama yanıt yok
    P.wait_for_function("__bh.KSF.on");E("__bh.SQ.ms=700;__bh.HS.wait=600;__bh.CS.wait=500;window.__as=1");pay('104','all',False,'');chk('kendiliğinden' in TO() and KU()==1,'yanıt gelmeyince sıraya geçiyor');W(300);E("window.__as=0");ac(P);chkB(P,lambda:len([k for k in PS() if D[k].get('cid')=='104'])==1 and KU()==0,'yeniden açılınca bir kez gidiyor',20)
    # yazıldı ama yanıtı kayboldu: ikinci deneme yeni gönderi açmaz
    P.wait_for_function("__bh.KSF.on");i=PS();q=[k for k in i if D[k].get('cid')=='104'][0].split('/')[1];E("async q=>{__bh.SQ.L.push({id:q,o:'me',to:'all',d:{k:'c',fish:'Levrek',cid:'104'},im:'',c:'104',k:1,t:1,at:Date.now()});await __bh.sqFlush()}",q);chkB(P,lambda:KU()==0 and len(PS())==len(i),'ikinci kez paylaşılmıyor')
    # ret: sıraya girmez, eskisi gibi hata
    RED.add('posts');pay('105','all',False,'');chk('Paylaşılamadı' in TO() and P.query_selector('#pocp') and KU()==0 and not E("__bh.S.catches.find(c=>c.id==='105').kn"),f'sunucu reddederse hata, sırada kalmıyor {TO()!r}');E("document.querySelector('#pocp').remove()")
    ag(P,False);pay('106','all',False,'');chk(KU()==1,'sırada');ag(P,True);chkB(P,lambda:KU()==0 and not E("__bh.S.catches.find(c=>c.id==='106').kn") and not any(p['id']=='106' for p in E("__bh.wlP()")),'sıradaki reddedilirse düşüyor, kancası beklemiyor');RED.clear()
    ag(P,False);pay(None,'all',False,'fotoğraf');chk(KU()==1,'avsız fotoğraf gönderisi de sıraya giriyor');ag(P,True);chkB(P,lambda:any(D[k].get('note')=='fotoğraf' for k in PS()) and KU()==0,'o da gidiyor')
    # hesap silinirken yoldaki gönderi: fotoğraf yüklenirken silme başlar, gönderiler silindikten sonra yükleme biter; geride gönderi kalmaz
    ag(P,False);pay(None,'all',True,'silinen');W(200);E("()=>{const {St,Fs}=__bh.FB.m,B=n=>new Promise(r=>setTimeout(r,n));__bh.FB.m={...__bh.FB.m,St:{...St,uploadString:async()=>{while(!window.__birak)await B(50)}},Fs:{...Fs,getDocs:async q=>{if(/^users\\/me\\/catches/.test(q.path))await B(3500);return Fs.getDocs(q)}}}}");ag(P,True);P.wait_for_function("__bh.SQ.R.size>0");E("__bh.fbDelAsk()");P.click('#fbDelGo');W(1500);E('window.__birak=1');chkB(P,lambda:'users/me' not in D and KU()==0,'hesap silinince sıra boşalıyor',20);W(2000);k=[(x,D[x].get('note'),D[x].get('uid')) for x in PS()+PS('stories/')];chk(not k,f'silinen hesaptan sonradan gönderi ya da hikaye çıkmıyor {k}')
    chk(not P.E,f'sayfa hatası yok {P.E[:2]}')
def hsil(b):
    # hesap silinirken geç kalan paylaşımın hikayesi ve yarım kalan fotoğraf geride kalmaz
    hesap('me');P=tel(b,ek={'bit_pro':{'on':1}});E=P.evaluate;W=P.wait_for_timeout;P.wait_for_function("__bh.KSF.on",timeout=15000);KAL=lambda:[k for k in D if k.startswith(('posts/','stories/'))]
    E("()=>{const {St,Fs}=__bh.FB.m,B=n=>new Promise(r=>setTimeout(r,n));window.__sil=[];__bh.SQ.ms=300;__bh.FB.m={...__bh.FB.m,St:{...St,uploadString:async r=>{const h=r.p.startsWith('stories/');if(h)window.__hik=1;while(!(h?window.__b2:window.__b1))await B(50)},deleteObject:async r=>{if(window.__kop)throw {code:'storage/retry-limit-exceeded'};window.__sil.push(r.p)}},Fs:{...Fs,getDocs:async q=>{if(/^users\\/me\\/catches/.test(q.path))await B(3500);return Fs.getDocs(q)}}}}")
    E(PAY,[None,'all',True,'geç']);P.click('#pfG');P.wait_for_function("!document.querySelector('#pocp')",timeout=15000);E("window.__b1=1");P.wait_for_function("window.__hik",timeout=15000);chk(len(KAL())==1,'gönderi gitti, hikayesi yolda')
    # yüklemesi yarım kalmış (adresi alınamamış) sıradaki gönderi
    E("window.__kop=1;__bh.fbDelAsk()");P.click('#fbDelGo');P.wait_for_function("__bh.SQ.del",timeout=15000);E("()=>{__bh.SQ.L.push({id:'yarim',o:'me',to:'all',d:{k:'c'},im:'x',ph:'',c:'',at:Date.now()})}");W(1200);E("window.__b2=1");chkB(P,lambda:not E("document.querySelector('#fbDelGo').disabled"),'bağlantı koparsa silme duruyor',15);chk('users/me' in D and E("__bh.SQ.L.some(q=>q.id==='yarim')&&!__bh.SQ.del"),'hesap ve sıra yerinde, yeniden denenebilir')
    E("window.__kop=0");E("document.querySelector('#fbDelGo').click()");chkB(P,lambda:'users/me' not in D,'ikinci denemede hesap siliniyor',20);W(1500);chk(not KAL(),f'geride gönderi ya da hikaye yok {KAL()}');chk('posts/me/yarim.jpg' in E("window.__sil"),'yarım kalan fotoğraf da siliniyor');chk(not P.E,f'sayfa hatası yok {P.E[:2]}')
def mera(b):
    for dil,tema in(('tr','acik'),('en','gece')):
        hesap('me');en=dil=='en';P=tel(b,dil=dil,ek={'bit_set':{'age':'adult','lang':dil,'th':tema}});E=P.evaluate;W=P.wait_for_timeout;Q=P.query_selector;M=lambda:E("__bh.meraList()");KY=lambda:E("__bh.S.catches.length")
        def form(priv='false'):E("()=>{__bh.S.lfPt={lat:36.858,lon:30.62,src:'gps',sp:'Akya',priv:"+priv+"};__bh.S.lfLive=0;__bh.S.lfOpen=true;__bh.showTab('log');}");P.wait_for_selector('#lf #lnoloc');P.fill('#llen','50')
        def kaydet():P.click('#lf [type=submit]')
        def onay():P.click('#bhYes');P.wait_for_function("__bh.S.lfOpen===false",timeout=20000)
        # Akya: aralıkta yasak dönem yok, 40 cm üstü
        form();chk(not Q('#lms') and not Q('#lmn'),f'{dil}: gizli seçilmeden kutu yok');P.check('#lpriv');W(150);chk(Q('#lms') and not P.is_checked('#lms') and not Q('#lmn'),'gizli seçilince kutu çıkıyor, boş');chk(P.input_value('#llen')=='50','yazılanlar duruyor')
        x=E("['#lpriv','#lms'].map(q=>document.querySelector(q).getBoundingClientRect().left)");chk(x[1]-x[0]==30,f'bir adım içeride {x}');t=P.inner_text('label:has(#lms)').strip();chk(t==('Save to my spots too' if en else 'Meralarıma da kaydet'),t);P.locator('#lms').scroll_into_view_if_needed();P.screenshot(path=f'{EK}/{dil}1.png')
        P.check('#lms');W(150);chk(P.input_value('#lmn')=='' and not Q('#lmn[placeholder]') and P.inner_text('label:has(#lmn)').strip()==('Spot name (required)' if en else 'Meranın adı (zorunlu)'),'ad alanı boş açılıyor, öneri yok');P.locator('#lmn').scroll_into_view_if_needed();P.screenshot(path=f'{EK}/{dil}2.png')
        P.fill('#lmn','   ');n=KY();kaydet();W(300);bc=E("getComputedStyle(document.querySelector('#lmn')).borderColor");chk(KY()==n and M()==[] and not Q('#bhAsk') and P.inner_text('#lmnE')==("You can't save without a spot name." if en else 'Meranın adını yazmadan kaydedemezsin.') and bc in('rgb(200, 69, 47)','rgb(255, 123, 123)'),f'adsız: ne av ne mera, alan kırmızı {bc}');P.locator('#lmnE').scroll_into_view_if_needed();P.screenshot(path=f'{EK}/{dil}3.png')
        P.type('#lmn','a');W(100);chk(not Q('#lmnE'),'yazınca uyarı kalkıyor')
        P.uncheck('#lpriv');W(150);chk(not Q('#lms') and not Q('#lmn'),'gizli kaldırılınca kutu ve ad kayboluyor');P.check('#lpriv');W(150);chk(not P.is_checked('#lms'),'yeniden açılınca boş');P.check('#lnoloc');W(150);chk(not Q('#lpriv') and not Q('#lms'),'konumsuzda çıkmıyor');P.uncheck('#lnoloc');W(150);chk(P.is_checked('#lpriv') and not P.is_checked('#lms'),'konuma dönünce yine boş')
        # internetsiz kaydet: ikisi de kayıtlı, bağlanınca bir kez gider
        P.check('#lms');W(150);P.fill('#lmn',' Koy ağzı ');ag(P,False);YZ.clear();kaydet();P.wait_for_selector('#bhYes');chk(not Q('#mrNr'),'yakında mera yoksa sormuyor');onay();m=M();chk(len(m)==1 and m[0]['nm']=='Koy ağzı' and m[0]['lat']==36.858 and m[0]['lon']==30.62 and KY()==1 and E("__bh.S.catches[0].priv")is True,f'av ve mera kaydedildi {m}');chkB(P,lambda:Q('#shFl'),'paylaşım sorusu eskisi gibi');E("document.querySelector('#shFl').remove()")
        ag(P,True);cid=E("__bh.S.catches[0].id");chkB(P,lambda:U_('meras/'+m[0]['id']) and U_('catches/'+cid),'bağlanınca ikisi de hesapta');W(700);chk(YZ.count('users/me/meras/'+m[0]['id'])==1,'mera bir kez gidiyor')
        # yakında mera: en yakını, vazgeçince form duruyor
        E("()=>__bh.meraSave([{id:'u',lat:36.8588,lon:30.62,nm:'Uzak',nt:''},{id:'k',lat:36.85836,lon:30.62,nm:'Kayalık',nt:''}])");form();chk(not P.is_checked('#lpriv') and not Q('#lms'),'sonraki avda gizli ve kutu boş');P.check('#lpriv');W(150);chk(not P.is_checked('#lms'),'gizli seçilince kutu boş');P.check('#lms');W(150);P.fill('#lmn','Yeni yer');n=KY();kaydet();P.wait_for_selector('#mrNr');W(100);t=P.inner_text('#mrNr .card').replace('\xa0',' ');chk(('Your spot Kayalık is 40 m from here.' if en else 'Buraya 40 m uzakta Kayalık adlı meran var.') in t and ('You have a spot nearby' if en else 'Yakında bir meran var') in t and [x.strip() for x in E("[...document.querySelectorAll('#mrNr button')].map(b=>b.textContent)")]==(['Add to Kayalık','Save as a separate spot','Cancel'] if en else ['Kayalık merasına ekle','Ayrı mera olarak kaydet','Vazgeç']),f'yakın mera kartı {t!r}');P.screenshot(path=f'{EK}/{dil}4.png')
        P.click('#nrX');W(200);chk(KY()==n and len(M())==2 and P.input_value('#lmn')=='Yeni yer' and P.input_value('#llen')=='50','Vazgeç forma dönüyor, yazılanlar duruyor');kaydet();P.click('#nrS');onay();chk(len(M())==3 and KY()==n+1,'Ayrı mera olarak kaydet ikisini de kaydediyor');W(500);E("document.querySelector('#shFl')&&document.querySelector('#shFl').remove()")
        # haritadan kayıtta aynı kart
        E("__bh.meraEdit(null,36.8580,30.6200)");P.fill('#mrN','Haritadan');P.click('#mrS');P.wait_for_selector('#mrNr');chk('Yeni yer' in P.inner_text('#mrNr') and '(0\xa0m)' in P.inner_text('#mrNr'),'haritadan kaydederken de çıkıyor');P.click('#nrX');W(100);chk(Q('#merav') and P.input_value('#mrN')=='Haritadan' and len(M())==3,'Vazgeç geri dönüyor');P.click('#mrS');P.click('#nrS');W(200);chk(len(M())==4 and not Q('#merav'),'Kaydet kaydediyor')
        E("__bh.meraEdit(null,37.5,31.5)");P.fill('#mrN','Uzak yer');P.click('#mrS');W(200);chk(len(M())==5 and not Q('#mrNr'),'uzaktaki sorulmuyor');E("__bh.meraEdit('u')");P.fill('#mrN','Uzak 2');P.click('#mrS');W(200);chk('Uzak 2' in MR(P),'düzenlerken sorulmuyor')
        # ücretsizde 5 mera
        form('true');P.click('#lms');W(300);chk(Q('#mrLim') and not P.is_checked('#lms'),'5 mera dolunca var olan sınır uyarısı');E("document.querySelector('#mrLim')&&document.querySelector('#mrLim').remove()")
        chk(P.input_value('#llen')=='50','form duruyor');n=KY();kaydet();onay();chk(KY()==n+1 and len(M())==5,'av kaydediliyor');chk(not P.E,f'sayfa hatası yok {P.E[:2]}');P.context.close()
def resim(b):
    # öteki çizimler inmiş sayılır, yalnız yeniler iner
    FF=dict(re.findall(r"'([^']+)':'(local:img/[^']+)'",re.search(r'const FIMG_F=\{.*',open(os.path.join(KOK,'index.html'),encoding='utf8').read())[0]));Y=('Siraz','Sinarit','Sudak')
    hesap('me');P=tel(b,ek={'bit_fimg':{k:{'file':v,'crop':'','a':'','l':'','local':1} for k,v in FF.items() if k not in Y}});E=P.evaluate
    for f,n in(('siraz','Siraz'),('sinarit','Sinarit'),('sudak','Sudak')):
        r=P.request.get(URL+f'img/{f}.jpg');chk(r.ok and r.body()==open(os.path.join(BU,'..','cizim','onayli',f+'.jpg'),'rb').read() and f"'img/{f}.jpg'" in open(os.path.join(KOK,'sw.js')).read(),f'{n}: onaylı çizimle aynı, çevrimdışı listede')
        chkB(P,lambda:E("n=>__bh.IDB.get('img',n).then(b=>b&&b.size)",n)==len(r.body()),f'{n}: telefona iniyor',60);E("n=>{__bh.S.fsel=n;__bh.showTab('fish')}",n);chkB(P,lambda:E("(()=>{const i=document.querySelector('#fimg');return i&&i.naturalWidth+'x'+i.naturalHeight})()")=='1000x667',f'{n}: kartta görünüyor');P.screenshot(path=f'{EK}/k_{f}.png')
    chk(E("BH_V")>=94 and 'bit-deneme-v'+str(E("BH_V")) in open(os.path.join(KOK,'sw.js')).read() and E("document.querySelector('.vtag').textContent")=='v'+str(E("BH_V")),'sürüm numaraları aynı');chk(not P.E,f'sayfa hatası yok {P.E[:2]}')
B={'silme':silme,'oldur':oldur,'sira':sira,'hsil':hsil,'mera':mera,'resim':resim}
if len(sys.argv)<2:
    import subprocess
    P=[subprocess.Popen([sys.executable,__file__,k],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True) for k in B];k=0
    for q in P:print(q.communicate()[0],end='');k|=q.returncode
    print('SONUC',not k);sys.exit(k)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1'])
    for k in sys.argv[1:]:B[k](p if k=='oldur' else b)
    b.close()
sys.exit(0 if ok else 1)
