/* Mevsim ve göç kalemi (taslak, 1 Oca 2027). Puanı çarpar: 3 geçiş/en yoğun ay, 2 var, 1 az, 0 yok (o denizden gitmiş).
   Denize göre tablo yoksa kartın av ayları, o da yoksa null (kalem hesaba girmez). Kaynaklar: oku.md */
var CARP=[.35,.65,.9,1],DISI=.7;
var GOC={
 'Lüfer':{karadeniz:[0,0,0,1,3,2,2,2,3,3,2,1],bogaz:[1,1,1,2,3,1,1,2,3,3,3,2],marmara:[2,1,1,2,3,1,1,1,3,3,3,3],ege:[2,2,2,3,2,1,1,1,1,2,3,3],abd_kuzey:[0,0,0,1,2,3,3,3,3,2,1,0],florida:[3,3,3,1,1,1,1,1,1,1,2,3]},
 'Palamut':{karadeniz:[0,0,0,0,2,2,2,3,3,3,2,1],bogaz:[1,0,0,1,3,3,1,2,3,3,3,1],marmara:[1,1,1,2,3,3,1,2,3,3,3,2],ege:[2,2,2,3,3,1,1,1,2,3,3,3]},
 'Çipura':{ege:[1,1,1,2,3,2,2,2,2,3,3,2],akdeniz:[2,1,1,2,3,2,1,1,2,3,3,3]},
 'Kolyoz':{marmara:[1,1,1,1,2,3,3,3,3,3,2,1],ege:[2,1,1,1,2,2,3,3,3,3,3,2]},
 'Mavi yüzgeçli orkinos':{levant:[1,1,1,2,3,3,2,1,1,1,1,1],ege:[1,1,1,2,3,3,2,2,3,3,2,1]},
 'Hamsi':{karadeniz:[3,2,1,1,1,1,1,1,2,3,3,3]},
 'Lambuka':{akdeniz:[0,0,0,0,1,1,2,3,3,3,2,1],ege:[0,0,0,0,1,1,2,3,3,3,2,1]},
 'Levrek':{kd_atlantik:[1,1,1,2,2,3,3,3,3,3,2,1]}};
GOC['Çinekop']=GOC['Lüfer'];
/* kaba kutular [enlem0,enlem1,boylam0,boylam1]; ilk uyan. Uygulamada deniz bilgisi zaten var, bu yalnız deneme içindir */
var DENIZ=[['bogaz',40.97,41.25,28.97,29.2],['marmara',40.2,41.15,26.95,29.95],['ege',35.3,41.1,22.5,28.1],['karadeniz',40.85,47.3,27.4,42],['levant',31,37.2,28.1,36.3],['akdeniz',30,46,-5.6,36.3],['kd_atlantik',43,62,-12,9],['abd_kuzey',39,45,-76,-66],['florida',24,31,-82,-79]];
function deniz(la,lo){for(var i=0;i<DENIZ.length;i++){var d=DENIZ[i];if(la>=d[1]&&la<=d[2]&&lo>=d[3]&&lo<=d[4])return d[0]}return null}
/* ay değeri ayın ortasında geçerlidir; aradaki günler yumuşak geçer, ayın ilk günü puan sıçramaz */
function ara(D,t){var g=new Date(Date.UTC(t.getUTCFullYear(),t.getUTCMonth()+1,0)).getUTCDate(),m=t.getUTCMonth(),x=(t.getUTCDate()-.5)/g-.5,o=(m+(x<0?11:1))%12,a=Math.abs(x);return D[m]*(1-a)+D[o]*a}
/* aylar: kartın av ayları [0/1 x12], yalnız o kartın yazıldığı denizlerde verilir */
function mevsim(ad,la,lo,t,aylar){var T=GOC[ad],d=deniz(la,lo);if(T&&d&&(T[d]||(d==='levant'&&T.akdeniz)))return ara((T[d]||T.akdeniz).map(function(v){return CARP[v]}),t);if(aylar)return ara(aylar.map(function(v){return v?1:DISI}),t);return null}
/* su ısınınca beslenme saati kayan türler: [bu sıcaklıktan sonra, ışık düzeni] */
var SICAKTA={'Çipura':[26,'gecealaca']};
function isikDuzeni(ad,t,isik){var x=SICAKTA[ad];return x&&t!=null&&t>=x[0]?x[1]:isik}
if(typeof module!=='undefined')module.exports={GOC,SICAKTA,isikDuzeni,deniz,mevsim,CARP,DISI};
