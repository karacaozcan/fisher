# v95: 68 balık kartının hepsi kendi çizimimizi gösteriyor: python3 testler/test_v95.py
# Sahte sunucu ve yardımcılar test_v93'ten alınır.
import os, sys
_t=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'test_v93.py'),encoding='utf8').read();exec(_t[:_t.index('def esitle(b):')]);EK=os.environ.get('EK','/tmp/v95');os.makedirs(EK,exist_ok=True)
OK=os.path.join(BU,'..','cizim','onayli');IM=os.path.join(BU,'..','deneme','img');oku=lambda *p:open(os.path.join(*p),'rb').read()
YENI={'sabut':'Şabut','tatli-su-turnasi':'Tatlı su turnası','tekir':'Tekir','uskumru':'Uskumru','yayin':'Yayın','yazili-orkinos':'Yazılı orkinos','zargana':'Zargana','zuber':'Züber - Şeytan','kilic':'Kılıç balığı','tranca':'Trança','karadeniz':'Karadeniz alabalığı'}
ESKI2=('kilic','tranca','karadeniz') # aynı adla yenilenenler
src=oku(BU,'..','deneme','index.html').decode('utf8');sw=oku(BU,'..','deneme','sw.js').decode('utf8')
FISH=re.findall(r"'([^']+)'",re.search(r'const FISH0=\[(.*?)\]',src,re.S)[1]);FF=dict(re.findall(r"'([^']+)':'([^']+)'",re.search(r'const FIMG_F=\{(.*?)\};',src)[1]))
with sync_playwright() as p:
    b=p.chromium.launch(args=['--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1']);hesap('me')
    chk(len(FISH)==68 and len(set(FISH))==68,f'68 balık {len(FISH)}');chk(set(FF)==set(FISH) and all(v.startswith('local:img/') for v in FF.values()),f'hepsi kendi resmimize bağlı {[n for n in FISH if not FF.get(n,"").startswith("local:")]}')
    YL={n:FF[n][10:].split('?')[0] for n in FISH};chk(len(set(YL.values()))==68,'her kartın resmi ayrı')
    chk(all(re.fullmatch(rf'local:img/{f}\.jpg'+(r'\?[2-9]' if f in ESKI2 else ''),FF[n]) for f,n in YENI.items()),'11 yeni resim doğru karta bağlı, yenilenen üçünde ?2 ya da sonrası');chk(all(oku(OK,f+'.jpg')==oku(IM,f+'.jpg') for f in YENI),'11 resim onaylı dosyanın aynısı')
    chk(all(f"'img/{y}'" in sw for y in YL.values()),'68 resim çevrimdışı da duruyor')
    # v94'ten gelen telefon: yenilenenlerin eski çizimi, ötekilerin Commons fotoğrafı saklı
    ek={n:{'file':v,'crop':'','a':'','l':'','local':1} for n,v in FF.items() if n not in YENI.values()}
    ek.update({YENI[f]:{'file':f'local:img/{f}.jpg','crop':'','a':'Kaynak','l':'','local':1} for f in ESKI2});ek.update({n:{'file':'Commons.jpg','crop':'','a':'Kişi','l':'CC BY'} for f,n in YENI.items() if f not in ESKI2})
    for ad,k in(('v94 telefonu',ek),('yeni telefon',{})):
        P=tel(b,ek={'bit_fimg':k});E=P.evaluate;IS=[];P.on('request',lambda r:IS.append(r.url) if 'wikimedia' in r.url else None)
        bak=list(YENI.values()) if k else FISH
        chkB(P,lambda:all(E("n=>__bh.IDB.get('img',n).then(b=>b?b.size:0)",n)==os.path.getsize(os.path.join(IM,YL[n])) for n in bak),f'{ad}: {len(bak)} resim telefona iniyor',90)
        kotu=[]
        for n in bak:
            E("n=>{__bh.S.fsel=n;__bh.showTab('fish')}",n)
            try:P.wait_for_function("()=>{const i=document.querySelector('#fimg');return i&&i.src.startsWith('blob:')&&i.complete&&i.naturalWidth}",timeout=4000)
            except Exception:kotu.append(n);continue
            # kartta duran resmin baytları dosyanınkiyle aynı mı
            import hashlib
            h=E("()=>fetch(document.querySelector('#fimg').src).then(r=>r.arrayBuffer()).then(a=>crypto.subtle.digest('SHA-256',a)).then(d=>[...new Uint8Array(d)].map(x=>x.toString(16).padStart(2,'0')).join(''))")
            if h!=hashlib.sha256(oku(IM,YL[n])).hexdigest() or not E("n=>!!__bh.INFO[n]",n):kotu.append(n)
            if k:P.screenshot(path=f'{EK}/k_{YL[n][:-4]}.png')
        chk(not kotu,f'{ad}: {len(bak)} kartta kendi resmimiz görünüyor {kotu}');chk(not IS,f'{ad}: internetten resim istenmiyor {IS[:2]}')
        chk(E("Object.values(__bh.store.get('bit_fimg',{})).every(x=>x.file.startsWith('local:')&&!x.a)"),f'{ad}: saklanan kayıtta fotoğraf kaynağı kalmadı');chk(not P.E,f'{ad}: sayfa hatası yok {P.E[:2]}')
        if k:chk(E("BH_V")>=95 and 'bit-deneme-v'+str(E("BH_V")) in sw and E("document.querySelector('.vtag').textContent")=='v'+str(E("BH_V")) and f'sürüm {E("BH_V")} · DENEME' in src,'sürüm numaraları aynı')
        P.context.close()
    b.close()
print('SONUC',bool(ok));sys.exit(0 if ok else 1)
