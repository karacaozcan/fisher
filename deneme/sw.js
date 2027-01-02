/* Bluehook — çevrimdışı çalışma dosyası */
const V='bit-deneme-v101';
const SHELL=['./','index.html','seamarks.json','ulke.json','manifest.json','img/kilic.jpg','img/tranca.jpg','img/karadeniz.jpg','img/icon-180.png','img/icon-192.png','img/icon-512.png','img/bildirim-logo.png','img/bildirim-kanca.png','img/levrek-l.jpg','img/kefal.jpg','img/minekop.jpg','img/akya.jpg','img/alabalik.jpg','img/albakor.jpg','img/aynali-sazan.jpg','img/bakalyaro.jpg','img/barakuda.jpg','img/barbun.jpg','img/cin-sazani.jpg','img/cinekop.jpg','img/cipura.jpg','img/cizgili-lahoz.jpg','img/dil-baligi.jpg','img/eskina.jpg','img/fangri.jpg','img/firat-turnasi.jpg','img/gokkusagi-alabaligi.jpg','img/kuzu.jpg','img/granyoz.jpg','img/iskarmoz.jpg','img/iskatarya.jpg','img/iskorpit.jpg','img/isparoz.jpg','img/istavrit.jpg','img/izmarit.jpg','img/kalkan.jpg','img/karagoz.jpg','img/kirlangic.jpg','img/kolyoz.jpg','img/kum-gridasi.jpg','img/kupez.jpg','img/lambuka.jpg','img/inci-kefali.jpg','img/kadife.jpg','img/karabalik.jpg','img/kasna.jpg','img/lipsoz.jpg','img/lokum.jpg','img/lufer.jpg','img/mavi-yuzgecli-orkinos.jpg','img/maya.jpg','img/melanurya.jpg','img/mercan.jpg','img/mezgit.jpg','img/mirmir.jpg','img/orfoz.jpg','img/palamut.jpg','img/perch.jpg','img/pisi.jpg','img/pullu-sazan.jpg','img/sargoz.jpg','img/sarpa.jpg','img/siraz.jpg','img/sinarit.jpg','img/sudak.jpg','img/sabut.jpg','img/tatli-su-turnasi.jpg','img/tekir.jpg','img/uskumru.jpg','img/yayin.jpg','img/yazili-orkinos.jpg','img/zargana.jpg','img/zuber.jpg','img/dev-orfoz-hint-pasifik.jpg','img/murray-morinasi.jpg','img/yilanbas.jpg','img/mangrov-snapperi.jpg','img/sarikuyruk.jpg','img/kum-mezgiti.jpg','img/yassibas.jpg','img/avustralya-somonu.jpg','img/madai.jpg','img/japon-levregi.jpg','img/barramundi.jpg','img/kralice-baligi.jpg','img/mavi-yuzgecli-tral.jpg','img/dev-tral.jpg','img/kaplan-baligi.jpg','img/nil-levregi.jpg','img/beyaz-steenbras.jpg','img/galjoen.jpg','img/kob.jpg','img/dorado.jpg','img/tavus-levregi.jpg','img/amerika-gol-alabaligi.jpg','img/mavi-yayin.jpg','img/kanal-yayini.jpg','img/muskie.jpg','img/amerikan-sudagi.jpg','img/crappie.jpg','img/mavi-solungac.jpg','img/kucuk-agizli-levrek.jpg','img/buyuk-agizli-levrek.jpg','img/gumus-somon.jpg','img/kral-somon.jpg','img/lingcod.jpg','img/kaliforniya-halibutu.jpg','img/dalga-levregi.jpg','img/kaliforniya-korbinasi.jpg','img/horoz-baligi.jpg','img/tautog.jpg','img/kara-deniz-levregi.jpg','img/gri-snapper.jpg','img/kizil-snapper.jpg','img/ispanyol-uskumrusu.jpg','img/kral-uskumru.jpg','img/atlantik-krokeri.jpg','img/kingfish.jpg','img/yaz-pisisi.jpg','img/koyunbas.jpg','img/kobya.jpg','img/crevalle-trali.jpg','img/florida-pompanosu.jpg','img/permit.jpg','img/bonefish.jpg','img/snook.jpg','img/benekli-deniz-alabaligi.jpg','img/kara-davulcu.jpg','img/kizil-davulcu.jpg','img/cizgili-levrek.jpg','img/mermerala.jpg','img/tiryaki.jpg','img/tombik.jpg','img/zebra-sargoz.jpg','img/karpuzcuk.jpg','img/halibut.jpg','img/pisi-kum.jpg','img/pisi2.jpg','img/civisiz.jpg','img/beneklilev.jpg','img/morina.jpg','img/komur.jpg','img/pollak.jpg','img/goliat.jpg','img/tarpon.jpg','img/somon.jpg','img/tunaala.jpg','img/orfe.jpg','img/karaburun.jpg','img/koregon.jpg','img/denizala.jpg','img/golala.jpg','img/kaynakala.jpg','img/alpalasi.jpg','img/gelincik_tatli.jpg','img/kocaagiz.jpg','img/golgebaligi.jpg','img/ipeksi.jpg','img/kum.jpg','img/kucukcekic.jpg','img/cekic.jpg','img/dikburun.jpg','img/hamsi.jpg','img/sivri.jpg','img/saritral.jpg','img/atlantik.jpg','img/hemsire.jpg','img/limon.jpg','img/karayuz.jpg','img/kaplan.jpg','img/boga.jpg','img/sapan.jpg','img/keler.jpg','img/boz.jpg','img/beyaz.jpg','img/mako.jpg','img/mavi.jpg','img/okyanus.jpg','img/titan.jpg','img/kralice.jpg','img/otsazan.jpg','img/biyikli.jpg','img/gunes.jpg','img/tilapya.jpg','img/kizilgoz.jpg','img/kizilkanat.jpg','img/capak.jpg','img/yilan.jpg','img/elektrik.jpg','img/fener.jpg','img/gumus.jpg','img/tirsi.jpg','img/sardalya.jpg','img/gelincik.jpg','img/girt.jpg','img/muren.jpg','img/migri.jpg','img/yalader.jpg','img/mandagoz.jpg','img/gun.jpg','img/lapin.jpg','img/kaya.jpg','img/yazili.jpg','img/hani.jpg','img/iskender.jpg','img/iskaroz.jpg','img/lagos.jpg','img/papagan.jpg','img/dulger.jpg','img/domuz.jpg','img/ates.jpg','img/catal.jpg','img/tral.jpg','img/ibikli.jpg','img/zurna.jpg','img/ceylan.jpg','img/kilkuyruk.jpg','img/kaplanb.jpg','img/cuce.jpg','img/suveys.jpg','img/benekli.jpg','img/mahmuz.jpg','img/camgoz.jpg','img/adi.jpg','img/kedi.jpg','img/pasa-barbunu.jpg','img/aslan.jpg','img/kemane.jpg','img/vatoz.jpg','img/sokar.jpg','img/trakonya.jpg'];
const RT='bit-deneme-rt';          // harita karoları ve yazı tipleri
const RT_MAX=1500;          // en fazla bu kadar karo saklanır

