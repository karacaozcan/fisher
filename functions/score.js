/* Aktivite puanının sunucu kopyası (v97, "Haber ver").
   Aşağıdaki işlevler deneme/index.html'den HARFİ HARFİNE alınmıştır; uygulamada değişirse burada da değişmeli
   (testler/test_bildirim.js ikisinin aynı olduğunu denetler).
   Uygulama telefonun saat diliminde çalışır; burada Date, meranın saat dilimine göre çalışan LD ile değiştirilir (zone). */
'use strict';
const RD = Date; let OFF = 0;
class LD extends RD {
  constructor(...a) { if (a.length > 1) super(RD.UTC(...a) - OFF); else if (a.length) super(a[0]); else super(); }
  _l() { return new RD(this.getTime() + OFF); }
  getFullYear() { return this._l().getUTCFullYear(); } getMonth() { return this._l().getUTCMonth(); } getDate() { return this._l().getUTCDate(); }
  getHours() { return this._l().getUTCHours(); } getMinutes() { return this._l().getUTCMinutes(); } getDay() { return this._l().getUTCDay(); }
  setHours(...a) { const l = this._l(); l.setUTCHours(...a); return this.setTime(l.getTime() - OFF); }
  toDateString() { return this._l().toISOString().slice(0, 10); }
}
/* off: saniye (Open-Meteo utc_offset_seconds) */
function zone(off) { OFF = off * 1000; Object.keys(solCache).forEach(k => delete solCache[k]); }
const get = async u => { const r = await fetch(u); if (!r.ok) throw new Error('open-meteo ' + r.status); return r; };

