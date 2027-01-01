/* v99: koordinattan ülke kodu. ccAt uygulamadakiyle (deneme/index.html) harfi harfine aynı, ulke.json deneme/ulke.json ile aynı dosyadır (test_bildirim.js denetler; üreten: araclar/ulkeler.py) */
let D = null;
/* ülke kodu: nokta kara içindeyse o ülke, denizde en çok 370 km ötedeki en yakın kıyının ülkesi. Türkiye suları TR_SU ile belirlenir (küçük Yunan adaları için). functions/ulke.js'tekiyle aynı */
function ccAt(la,lo,D){la=+la;lo=+lo;if(!D||!isFinite(la)||!isFinite(lo)||Math.abs(la)>90||Math.abs(lo)>180)return '';
  if(!D.R){const f=(L,b)=>L.map(r=>{const o=[];let x=0,y=0,a=1e9,c=1e9,d=-1e9,e=-1e9;for(let i=0;i<r.length;i+=2){x+=r[i];y+=r[i+1];const X=x/b,Y=y/b;o.push([X,Y]);if(X<a)a=X;if(X>d)d=X;if(Y<c)c=Y;if(Y>e)e=Y}return {o,b:[a,c,d,e]}});D.R=Object.keys(D.u).map(k=>[k,f(D.u[k],100)]);D.T=f(D.tr,1e3)}
  const inn=r=>{const o=r.o,b=r.b;if(lo<b[0]||lo>b[2]||la<b[1]||la>b[3])return false;let c=false;for(let i=0,j=o.length-1;i<o.length;j=i++){const p=o[i],q=o[j];if((p[1]>la)!==(q[1]>la)&&lo<(q[0]-p[0])*(la-p[1])/(q[1]-p[1])+p[0])c=!c}return c};
  if(D.T.some(inn))return 'TR';
  const hit=D.R.filter(e=>e[0]!=='TR'&&e[1].filter(inn).length%2);if(hit.length)return hit[0][0];
  const k=Math.max(.05,Math.cos(la*Math.PI/180)),B=[];
  for(const [n,L] of D.R){let m=3.33*3.33;for(const r of L){const b=r.b;for(const s of [0,360,-360]){const x=lo+s,dx=Math.max(b[0]-x,0,x-b[2])*k,dy=Math.max(b[1]-la,0,la-b[3]);if(dx*dx+dy*dy>=m)continue;
      const o=r.o;for(let i=0,j=o.length-1;i<o.length;j=i++){const ax=(o[j][0]-x)*k,ay=o[j][1]-la,vx=(o[i][0]-o[j][0])*k,vy=o[i][1]-o[j][1],l=vx*vx+vy*vy,t=l?Math.max(0,Math.min(1,-(ax*vx+ay*vy)/l)):0,ex=ax+t*vx,ey=ay+t*vy,q=ex*ex+ey*ey;if(q<m)m=q}}}
    if(m<3.33*3.33)B.push([m,n])}
  B.sort((a,b)=>a[0]-b[0]);const t=B.find(b=>!(b[1]==='TR'&&b[0]<.09*.09));return t?t[1]:''}
exports.ccOf = (la, lo) => ccAt(la, lo, D || (D = require('./ulke.json')));
