// node dene_goc.js : aynı iyi hava (alacakaranlık, hafif dalga, düşen basınç), yalnız ay ve su sıcaklığı değişir
const F=require('./formul.js'),G=require('./goc.js'),V=require('./turler.json').kart;
const SU={Trabzon:[12,10,10,12,16,23,26,27,26,21,17,15],'İstanbul Boğazı':[9,7,8,10,15,22,25,25,24,19,16,13],Bandırma:[9,8,9,11,16,22,25,25,23,19,15,12],'İzmir':[16,15,15,16,19,22,23,24,23,22,20,18],Antalya:[18,17,17,18,21,26,29,30,29,26,23,20],Brest:[10,10,10,11,13,15,17,17,17,15,13,12],'Cape Cod':[5,3,4,7,11,16,21,21,19,15,11,8],Miami:[23,23,24,25,27,29,30,30,29,28,26,24]};
const YER={Trabzon:[41.01,39.72],'İstanbul Boğazı':[41.1,29.06],Bandırma:[40.36,27.97],'İzmir':[38.45,26.9],Antalya:[36.85,30.65],Brest:[48.3,-4.7],'Cape Cod':[41.7,-70],Miami:[25.8,-80.1]};
let hata=0;const AY='Oca Şub Mar Nis May Haz Tem Ağu Eyl Eki Kas Ara'.split(' ');
console.log(' '.repeat(28)+AY.join(' '));
for(const [ad,L] of [['Lüfer',['Trabzon','İstanbul Boğazı','Bandırma','İzmir','Cape Cod','Miami']],['Palamut',['Trabzon','İstanbul Boğazı','Bandırma','İzmir']],['Çipura',['İzmir','Antalya']],['Hamsi',['Trabzon']],['Lambuka',['Antalya']],['Levrek',['Brest']]])for(const y of L){
 const[g,isik,s]=V[ad],r=m=>{const k={t:SU[y][m],al:.2,gun:true,cc:40,dalga:.6,akint:1.2,p:1012,dp:-.8,ay:.5,ws:12};const a=F.balikPuan(k,{g,isik,s});k.mevsim=G.mevsim(ad,YER[y][0],YER[y][1],new Date(Date.UTC(2026,m,15)));if(k.mevsim==null)hata++;return[a,F.balikPuan(k,{g,isik,s})]};
 const R=AY.map((_,m)=>r(m));console.log((ad+' · '+y).padEnd(22)+'önce  '+R.map(x=>String(x[0]).padStart(3)).join(' '));console.log(' '.repeat(22)+'sonra '+R.map(x=>String(x[1]).padStart(3)).join(' '))}
// Antalya'da yaz çipurası: nadir, daha çok gece (Özcan)
{const[g,i0,s]=V['Çipura'],q=(m,t,gun,al)=>{const k={t,al,gun,cc:10,dalga:.3,akint:1,p:1008,dp:-.3,ay:.5,ws:10,mevsim:G.mevsim('Çipura',36.85,30.65,new Date(Date.UTC(2026,m,15)))};return F.balikPuan(k,{g,isik:G.isikDuzeni('Çipura',t,i0),s})};
 const a=[q(7,30,true,5),q(7,30,true,.3),q(7,30,false,4)],b=[q(10,23,true,5),q(10,23,true,.3),q(10,23,false,4)];console.log('Antalya çipura gündüz/alacakaranlık/gece  Ağustos '+a+'  Kasım '+b);if(!(a[2]>a[0]&&b[1]>a[1]&&b[2]>a[0]))hata++}
// günden güne sıçrama yok
let mx=0;for(const ad in G.GOC)for(const d of [[41.1,29.06],[41,39.7],[38.4,26.9],[36.8,30.6],[48.3,-4.7]]){let o=null;for(let i=0;i<366;i++){const v=G.mevsim(ad,d[0],d[1],new Date(Date.UTC(2026,0,1+i)));if(v==null)break;if(o!=null)mx=Math.max(mx,Math.abs(v-o));o=v}}
console.log('bir günde en büyük değişim: '+(mx*100).toFixed(1)+' puan (100 üzerinden)');if(mx>.03)hata++;
for(const ad in G.GOC)for(const d in G.GOC[ad])if(G.GOC[ad][d].length!==12||G.GOC[ad][d].some(v=>!(v>=0&&v<=3)))hata++;
console.log('hata '+hata);process.exit(hata?1:0);
