// formul.js sağlamlık denemesi: node dene.js
const F=require('./formul.js'),V=require('./turler.json');let n=0,bad=[];
const T={};for(const k in V.kart)if(V.kart[k])T[k]=V.kart[k];for(const k in V.aday)T['aday '+k]=V.aday[k];
const S={t:[null,-2,5,12,18,24,30,38],dalga:[null,0,.3,.8,1.5,2,2.1,6],akint:[null,0,1,2,50],p:[null,985,1012,1035],dp:[null,-6,-1,0,1,5],cc:[null,0,100],al:[0,1,6],gun:[true,false],ws:[null,10,29,30,70],ay:[null,0,1]};
const r=a=>a[Math.floor(Math.random()*a.length)];
for(const ad in T){const[g,isik,s]=T[ad],tur={g,isik,s};
  if(!(s[0]<s[1]&&s[1]<=s[2]&&s[2]<s[3]))bad.push(ad+' sıcaklık sırası '+s);
  for(let i=0;i<4000;i++){const k={};for(const x in S)k[x]=r(S[x]);if(Math.random()<.2)k.debi=r([0,.2,.6,1]);const v=F.balikPuan(k,tur);n++;
    if(v===null){if(k.t!=null&&k.dalga!=null)bad.push(ad+' boş '+JSON.stringify(k));continue}
    if(!Number.isInteger(v)||v<5||v>98)bad.push(ad+' '+v+' '+JSON.stringify(k));
    if(((k.dalga!=null&&k.dalga>2)||(k.ws!=null&&k.ws>=30))&&v>40)bad.push(ad+' sert hava '+v);
    if(k.t!=null&&(k.t<s[0]-.1||k.t>s[3]+.1)&&F.GR[g].r!==1&&v>15)bad.push(ad+' su uygun değil ama '+v+' '+k.t)}}
console.log(n+' deneme, '+Object.keys(T).length+' tür, hata '+bad.length);bad.slice(0,8).forEach(x=>console.log(x));process.exit(bad.length?1:0);