self.addEventListener('install',e=>{
  e.waitUntil(caches.open(V).then(c=>Promise.all(SHELL.map(u=>c.add(new Request(u,{cache:'reload'})).catch(()=>{})))).then(()=>self.skipWaiting()));
});
self.addEventListener('activate',e=>{
  e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith('bit-deneme')&&k!==V&&k!==RT).map(k=>caches.delete(k)))).then(()=>self.clients.claim()));
});

/* telefon bildirimine dokununca: açık sayfa varsa öne gelir ve hedef oraya iletilir, yoksa hedefle açılır (index.html: bhGo) */
self.addEventListener('notificationclick',e=>{const d=e.notification.data||{},go=String(d.go||''),tag=String(d.tag||'');e.notification.close();
  e.waitUntil(self.clients.matchAll({type:'window',includeUncontrolled:true}).then(async L=>{const c=L.find(x=>x.url.startsWith(self.registration.scope));
    if(c){try{await c.focus()}catch(x){}c.postMessage({bhGo:go,tag});return}
    return self.clients.openWindow(go?'./?go='+encodeURIComponent(go)+'&tag='+encodeURIComponent(tag):'./')}))});

async function trim(){const c=await caches.open(RT);const ks=await c.keys();for(let i=0;i<ks.length-RT_MAX;i++)await c.delete(ks[i])}

self.addEventListener('fetch',e=>{
  const r=e.request; if(r.method!=='GET')return;
  const u=new URL(r.url);
  // Programın kendi dosyaları: önce internet (güncel sürüm gelsin), yoksa telefondaki kopya
  if(u.origin===location.origin){
    e.respondWith(fetch(r).then(res=>{if(res.ok){const cp=res.clone();caches.open(V).then(c=>c.put(r,cp))}return res})
      .catch(()=>caches.match(r,{ignoreSearch:true}).then(m=>m||(r.mode==='navigate'?caches.match('index.html'):Response.error()))));
    return;
  }
  // Harita karoları ve yazı tipleri: telefonda varsa oradan, yoksa internetten alıp sakla
  if(/arcgisonline\.com|openseamap\.org|fonts\.(googleapis|gstatic)\.com/.test(u.host)||(u.host==='www.gstatic.com'&&u.pathname.startsWith('/firebasejs/'))){
    e.respondWith(caches.open(RT).then(c=>c.match(r).then(m=>m||fetch(r).then(res=>{if(res.ok||res.type==='opaque'){c.put(r,res.clone());trim()}return res}))));
    return;
  }
  // Hava ve deniz verisi: dokunulmaz (program son veriyi kendisi saklıyor)
});
