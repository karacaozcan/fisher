/* Balığa göre puan (taslak, 1 Oca 2027). Grup: davranış; tür: kendi sıcaklık aralığı ve ışık düzeni */
var ISIK={gunduz:[.25,.9,.85],gece:[1,.85,.3],alaca:[.6,1,.5],gecealaca:[.75,1,.4],her:[.65,.9,.7]};
/* w: [ışık, dalga, akıntı|debi, basınç, ay]; d: dalga yamuğu [alt0, tam1, tam2, üst0], taban */
var GR={
 1:{w:[32,33,20,10,5],d:[-.3,.4,1.3,2.4,.2]},
 2:{w:[28,37,20,10,5],d:[-.3,.4,1.2,2.2,.2]},
 3:{w:[35,30,20,10,5],d:[-1,0,.5,1.4,.2]},
 4:{w:[35,25,25,10,5],d:[-1,0,.8,1.8,.25]},
 5:{w:[40,20,25,10,5],d:[-1,0,.8,1.8,.25]},
 6:{w:[30,20,35,10,5],d:[-.4,.15,1,2,.25]},
 7:{w:[30,20,35,10,5],d:[-1,0,1.2,2.2,.3]},
 8:{w:[40,25,20,10,5],d:[-1,0,.6,1.6,.25]},
 9:{w:[35,20,30,10,5],d:[-.8,.05,.8,1.8,.25]},
 10:{w:[30,20,35,10,5],d:[-1,0,.5,1.3,.25]},
 11:{w:[30,20,35,10,5],r:1,d:[-.2,.05,.4,1,.3]},
 12:{w:[35,25,25,10,5],r:1,d:[-.15,.08,.5,1.2,.3]},
 13:{w:[45,20,20,10,5],r:1,d:[-.15,.08,.5,1.2,.3]},
 14:{w:[35,25,25,10,5],r:1,d:[-.3,.03,.4,1,.3]},
 15:{w:[35,25,25,10,5],r:1,d:[-1,0,.25,.8,.3]},
 16:{w:[40,15,30,10,5],r:1,d:[-1,0,.4,1,.35]}};
function yam(v,d){if(v<=d[0]||v>=d[3])return d[4];if(v<d[1])return d[4]+(1-d[4])*(v-d[0])/(d[1]-d[0]);if(v<=d[2])return 1;return d[4]+(1-d[4])*(d[3]-v)/(d[3]-d[2])}
/* sıcaklık çarpanı: [beslenme biter, tam başlar, tam biter, beslenme biter] */
function sic(t,a,g){if(t==null)return null;var x;if(t>=a[1]&&t<=a[2])x=1;else if(t<a[1])x=t<=a[0]?.1:.1+.9*(t-a[0])/(a[1]-a[0]);else x=t>=a[3]?.1:.1+.9*(a[3]-t)/(a[3]-a[2]);return 1-(1-x)*(g==null?1:g)}
function bas(p,dp){if(p==null||dp==null)return null;if(dp<=-2)return .5;if(dp<=-.5)return 1;if(dp<.5)return p<1008?.5:p<=1014?.8:p<=1020?.7:.3;if(dp<2)return .4;return .2}
function aki(r){if(r==null)return null;if(r<=1)return .35+.35*r;if(r<=1.7)return .7+.3*(r-1)/.7;if(r<=3)return 1;return Math.max(.5,1-.25*(r-3))}
/* k:{t,guven,al:güneşin doğuş/batışına saat,gun:bool,cc,dalga,akint(normaline oran) ya da debi 0..1,p,dp,ay:0..1,mevsim: goc.js çarpanı ya da boş} */
function parca(k,tur){var I=ISIK[tur.isik],G=GR[tur.g],tw=Math.max(0,1-k.al/1.5),b=k.gun?I[2]:I[0];
 if(k.gun&&I[2]<.8&&k.cc!=null)b+=(k.cc>=85?.15:k.cc>=60?.1:0);
 var L=b+(I[1]-b)*Math.min(1,tw*1.3);if(I[1]<b)L=b;
 return {T:sic(k.t,tur.s,k.guven),L:L,D:k.dalga==null?null:yam(k.dalga,G.d),A:k.debi!=null?k.debi:aki(k.akint),B:bas(k.p,k.dp),M:.5+.5*(k.ay==null?.5:k.ay)}}
function ham(k,tur){var x=parca(k,tur),w=GR[tur.g].w,v=[x.L,x.D,x.A,x.B,x.M],s=0,n=0;for(var i=0;i<5;i++)if(v[i]!=null){s+=w[i]*v[i];n+=w[i]}return (x.T==null?1:x.T)*s/n}
/* su sıcaklığı ya da su hareketi (dalga, akıntı, debi) bilinmiyorsa puan verilmez: null */
function balikPuan(k,tur){if(k.t==null||(k.dalga==null&&k.akint==null&&k.debi==null))return null;var h=ham(k,tur),x=parca(k,tur),T=x.T==null?1:x.T,q=T>0?h/T:0;
 var s=100*T*Math.max(0,Math.min(1,(q-KAL[0])/(KAL[1]-KAL[0])));if((k.dalga!=null&&k.dalga>2)||(k.ws!=null&&k.ws>=30))s=Math.min(s,40);if(k.mevsim!=null)s*=k.mevsim;return Math.round(Math.max(5,Math.min(98,s)))}
var KAL=[.52,.92];
if(typeof module!=='undefined')module.exports={ISIK,GR,sic,yam,bas,aki,parca,ham,balikPuan,KAL};
