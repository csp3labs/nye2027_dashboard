/* ============ GOATS TO CHOOSE FROM ============ each draws a goat round cx, cy, about size wide */
const GOATS=(()=>{const g=ART.g,{grad,begin}=ART,PI=Math.PI,RED=['#ffc65a','#ff7a28','#ff4a1c'];
const cut=f=>{g.globalCompositeOperation='destination-out';f();g.globalCompositeOperation='source-over'},P=d=>new Path2D(d);
const icon=(i,x,y,w,col,flip)=>{const[l,t,W,H,ds]=ICONS[i],k=w/W;g.save();g.translate(x,y);g.scale(flip?-k:k,k);g.translate(-l-W/2,-t-H/2);g.fillStyle=col||grad(t,t+H);for(const d of ds)g.fill(P(d),'evenodd');g.restore()};
/* a leg, neck or horn: a smooth line through the points [x, y, half its thickness] */
const limb=(p,f)=>{const q=(a,b,c,d,t)=>.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t*t*t),o=[];for(let i=0;i<p.length-1;i++){const a=p[i-1]||p[i],b=p[i],c=p[i+1],d=p[i+2]||c;for(let t=0;t<1;t+=.02)o.push([0,1,2].map(j=>q(a[j],b[j],c[j],d[j],t)))}
 for(const[x,y,r]of o){g.beginPath();g.arc(x,y,Math.max(1,r+(f||0)),0,7);g.fill()}return o};
const curl=(x,y,r,a,s=1)=>{g.beginPath();for(let i=0;i<=60;i++){const k=i/60,q=a+s*k*PI*3.1,R=r*(1-k*.86);g[i?'lineTo':'moveTo'](x+Math.cos(q)*R,y+Math.sin(q)*R)}g.stroke()};
const cloud=(x,y,s,c=RED)=>{g.save();g.translate(x,y);g.scale(s,s);g.strokeStyle=c[1];g.lineWidth=15;curl(-70,0,52,PI/2,1);curl(20,-26,66,PI*.6,1);curl(104,8,44,PI/2,-1);g.beginPath();g.moveTo(-150,54);g.lineTo(190,54);g.stroke();g.restore()};
/* a straight lower edge becomes tufts of fur */
const fur=(x,X,y,s)=>cut(()=>{const n=Math.round((X-x)/s*13),w=(X-x)/n;g.beginPath();g.moveTo(x,y+s*.2);for(let i=0;i<n;i++){const a=x+i*w;g.lineTo(a,y+s*.03);g.quadraticCurveTo(a+w*.2,y-s*(.10+.05*(i%2)),a+w*.72,y-s*(.13+.05*(i%2)));g.quadraticCurveTo(a+w*.6,y-s*.04,a+w,y+s*.03)}g.lineTo(X,y+s*.2);g.closePath();g.fill()});
/* the leaping mountain goat, on a square of 1000 */
const leap=()=>{const C=grad(60,980,['#fff3c0','#ffd062','#ff9a35','#ff5f22']);
 const far=()=>{limb([[610,480,46],[735,520,25],[815,470,15],[880,505,12],[905,540,13]]);limb([[340,610,70],[330,745,38],[375,815,18],[300,915,12],[262,948,14]])};
 const near=()=>{limb([[290,600,92],[215,715,44],[240,800,19],[130,880,12],[88,918,15]]);limb([[585,470,72],[690,590,28],[640,665,15],[690,725,12],[718,752,14]])};
 g.fillStyle=C;far();limb([[222,560,24],[160,500,16],[120,505,4]]);
 cut(()=>limb([[290,600,92],[430,545,92],[580,455,100],[680,345,60],[740,270,48]],13));g.fillStyle=C;limb([[285,600,96],[430,540,92],[580,455,102],[680,345,62],[742,268,48]]);
 cut(()=>{const s=g.fillStyle;limb([[215,715,44],[240,800,19],[130,880,12]],10);g.fillStyle=s});g.fillStyle=C;near();
 limb([[752,262,50],[818,292,34],[872,325,24],[884,330,20]]);limb([[812,322,17],[822,372,13],[800,432,2]]);
 /* horns, the far one first */
 limb([[784,222,17],[800,120,16],[735,30,12],[640,2,7],[560,22,2]]);cut(()=>limb([[752,225,22],[745,118,20],[660,48,15],[545,42,10],[452,96,2]],11));g.fillStyle=C;const h=limb([[752,225,23],[745,118,21],[660,48,16],[545,42,10],[452,96,2]]);
 cut(()=>limb([[722,262,18],[668,272,16],[622,300,2]],10));g.fillStyle=C;limb([[722,262,17],[668,272,15],[622,300,2]]);
 cut(()=>{for(let i=16;i<h.length-24;i+=11){const[x,y,r]=h[i],[X,Y]=h[i+3],a=Math.atan2(Y-y,X-x)+PI/2;g.lineWidth=6;g.beginPath();g.moveTo(x-Math.cos(a)*r*.2,y-Math.sin(a)*r*.2);g.lineTo(x+Math.cos(a)*r*1.1,y+Math.sin(a)*r*1.1);g.stroke()}
  g.beginPath();g.ellipse(796,268,11,8,.4,0,7);g.fill();g.lineWidth=6;g.stroke(P('M884 338C866 350 850 346 838 336'));
  g.lineWidth=11;curl(282,608,62,-2.4,1);curl(575,462,60,-2.6,1);g.lineWidth=9;for(const d of['M392 500C430 520 480 510 508 474','M404 548C446 562 494 548 516 520','M424 596C458 602 494 588 512 566','M668 316C660 356 640 384 610 398','M706 330C700 366 684 394 656 414'])g.stroke(P(d))})};
/* a standing goat, on a square of 1000; a kid has short horns, no beard and an edge that keeps it clear of the goat behind it */
const stand=kid=>{const C=kid?grad(250,880,['#fff0b0','#ffc24e','#ff8a2e']):grad(60,880,['#fff3c0','#ffce5e','#ff8a2e']),
 B=[[290,500,112],[430,495,104],[590,490,110],[690,395,70],[762,290,46]],H=[[772,272,48],[840,315,34],[890,345,22],[898,349,20]],far=[[[680,540,45],[705,680,24],[700,780,17],[708,858,15]],[[360,570,60],[374,690,32],[398,775,17],[384,858,15]]],near=[[[604,550,60],[622,690,27],[616,780,18],[622,862,16]],[[285,560,82],[245,680,36],[282,770,18],[262,862,16]]],T=[[205,470,26],[150,430,17],[112,445,3]];
 if(kid)cut(()=>[B,H,...far,...near,T].forEach(l=>limb(l,26)));
 g.fillStyle=C;far.forEach(l=>limb(l));limb(T);cut(()=>near.forEach(l=>limb(l.slice(1),11)));g.fillStyle=C;limb(B);near.forEach(l=>limb(l));limb(H);
 if(kid){limb([[770,236,17],[752,196,13],[722,176,3]])}else{limb([[826,350,18],[834,404,14],[812,462,2]]);limb([[796,232,18],[800,140,15],[740,70,10],[668,62,2]]);cut(()=>limb([[768,238,22],[756,150,18],[690,92,13],[596,102,2]],11));g.fillStyle=C;const h=limb([[768,238,22],[756,150,18],[690,92,13],[596,102,2]]);cut(()=>{g.lineWidth=7;for(let i=14;i<h.length-20;i+=11){const[x,y,r]=h[i],[X,Y]=h[i+3],a=Math.atan2(Y-y,X-x)+PI/2;g.beginPath();g.moveTo(x-Math.cos(a)*r*.2,y-Math.sin(a)*r*.2);g.lineTo(x+Math.cos(a)*r*1.1,y+Math.sin(a)*r*1.1);g.stroke()}})}
 const ear=[[742,282,17],[690,300,16],[640,338,2]];cut(()=>limb(ear,11));g.fillStyle=C;limb(ear);
 cut(()=>{g.beginPath();g.ellipse(806,284,kid?14:11,kid?12:8,.4,0,7);g.fill();g.lineWidth=12;curl(292,500,64,-2.4,1);curl(588,482,62,-2.6,1);if(!kid){g.lineWidth=10;for(const d of['M392 444C430 462 470 460 500 440','M396 494C436 512 476 508 506 488','M400 542C440 558 480 554 512 536','M678 344C672 384 654 410 626 424'])g.stroke(P(d))}})};
const at=(cx,cy,s,f)=>{g.save();g.translate(cx-s/2,cy-s/2);g.scale(s/1000,s/1000);f();g.restore()};
return{
 A:['Goat of fire (now)',(x,y,s)=>ART.goat(x,y,s)],
 B:['Leaping mountain goat',(x,y,s)=>{begin();at(x+s*.02,y-s*.01,s*1.12,leap);cloud(x+s*.27,y+s*.44,.95*s/860);cloud(x-s*.42,y-s*.12,.62*s/860)}],
 C:['Proud goat',(x,y,s)=>{begin();icon('goat',x,y-s*.02,s);fur(x-s*.5,x+s*.1,y+s*.44,s)}],
 D:['Ram with curled horn',(x,y,s)=>{begin();icon('ram',x,y-s*.02,s);fur(x-s*.5,x+s*.4,y+s*.44,s)}],
 E:['Three goats',(x,y,s)=>{begin();at(x,y-s*.10,s*.92,()=>stand());at(x-s*.30,y+s*.215,s*.52,()=>stand(1));g.save();g.translate(2*(x+s*.31),0);g.scale(-1,1);at(x+s*.31,y+s*.215,s*.52,()=>stand(1));g.restore();g.fillStyle=RED[1];g.fillRect(x-s*.52,y+s*.432,s*1.04,s*.012)}],
 F:['Paper-cut medallion',(x,y,s)=>{begin();const r=s*.5;g.strokeStyle=grad(y-r,y+r);g.lineWidth=16;for(const k of[.985,.80]){g.beginPath();g.arc(x,y,r*k,0,7);g.stroke()}
   for(let i=0;i<24;i++){const a=i/24*PI*2;g.save();g.translate(x+Math.cos(a)*r*.892,y+Math.sin(a)*r*.892);g.rotate(a+PI/2);g.lineWidth=7;g.strokeStyle='#ff9a35';curl(0,2,r*.066,0,1);g.restore()}
   g.save();g.beginPath();g.arc(x,y,r*.77,0,7);g.clip();at(x-r*.02,y+r*.02,r*1.34,()=>stand());cloud(x-r*.24,y-r*.36,.5*s/860);cloud(x-r*.02,y+r*.60,.44*s/860);g.restore()}]}})();
