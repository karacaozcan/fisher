/* Bluehook — çevrimdışı çalışma dosyası */
const V='bit-deneme-v99';
const SHELL=['./','index.html','seamarks.json','ulke.json','manifest.json','img/kilic.jpg','img/tranca.jpg','img/karadeniz.jpg','img/icon-180.png','img/icon-192.png','img/icon-512.png','img/bildirim-logo.png','img/bildirim-kanca.png','img/levrek-l.jpg','img/kefal.jpg','img/minekop.jpg','img/akya.jpg','img/alabalik.jpg','img/albakor.jpg','img/aynali-sazan.jpg','img/bakalyaro.jpg','img/barakuda.jpg','img/barbun.jpg','img/cin-sazani.jpg','img/cinekop.jpg','img/cipura.jpg','img/cizgili-lahoz.jpg','img/dil-baligi.jpg','img/eskina.jpg','img/fangri.jpg','img/firat-turnasi.jpg','img/gokkusagi-alabaligi.jpg','img/kuzu.jpg','img/granyoz.jpg','img/iskarmoz.jpg','img/iskatarya.jpg','img/iskorpit.jpg','img/isparoz.jpg','img/istavrit.jpg','img/izmarit.jpg','img/kalkan.jpg','img/karagoz.jpg','img/kirlangic.jpg','img/kolyoz.jpg','img/kum-gridasi.jpg','img/kupez.jpg','img/lambuka.jpg','img/inci-kefali.jpg','img/kadife.jpg','img/karabalik.jpg','img/kasna.jpg','img/lipsoz.jpg','img/lokum.jpg','img/lufer.jpg','img/mavi-yuzgecli-orkinos.jpg','img/maya.jpg','img/melanurya.jpg','img/mercan.jpg','img/mezgit.jpg','img/mirmir.jpg','img/orfoz.jpg','img/palamut.jpg','img/perch.jpg','img/pisi.jpg','img/pullu-sazan.jpg','img/sargoz.jpg','img/sarpa.jpg','img/siraz.jpg','img/sinarit.jpg','img/sudak.jpg','img/sabut.jpg','img/tatli-su-turnasi.jpg','img/tekir.jpg','img/uskumru.jpg','img/yayin.jpg','img/yazili-orkinos.jpg','img/zargana.jpg','img/zuber.jpg','img/goliat.jpg','img/tarpon.jpg','img/somon.jpg','img/tunaala.jpg','img/orfe.jpg','img/karaburun.jpg','img/koregon.jpg','img/denizala.jpg','img/golala.jpg','img/kaynakala.jpg','img/alpalasi.jpg','img/gelincik_tatli.jpg','img/kocaagiz.jpg','img/golgebaligi.jpg','img/ipeksi.jpg','img/kum.jpg','img/kucukcekic.jpg','img/cekic.jpg','img/dikburun.jpg','img/hamsi.jpg','img/sivri.jpg','img/saritral.jpg','img/atlantik.jpg','img/hemsire.jpg','img/limon.jpg','img/karayuz.jpg','img/kaplan.jpg','img/boga.jpg','img/sapan.jpg','img/keler.jpg','img/boz.jpg','img/beyaz.jpg','img/mako.jpg','img/mavi.jpg','img/okyanus.jpg','img/titan.jpg','img/kralice.jpg','img/otsazan.jpg','img/biyikli.jpg','img/gunes.jpg','img/tilapya.jpg','img/kizilgoz.jpg','img/kizilkanat.jpg','img/capak.jpg','img/yilan.jpg','img/elektrik.jpg','img/fener.jpg','img/gumus.jpg','img/tirsi.jpg','img/sardalya.jpg','img/gelincik.jpg','img/girt.jpg','img/muren.jpg','img/migri.jpg','img/yalader.jpg','img/mandagoz.jpg','img/gun.jpg','img/lapin.jpg','img/kaya.jpg','img/yazili.jpg','img/hani.jpg','img/iskender.jpg','img/iskaroz.jpg','img/lagos.jpg','img/papagan.jpg','img/dulger.jpg','img/domuz.jpg','img/ates.jpg','img/catal.jpg','img/tral.jpg','img/ibikli.jpg','img/zurna.jpg','img/ceylan.jpg','img/kilkuyruk.jpg','img/kaplanb.jpg','img/cuce.jpg','img/suveys.jpg','img/benekli.jpg','img/mahmuz.jpg','img/camgoz.jpg','img/adi.jpg','img/kedi.jpg','img/pasa-barbunu.jpg','img/aslan.jpg','img/kemane.jpg','img/vatoz.jpg','img/sokar.jpg','img/trakonya.jpg'];
const RT='bit-deneme-rt';          // harita karoları ve yazı tipleri
const RT_MAX=1500;          // en fazla bu kadar karo saklanır

self.addEventListener('install',e=>{
  e.waitUntil(caches.open(V).then(c=>Promise.all(SHELL.map(u=>c.add(new Request(u,{cache:'reload'})).catch(()=>{})))).then(()=>self.skipWaiting()));
});
self.addEventListener('activate',e=>{
  e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith('bit-deneme')&&k!==V&&k!==RT).map(k=>caches.delete(k)))).then(()=>self.clients.claim()));
});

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