const M = {};
(function (Date, module, exports, fetch, store, fPd, fTe, fWs, fWh, fCur, dirName, fmt1) {
/*
 (c) 2011-2015, Vladimir Agafonkin
 SunCalc is a JavaScript library for calculating sun/moon position and light phases.
 https://github.com/mourner/suncalc
*/

(function () { 'use strict';

// shortcuts for easier to read formulas

var PI   = Math.PI,
    sin  = Math.sin,
    cos  = Math.cos,
    tan  = Math.tan,
    asin = Math.asin,
    atan = Math.atan2,
    acos = Math.acos,
    rad  = PI / 180;

// sun calculations are based on http://aa.quae.nl/en/reken/zonpositie.html formulas


// date/time constants and conversions

var dayMs = 1000 * 60 * 60 * 24,
    J1970 = 2440588,
    J2000 = 2451545;

function toJulian(date) { return date.valueOf() / dayMs - 0.5 + J1970; }
function fromJulian(j)  { return new Date((j + 0.5 - J1970) * dayMs); }
function toDays(date)   { return toJulian(date) - J2000; }


// general calculations for position

var e = rad * 23.4397; // obliquity of the Earth

function rightAscension(l, b) { return atan(sin(l) * cos(e) - tan(b) * sin(e), cos(l)); }
function declination(l, b)    { return asin(sin(b) * cos(e) + cos(b) * sin(e) * sin(l)); }

function azimuth(H, phi, dec)  { return atan(sin(H), cos(H) * sin(phi) - tan(dec) * cos(phi)); }
function altitude(H, phi, dec) { return asin(sin(phi) * sin(dec) + cos(phi) * cos(dec) * cos(H)); }

function siderealTime(d, lw) { return rad * (280.16 + 360.9856235 * d) - lw; }

function astroRefraction(h) {
    if (h < 0) // the following formula works for positive altitudes only.
        h = 0; // if h = -0.08901179 a div/0 would occur.

    // formula 16.4 of "Astronomical Algorithms" 2nd edition by Jean Meeus (Willmann-Bell, Richmond) 1998.
    // 1.02 / tan(h + 10.26 / (h + 5.10)) h in degrees, result in arc minutes -> converted to rad:
    return 0.0002967 / Math.tan(h + 0.00312536 / (h + 0.08901179));
}

// general sun calculations

function solarMeanAnomaly(d) { return rad * (357.5291 + 0.98560028 * d); }

function eclipticLongitude(M) {

    var C = rad * (1.9148 * sin(M) + 0.02 * sin(2 * M) + 0.0003 * sin(3 * M)), // equation of center
        P = rad * 102.9372; // perihelion of the Earth

    return M + C + P + PI;
}

function sunCoords(d) {

    var M = solarMeanAnomaly(d),
        L = eclipticLongitude(M);

    return {
        dec: declination(L, 0),
        ra: rightAscension(L, 0)
    };
}


var SunCalc = {};


// calculates sun position for a given date and latitude/longitude

SunCalc.getPosition = function (date, lat, lng) {

    var lw  = rad * -lng,
        phi = rad * lat,
        d   = toDays(date),

        c  = sunCoords(d),
        H  = siderealTime(d, lw) - c.ra;

    return {
        azimuth: azimuth(H, phi, c.dec),
        altitude: altitude(H, phi, c.dec)
    };
};


// sun times configuration (angle, morning name, evening name)

var times = SunCalc.times = [
    [-0.833, 'sunrise',       'sunset'      ],
    [  -0.3, 'sunriseEnd',    'sunsetStart' ],
    [    -6, 'dawn',          'dusk'        ],
    [   -12, 'nauticalDawn',  'nauticalDusk'],
    [   -18, 'nightEnd',      'night'       ],
    [     6, 'goldenHourEnd', 'goldenHour'  ]
];

// adds a custom time to the times config

SunCalc.addTime = function (angle, riseName, setName) {
    times.push([angle, riseName, setName]);
};


// calculations for sun times

var J0 = 0.0009;

function julianCycle(d, lw) { return Math.round(d - J0 - lw / (2 * PI)); }

function approxTransit(Ht, lw, n) { return J0 + (Ht + lw) / (2 * PI) + n; }
function solarTransitJ(ds, M, L)  { return J2000 + ds + 0.0053 * sin(M) - 0.0069 * sin(2 * L); }

function hourAngle(h, phi, d) { return acos((sin(h) - sin(phi) * sin(d)) / (cos(phi) * cos(d))); }
function observerAngle(height) { return -2.076 * Math.sqrt(height) / 60; }

// returns set time for the given sun altitude
function getSetJ(h, lw, phi, dec, n, M, L) {

    var w = hourAngle(h, phi, dec),
        a = approxTransit(w, lw, n);
    return solarTransitJ(a, M, L);
}


// calculates sun times for a given date, latitude/longitude, and, optionally,
// the observer height (in meters) relative to the horizon

SunCalc.getTimes = function (date, lat, lng, height) {

    height = height || 0;

    var lw = rad * -lng,
        phi = rad * lat,

        dh = observerAngle(height),

        d = toDays(date),
        n = julianCycle(d, lw),
        ds = approxTransit(0, lw, n),

        M = solarMeanAnomaly(ds),
        L = eclipticLongitude(M),
        dec = declination(L, 0),

        Jnoon = solarTransitJ(ds, M, L),

        i, len, time, h0, Jset, Jrise;


    var result = {
        solarNoon: fromJulian(Jnoon),
        nadir: fromJulian(Jnoon - 0.5)
    };

    for (i = 0, len = times.length; i < len; i += 1) {
        time = times[i];
        h0 = (time[0] + dh) * rad;

        Jset = getSetJ(h0, lw, phi, dec, n, M, L);
        Jrise = Jnoon - (Jset - Jnoon);

        result[time[1]] = fromJulian(Jrise);
        result[time[2]] = fromJulian(Jset);
    }

    return result;
};


// moon calculations, based on http://aa.quae.nl/en/reken/hemelpositie.html formulas

function moonCoords(d) { // geocentric ecliptic coordinates of the moon

    var L = rad * (218.316 + 13.176396 * d), // ecliptic longitude
        M = rad * (134.963 + 13.064993 * d), // mean anomaly
        F = rad * (93.272 + 13.229350 * d),  // mean distance

        l  = L + rad * 6.289 * sin(M), // longitude
        b  = rad * 5.128 * sin(F),     // latitude
        dt = 385001 - 20905 * cos(M);  // distance to the moon in km

    return {
        ra: rightAscension(l, b),
        dec: declination(l, b),
        dist: dt
    };
}

SunCalc.getMoonPosition = function (date, lat, lng) {

    var lw  = rad * -lng,
        phi = rad * lat,
        d   = toDays(date),

        c = moonCoords(d),
        H = siderealTime(d, lw) - c.ra,
        h = altitude(H, phi, c.dec),
        // formula 14.1 of "Astronomical Algorithms" 2nd edition by Jean Meeus (Willmann-Bell, Richmond) 1998.
        pa = atan(sin(H), tan(phi) * cos(c.dec) - sin(c.dec) * cos(H));

    h = h + astroRefraction(h); // altitude correction for refraction

    return {
        azimuth: azimuth(H, phi, c.dec),
        altitude: h,
        distance: c.dist,
        parallacticAngle: pa
    };
};


// calculations for illumination parameters of the moon,
// based on http://idlastro.gsfc.nasa.gov/ftp/pro/astro/mphase.pro formulas and
// Chapter 48 of "Astronomical Algorithms" 2nd edition by Jean Meeus (Willmann-Bell, Richmond) 1998.

SunCalc.getMoonIllumination = function (date) {

    var d = toDays(date || new Date()),
        s = sunCoords(d),
        m = moonCoords(d),

        sdist = 149598000, // distance from Earth to Sun in km

        phi = acos(sin(s.dec) * sin(m.dec) + cos(s.dec) * cos(m.dec) * cos(s.ra - m.ra)),
        inc = atan(sdist * sin(phi), m.dist - sdist * cos(phi)),
        angle = atan(cos(s.dec) * sin(s.ra - m.ra), sin(s.dec) * cos(m.dec) -
                cos(s.dec) * sin(m.dec) * cos(s.ra - m.ra));

    return {
        fraction: (1 + cos(inc)) / 2,
        phase: 0.5 + 0.5 * inc * (angle < 0 ? -1 : 1) / Math.PI,
        angle: angle
    };
};


function hoursLater(date, h) {
    return new Date(date.valueOf() + h * dayMs / 24);
}

// calculations for moon rise/set times are based on http://www.stargazing.net/kepler/moonrise.html article

SunCalc.getMoonTimes = function (date, lat, lng, inUTC) {
    var t = new Date(date);
    if (inUTC) t.setUTCHours(0, 0, 0, 0);
    else t.setHours(0, 0, 0, 0);

    var hc = 0.133 * rad,
        h0 = SunCalc.getMoonPosition(t, lat, lng).altitude - hc,
        h1, h2, rise, set, a, b, xe, ye, d, roots, x1, x2, dx;

    // go in 2-hour chunks, each time seeing if a 3-point quadratic curve crosses zero (which means rise or set)
    for (var i = 1; i <= 24; i += 2) {
        h1 = SunCalc.getMoonPosition(hoursLater(t, i), lat, lng).altitude - hc;
        h2 = SunCalc.getMoonPosition(hoursLater(t, i + 1), lat, lng).altitude - hc;

        a = (h0 + h2) / 2 - h1;
        b = (h2 - h0) / 2;
        xe = -b / (2 * a);
        ye = (a * xe + b) * xe + h1;
        d = b * b - 4 * a * h1;
        roots = 0;

        if (d >= 0) {
            dx = Math.sqrt(d) / (Math.abs(a) * 2);
            x1 = xe - dx;
            x2 = xe + dx;
            if (Math.abs(x1) <= 1) roots++;
            if (Math.abs(x2) <= 1) roots++;
            if (x1 < -1) x1 = x2;
        }

        if (roots === 1) {
            if (h0 < 0) rise = i + x1;
            else set = i + x1;

        } else if (roots === 2) {
            rise = i + (ye < 0 ? x2 : x1);
            set = i + (ye < 0 ? x1 : x2);
        }

        if (rise && set) break;

        h0 = h2;
    }

    var result = {};

    if (rise) result.rise = hoursLater(t, rise);
    if (set) result.set = hoursLater(t, set);

    if (!rise && !set) result[ye > 0 ? 'alwaysUp' : 'alwaysDown'] = true;

    return result;
};


// export as Node module / AMD module / browser variable
if (typeof exports === 'object' && typeof module !== 'undefined') module.exports = SunCalc;
else if (typeof define === 'function' && define.amd) define(SunCalc);
else window.SunCalc = SunCalc;

}());
const SunCalc = module.exports;
const pad=n=>String(n).padStart(2,'0');
const key=d=>d.getFullYear()+'-'+pad(d.getMonth()+1)+'-'+pad(d.getDate())+'T'+pad(d.getHours())+':00';
const hm=d=>d?pad(d.getHours())+':'+pad(d.getMinutes()):'—';
const solCache = M.solCache = {};
async function coastInfo(lat,lon){
  const k=lat.toFixed(3)+','+lon.toFixed(3),C=store.get('bit_coast',{});if(C[k]!==undefined)return C[k];
  const R=[600,1500,3000],pts=[];for(let b=0;b<16;b++){const br=b*22.5*Math.PI/180;R.forEach(d=>pts.push([lat+d*Math.cos(br)/111320,lon+d*Math.sin(br)/(111320*Math.cos(lat*Math.PI/180)),br,d]))}
  const r=await fetch('https://api.open-meteo.com/v1/elevation?latitude='+pts.map(x=>x[0].toFixed(5)).join(',')+'&longitude='+pts.map(x=>x[1].toFixed(5)).join(',')).then(r=>r.json()).catch(()=>null);
  if(!r||!r.elevation)return null;let e=0,n=0,c=0;r.elevation.forEach((v,i)=>{if(v!=null&&v>0.5){const w=1/pts[i][3];e+=Math.sin(pts[i][2])*w;n+=Math.cos(pts[i][2])*w;c++}});
  const out=c===0||c>pts.length*0.85||Math.hypot(e,n)<1e-6?{n:null,land:c}:{n:(Math.atan2(-e,-n)*180/Math.PI+360)%360,land:c};
  const ks=Object.keys(C);if(ks.length>60)delete C[ks[0]];C[k]=out;store.set('bit_coast',C);return out}
function curEst(o,co){if(!o||o.cv==null||o.cd==null||o.ce)return;o.cv0=o.cv;o.cd0=o.cd;o.ce=1;if(!co||co.n==null)return;
  const r=Math.PI/180,n=[Math.sin(co.n*r),Math.cos(co.n*r)],t=[n[1],-n[0]],dt=(a,b)=>a[0]*b[0]+a[1]*b[1],C=[o.cv*Math.sin(o.cd*r),o.cv*Math.cos(o.cd*r)];
  const ct=0.6*dt(C,t),cn=0.18*dt(C,n);let vx=ct*t[0]+cn*n[0],vy=ct*t[1]+cn*n[1];
  if(o.ws!=null&&o.wd!=null){const wb=(o.wd+180)*r,wt=0.03*o.ws*(Math.sin(wb)*t[0]+Math.cos(wb)*t[1]);vx+=wt*t[0];vy+=wt*t[1]}
  if(o.wh!=null&&o.wvd!=null&&o.wh>0.05){const pb=(o.wvd+180)*r,p=[Math.sin(pb),Math.cos(pb)],pn=-dt(p,n),pt=dt(p,t);if(pn>0){const V=Math.min(1.2,0.585*Math.sqrt(9.81*o.wh)*Math.abs(pt)*pn)*3.6*Math.sign(pt);vx+=V*t[0];vy+=V*t[1]}}
  o.cv=Math.hypot(vx,vy);o.cd=(Math.atan2(vx,vy)/r+360)%360}
async function lakeFetch(lat,lon){
  const steps=[];for(let d=200;d<=8000;d+=400)steps.push(d);
  const pts=[[lat,lon]];for(let b=0;b<8;b++){const br=b*45*Math.PI/180;steps.forEach(d=>{pts.push([lat+d*Math.cos(br)/111320,lon+d*Math.sin(br)/(111320*Math.cos(lat*Math.PI/180))])})}
  const el=[];for(let i=0;i<pts.length;i+=100){const ch=pts.slice(i,i+100);const r=await fetch('https://api.open-meteo.com/v1/elevation?latitude='+ch.map(x=>x[0].toFixed(5)).join(',')+'&longitude='+ch.map(x=>x[1].toFixed(5)).join(',')).then(r=>r.json());if(!r||!r.elevation)return null;el.push(...r.elevation)}
  const e0=el[0];if(e0==null||e0<=0)return null;
  const out=[];for(let b=0;b<8;b++){let f=0;for(let j=0;j<steps.length;j++){const e=el[1+b*steps.length+j];if(e!=null&&Math.abs(e-e0)<=0.6)f=steps[j];else break}out.push(f)}
  return out.filter(f=>f>=300).length>=3?out:null;
}
function lakeWave(D,o){if(!D||D.sea||!D.fetch||o.ws==null||o.wd==null)return null;const F=D.fetch[Math.round(((o.wd%360)+360)%360/45)%8];if(!F)return 0;const U=o.ws/3.6;return Math.min(0.0016*U*Math.sqrt(F/9.81),0.0248*U*U)}
function WV(D,o){if(o.wh!=null)return {v:o.wh,e:false};const v=lakeWave(D,o);return v==null?null:{v,e:true}}
function solunar(day,lat,lon){
  const d0=new Date(day.getFullYear(),day.getMonth(),day.getDate());
  const k=d0.toDateString()+lat.toFixed(2)+lon.toFixed(2);
  if(solCache[k])return solCache[k];
  const step=5*60e3,alts=[];
  for(let t=d0.getTime()-step;t<=d0.getTime()+864e5+step;t+=step)alts.push([t,SunCalc.getMoonPosition(new Date(t),lat,lon).altitude]);
  const major=[];
  for(let i=1;i<alts.length-1;i++){const a=alts[i][1];if(a>alts[i-1][1]&&a>=alts[i+1][1])major.push({t:new Date(alts[i][0]),up:true});if(a<alts[i-1][1]&&a<=alts[i+1][1])major.push({t:new Date(alts[i][0]),up:false})}
  const inDay=x=>x.t>=d0&&x.t<new Date(d0.getTime()+864e5);
  const mt=SunCalc.getMoonTimes(d0,lat,lon);
  const minor=[];if(mt.rise)minor.push({t:mt.rise,rise:true});if(mt.set)minor.push({t:mt.set,rise:false});
  const st=SunCalc.getTimes(new Date(d0.getTime()+12*36e5),lat,lon);
  const ill=SunCalc.getMoonIllumination(new Date(d0.getTime()+12*36e5));
  const r={major:major.filter(inDay).sort((a,b)=>a.t-b.t),minor:minor.sort((a,b)=>a.t-b.t),rise:st.sunrise,set:st.sunset,ill};
  solCache[k]=r;return r;
}
function hourScore(date,D,lat,lon){
  const s=solunar(date,lat,lon),t=date.getTime()+30*60e3;
  const hrs=x=>Math.abs(x.getTime()-t)/36e5;
  let sol=0,solTxt='Ay geçişi dışında';
  s.major.forEach(m=>{const d=hrs(m.t);if(d<1.5){const v=30*(1-d/1.5);if(v>sol){sol=v;solTxt='Ay geçişi ('+hm(m.t)+')'}}});
  s.minor.forEach(m=>{const d=hrs(m.t);if(d<1){const v=15*(1-d);if(v>sol){sol=v;solTxt='Ay doğuşu/batışı ('+hm(m.t)+')'}}});
  const ph=8*Math.abs(Math.cos(2*Math.PI*s.ill.phase));
  let lig=0;[s.rise,s.set].forEach(x=>{if(!x)return;const d=hrs(x);if(d<1.5)lig=Math.max(lig,15*(1-d/1.5))});const ligT=lig>0;
  const o=D.H[key(date)]||{},prev=D.H[key(new Date(date.getTime()-3*36e5))]||{};
  let pr=0,prTxt='Basınç verisi yok',dp=null;
  if(o.p!=null&&prev.p!=null){dp=o.p-prev.p;
    if(dp<=-2){pr=6;prTxt='Hızlı düşüyor ('+fPd(dp)+'/3 sa)'}else if(dp<=-.5){pr=12;prTxt='Yavaş düşüyor ('+fPd(dp)+'/3 sa)'}else if(dp<.5){pr=6;prTxt='Sabit'}else if(dp<2){pr=0;prTxt='Yükseliyor (+'+fPd(dp)+'/3 sa)'}else{pr=-8;prTxt='Hızlı yükseliyor (+'+fPd(dp)+'/3 sa)'}}
  const fresh=!D.sea;
  let dim=0;if(o.cc!=null&&s.rise&&s.set&&date>s.rise&&date<s.set&&!(dp!=null&&dp<=-2)){dim=o.cc>=85?4:o.cc>=60?3:o.cc>=30?1.5:0;if(dim&&dp!=null&&dp<=-.5)dim*=1.5}
  if(dim)lig=Math.min(15,lig+dim);
  let wnd=0;if(o.ws!=null)wnd=fresh?(o.ws<5?2:o.ws<20?6:o.ws<30?-4:-12):(o.ws<12?6:o.ws<20?3:o.ws<30?-6:-15);
  let wav=0;if(!fresh&&o.wh!=null)wav=o.wh<.2?0:o.wh<1?6:o.wh<1.8?0:o.wh<2.5?-8:-18;
  let sst=0,sstTxt='';
  if(!fresh){if(o.sst!=null)sst=o.sst>=14&&o.sst<=24?5:(o.sst>=12&&o.sst<=27?0:-6);sstTxt=o.sst==null?'Bu noktada deniz verisi yok':fTe(o.sst,1)}
  else{let at=0;if(o.t!=null)at=o.t>=10&&o.t<=26?3:(o.t>=4&&o.t<=30?0:-5);
    let rv=0,rvTxt='';const dk=d=>d.getFullYear()+'-'+pad(d.getMonth()+1)+'-'+pad(d.getDate());
    if(D.RD){const today=D.RD[dk(date)],prev=[1,2,3].map(i=>D.RD[dk(new Date(date.getTime()-i*864e5))]).filter(v=>v!=null);
      if(today!=null&&today>=1&&prev.length){const base=prev.reduce((a,b)=>a+b,0)/prev.length,r=today/Math.max(base,.01);
        const pk=Math.max(...prev),pm=Math.min(...prev),dc=(c,t)=>{rv=Math.round(-10+15*c);rvTxt=t};
        if(r>=1.8)dc(.2,'Nehir debisi hızla yükseliyor (taşkın, çamurlu su)');else if(r<.8||(pk>today*1.05&&pk>=pm*1.15))dc(1,'Nehir debisi tepeden sonra düşüyor (en verimli)');else if(r>1.05)dc(.6,'Nehir debisi hafif yükseliyor');else dc(.8,'Nehir debisi sabit')
        rvTxt+=' · '+fmt1(today)+' m³/sn'}}
    sst=at+rv;sstTxt=(o.t!=null?'Sıcaklık '+fTe(o.t):'')+(rvTxt?(o.t!=null?' · ':'')+rvTxt:'')}
  let cur=0,curTxt='';if(!fresh&&o.cv!=null){cur=o.cv<0.3?0:o.cv<1.5?4:o.cv<3?1:-5;curTxt=fCur(o.cv)+' '+dirName(o.cd)+' · '+(o.cv<0.3?'durgun':o.cv<1.5?'hafif, balığı hareketlendirir':o.cv<3?'orta':'kuvvetli')}
  let score=Math.max(5,Math.min(98,Math.round(30+sol+ph+lig+pr+wnd+wav+sst+cur)));
  const wvG=(()=>{try{const w=WV(D,o);return w?w.v:null}catch(e){return null}})(),gate=(wvG!=null&&wvG>2)||(o.ws!=null&&o.ws>=30);if(gate)score=Math.min(score,40);
  const gP=gate?[['Sert hava sınırı',0,'Dalga 2 m’yi ya da rüzgâr 30 km/s’yi geçince puan en fazla 40']]:[];
  if(fresh)return {score,o,dp,fresh,parts:[
    ['Ay takvimi',Math.round((sol+ph)/38*100),solTxt],
    ['Gün ışığı',Math.round(lig/15*100),ligT?(dim?'Gün doğumu/batımı yakın · kapalı hava':'Gün doğumu ya da batımına yakın'):dim?'Kapalı hava, loş ışık':'Alacakaranlık dışında'],
    ['Basınç eğilimi',Math.round((pr+8)/20*100),prTxt],
    ['Rüzgâr',Math.round((wnd+12)/18*100),(o.ws!=null?'Rüzgâr '+fWs(o.ws):'Veri yok')],
    ['Sıcaklık ve su akışı',Math.round((sst+15)/23*100),sstTxt||'Veri yok']].concat(gP)};
  return {score,o,dp,fresh,parts:[
    ['Ay takvimi',Math.round((sol+ph)/38*100),solTxt],
    ['Gün ışığı',Math.round(lig/15*100),ligT?(dim?'Gün doğumu/batımı yakın · kapalı hava':'Gün doğumu ya da batımına yakın'):dim?'Kapalı hava, loş ışık':'Alacakaranlık dışında'],
    ['Basınç eğilimi',Math.round((pr+8)/20*100),prTxt],
    ['Rüzgâr ve dalga',Math.round((wnd+wav+33)/45*100),(o.ws!=null?'Rüzgâr '+fWs(o.ws):'')+(o.wh!=null?' · dalga '+fWh(o.wh):'')],
    ['Deniz suyu',o.sst==null?null:Math.round((sst+6)/11*100),sstTxt]].concat(curTxt?[['Akıntı (tahmini)',Math.round((cur+5)/9*100),curTxt]]:[]).concat(gP)};
}

Object.assign(M, { coastInfo, curEst, lakeFetch, WV, solunar, hourScore });
})(LD, { exports: {} }, {}, u => get(u), { get: (k, v) => v, set() {} }, String, String, String, String, String, String, String);
const solCache = M.solCache;

module.exports = { zone, LD, coastInfo: M.coastInfo, curEst: M.curEst, lakeFetch: M.lakeFetch, WV: M.WV, solunar: M.solunar, hourScore: M.hourScore };
