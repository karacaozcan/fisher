# notlar/yeni-kartlar.json -> deneme/index.html (YK satırı), deneme/img/ ve deneme/sw.js. Dosya değişince yeniden çalıştırılır: python3 araclar/kartlar.py
# Resimler cizim/onayli/ içinden hiç değiştirilmeden kopyalanır. Testi: testler/test_v98.py kartlar
import json, os, re, shutil
K=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');P=lambda *a:os.path.join(K,*a)
d=json.load(open(P('notlar','yeni-kartlar.json'),encoding='utf8'));J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
kart=[]
for k in d['kartlar']:
    assert len(k['bilgi'])==5 and len(k['info'])==5 and k['su'] in('tuzlu','tatli','ikisi'),k['ad'];assert not k.get('uyari') or k['uyari'] in d['uyarilar'],k['ad']
    src=P('cizim','onayli',k['img']+'.jpg');dst=P('deneme','img',k['img']+'.jpg')
    if not os.path.exists(dst) or open(src,'rb').read()!=open(dst,'rb').read():shutil.copyfile(src,dst);print('resim',k['img'])
    kart.append([k['ad'],k['en'],k['img'],{'tuzlu':0,'tatli':1,'ikisi':2}[k['su']],1 if k.get('tr') else 0,1 if k.get('yasakTR') else 0,k.get('takma') or [],k['latince'],k['bilgi'],k['info'],k.get('uyari') or ''])
assert len({k[0] for k in kart})==len(kart)==len({k[2] for k in kart}),'aynı ad ya da resim iki kez'
uy={}
for ad,u in d['uyarilar'].items():
    # [renk, başlık, metin, ilk yardım: 1 ortak / liste / 0, ilk yardım başlığı, başa eklenen adım, İngilizceleri aynı sırayla]
    il=u.get('ilkyardim');uy[ad]=['r' if u['renk']=='kırmızı' else 'y',u['baslik'],u['metin'],1 if il=='ortak' else il or 0,u.get('ilk_baslik',''),u.get('ilk_ek',''),u['en_baslik'],u['en'],u.get('ilkyardim_en') or 0,u.get('ilk_baslik_en',''),u.get('ilk_ek_en','')]
p=P('deneme','index.html');s=open(p,encoding='utf8').read();n='/*YK*/const YK='+J(kart)+',YU='+J(uy)+';/*YK-SON*/'
s,c=re.subn(r'/\*YK\*/.*?/\*YK-SON\*/',lambda m:n,s,flags=re.S);assert c==1
# aramada ülke: notlar/balik-ulkeleri.json {"US": ["balık adı", …]} varsa yazılır; olmayan ülkede bütün balıklar çıkar. Türkiye buraya yazılmaz (kartın tr alanı)
u=P('notlar','balik-ulkeleri.json')
if os.path.exists(u):
    u=json.load(open(u,encoding='utf8'));yok={n for L in u.values() for n in L if "'"+n+"'" not in s and J(n) not in s};assert not yok,('kartı olmayan ad',yok)
    s,c=re.subn(r'/\*ULB\*/.*?/\*ULB-SON\*/',lambda m:'/*ULB*/const ULB='+J(u)+';/*ULB-SON*/',s,flags=re.S);assert c==1
open(p,'w',encoding='utf8').write(s)
p=P('deneme','sw.js');s=open(p,encoding='utf8').read()
for k in kart:
    y="'img/"+k[2]+".jpg'"
    if y not in s:s=s.replace("'img/zuber.jpg'","'img/zuber.jpg',"+y,1)
open(p,'w',encoding='utf8').write(s);print(len(kart),'kart')
