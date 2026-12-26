/* ============ PICTURES MADE OF SPARKS ============ each is drawn on a hidden 1920 x 1080 sheet; the sparks then take its places and colours */
const ART=(()=>{
const c=document.createElement('canvas');c.width=1920;c.height=1080;const g=c.getContext('2d',{willReadFrequently:true});
const GOLD=['#fff6d0','#ffd36b','#ff9a35'],grad=(y0,y1,s=GOLD)=>{const l=g.createLinearGradient(0,y0,0,y1);s.forEach((v,i)=>l.addColorStop(i/(s.length-1),v));return l};
const begin=()=>{g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation='source-over';g.clearRect(0,0,1920,1080);g.lineCap=g.lineJoin='round';g.textAlign='center';g.textBaseline='alphabetic'};
const cut=f=>{g.globalCompositeOperation='destination-out';f();g.globalCompositeOperation='source-over'};
/* writing, centred on x, its capitals h tall and standing on y */
const word=(t,x,y,h,fam='"Red Hat Display"',w=900,sp=0,s)=>{g.font=`${w} 200px ${fam}`;const m=g.measureText(t),k=h/(m.actualBoundingBoxAscent+m.actualBoundingBoxDescent);g.save();g.translate(x,y);g.scale(k,k);g.letterSpacing=sp+'px';if(s)g.fillStyle=grad(-200*.72,0,s);g.fillText(t,sp/2,-m.actualBoundingBoxDescent);g.restore()};
const num=(t,x,y,h,s)=>{begin();word(t,x,y,h,undefined,900,-8,s||['#ffdf82','#ffb22c','#ff6f18'])};
/* one animal of the wheel, in a box s wide round x, y */
const beast=(e,x,y,s,bold)=>{g.font=`700 200px Animals`;g.textAlign='left';const m=g.measureText(e),w=m.actualBoundingBoxLeft+m.actualBoundingBoxRight,h=m.actualBoundingBoxAscent+m.actualBoundingBoxDescent,k=s/Math.max(w,h);g.save();g.translate(x,y);g.scale(k,k);const X=m.actualBoundingBoxLeft-w/2,Y=m.actualBoundingBoxAscent-h/2;g.fillText(e,X,Y);if(bold){g.lineWidth=bold;g.strokeStyle=g.fillStyle;g.strokeText(e,X,Y)}g.restore()};

/* the goat of fire: curled horns, a face with paper-cut lines, a beard. Drawn on a square of 1000, its middle at x = 500 */
const goat=(cx,cy,size)=>{begin();g.translate(cx-size/2,cy-size/2);g.scale(size/1000,size/1000);
 const both=f=>{for(const s of[1,-1]){g.save();if(s<0){g.translate(1000,0);g.scale(-1,1)}f();g.restore()}},path=d=>new Path2D(d);
 /* fire between the horns */
 g.fillStyle=grad(20,300,['#ffb03a','#ff6a1e','#ff3d1c']);
 g.save();g.translate(500,268);g.scale(1.55,1.5);g.translate(-500,-268);g.fill(path('M500 8C530 80 508 112 548 152C566 122 560 100 556 74C604 126 612 196 580 268L420 268C388 200 400 150 436 104C436 136 440 150 456 164C492 122 474 70 500 8Z'));g.restore();
 /* ears */
 both(()=>{g.fillStyle=grad(420,620,['#ffc85c','#ff8a2e']);g.fill(path('M372 420C290 432 200 500 156 612C250 622 340 570 392 500Z'));cut(()=>{g.lineWidth=13;g.stroke(path('M350 462C290 486 240 530 206 584'))})});
 /* horns: a ribbon that winds inwards and gets thinner, with a cut for every ridge */
 both(()=>{const C=[232,300],A=a=>{const k=a/600,r=218*(1-k)**.82+16,w=(66*(1-k)**.8+7);const q=(-14-a)*Math.PI/180;return[C[0]+Math.cos(q)*r,C[1]+Math.sin(q)*r,Math.cos(q),Math.sin(q),w]};
  const l=[],o=[];for(let a=0;a<=560;a+=5){const[x,y,u,v,w]=A(a);o.push([x+u*w,y+v*w]);l.push([x-u*w*.62,y-v*w*.62])}
  g.beginPath();o.forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p));l.reverse().forEach(p=>g.lineTo(...p));g.closePath();
  cut(()=>{g.lineWidth=26;g.stroke()});g.fillStyle=grad(60,560,['#fff3c0','#ffce5e','#ff9c36']);g.fill();
  cut(()=>{for(let a=22;a<520;a+=Math.max(13,25-a*.02)){const[x,y,u,v,w]=A(a),[X,Y,U,Vv,W]=A(a+9);g.lineWidth=9-a*.009;g.beginPath();g.moveTo(X+U*W*.98,Y+Vv*W*.98);g.quadraticCurveTo(x+u*w*.3,y+v*w*.3,x-u*w*.34,y-v*w*.34);g.stroke()}})});
 /* face */
 const face=path('M500 228C560 226 612 262 628 322C640 372 640 430 622 486C606 540 594 590 586 648C580 712 548 756 500 758C452 756 420 712 414 648C406 590 394 540 378 486C360 430 360 372 372 322C388 262 440 226 500 228Z');
 cut(()=>{g.lineWidth=30;g.stroke(face)});g.fillStyle=grad(228,758,['#fff6cf','#ffd873','#ffb648']);g.fill(face);
 /* beard: five tongues */
 const beard=path('M424 726C410 800 432 850 452 890C458 862 462 846 470 834C474 900 488 950 500 992C512 950 526 900 530 834C538 846 542 862 548 890C568 850 590 800 576 726C556 764 530 780 500 780C470 780 444 764 424 726Z');
 g.fillStyle=grad(726,992,['#ffc65a','#ff7a28','#ff4a1c']);g.fill(beard);
 cut(()=>{g.lineWidth=11;
  both(()=>{/* eye, brow, cheek curl, side of the nose, nostril */
   g.fill(path('M398 442C424 410 462 412 482 452C452 470 420 468 398 442Z'));
   g.stroke(path('M392 396C420 368 458 370 484 398'));
   g.stroke(path('M404 520C440 516 456 548 438 572C424 588 402 574 412 556'));
   g.stroke(path('M476 500C470 560 458 610 446 640'));
   g.fill(path('M448 672C462 660 482 668 486 690C470 696 454 690 448 672Z'));
   g.stroke(path('M500 716C482 736 458 734 444 722'))});
  g.stroke(path('M500 690L500 716'));
  /* flame on the forehead */
  g.fill(path('M500 246C512 282 540 298 536 334C534 362 518 378 500 380C482 378 466 362 464 334C460 298 488 282 500 246Z'))});
 g.fillStyle='#ff4a22';g.fill(path('M500 272C508 298 526 312 523 336C521 354 511 364 500 366C489 364 479 354 477 336C474 312 492 298 500 272Z'));
 both(()=>{g.fillStyle='#fffbe8';g.beginPath();g.roundRect(428,435,32,15,7);g.fill()})};
const icon={
 tower(x,y,s){begin();g.translate(x,y);g.scale(s/600,s/600);g.lineWidth=20;const S=d=>g.stroke(new Path2D(d));g.strokeStyle=grad(-120,300,['#ffffff','#7fd4ff','#2f7bff']);S('M0 -110L-120 290M0 -110L120 290M-38 20L38 20M-72 130L72 130M-104 240L104 240M-38 20L72 130M38 20L-72 130M-72 130L104 240M72 130L-104 240');g.fillStyle='#fff';g.beginPath();g.arc(0,-130,30,0,7);g.fill();
  for(let i=1;i<4;i++)for(const d of[0,Math.PI]){g.strokeStyle=d?'#4aa8ff':'#ff5a5f';g.lineWidth=24-i*2;g.beginPath();g.arc(0,-130,60+i*66,d-.72,d+.72);g.stroke()}},
 home(x,y,s){begin();g.translate(x,y);g.scale(s/600,s/600);g.lineWidth=30;g.strokeStyle=grad(-260,260);g.stroke(new Path2D('M-270 0L0 -240L270 0M-200 -30L-200 250L200 250L200 -30'));g.fillStyle=grad(-60,180,['#ff9a8a','#ff3b46']);g.fill(new Path2D('M0 190C-150 90 -130 -40 -62 -44C-24 -46 -6 -20 0 0C6 -20 24 -46 62 -44C130 -40 150 90 0 190Z'))},
 helmet(x,y,s){begin();g.translate(x,y);g.scale(s/600,s/600);g.fillStyle=grad(-220,160);g.fill(new Path2D('M-220 110C-226 -60 -130 -170 -56 -190L-56 -210C-56 -226 -44 -236 -30 -236L30 -236C44 -236 56 -226 56 -210L56 -190C130 -170 226 -60 220 110Z'));g.fill(new Path2D('M-280 142L280 142C300 142 300 206 280 206L-280 206C-300 206 -300 142 -280 142Z'));cut(()=>{g.lineWidth=16;g.stroke(new Path2D('M-56 -190L-72 20M56 -190L72 20M-150 -110C-176 -60 -184 -20 -186 30M150 -110C176 -60 184 -20 186 30'))});g.strokeStyle='#8fd8ff';g.lineWidth=20;for(let i=1;i<3;i++){g.beginPath();g.arc(0,-236,40+i*50,-2.3,-.84);g.stroke()}},
 summit(x,y,s){begin();g.translate(x,y);g.scale(s/600,s/600);g.fillStyle=grad(-20,290,['#bfe6ff','#3f8dff','#1b46c9']);g.fill(new Path2D('M-330 290L-150 60L-90 110L10 -10L90 -10L160 90L200 60L330 290Z'));cut(()=>{g.lineWidth=14;g.stroke(new Path2D('M10 -10L-20 90L30 130L0 210M90 -10L110 80L70 150M-150 60L-160 150L-120 200M200 60L210 150'))});g.fillStyle=grad(-290,-10);beast('🐐',50,-146,270)}};
const loop=(cx,cy,w,h)=>{begin();for(let i=0;i<900;i++){const q=i/900*6.2832,x=cx+Math.cos(q)*w,y=cy+Math.sin(2*q)*h,k=(Math.cos(q)+1)/2;g.fillStyle=k<.42?'#3b8cff':k>.58?'#ff3b4a':'#ffe2a0';g.beginPath();g.arc(x,y,15+9*Math.abs(Math.cos(q)),0,7);g.fill()}};
/* the wheel of twelve: turned so that number 0 stands at the top */
const wheel=(cx,cy,R,s)=>{begin();[...'🐀🐂🐅🐇🐉🐍🐎🐐🐒🐓🐕🐖'].forEach((e,i)=>{g.setTransform(1,0,0,1,cx,cy);g.rotate(i*Math.PI/6);g.fillStyle='#ffd06a';beast(e,0,-R,s,3);g.fillStyle='#ff8f3c';g.font=`900 ${s*.42}px Chars`;g.textAlign='center';g.fillText('鼠牛虎兔龍蛇馬羊猴雞狗豬'[i],0,-R+s*.98)});g.setTransform(1,0,0,1,0,0)};
return{c,g,num,goat,icon,loop,wheel,begin,word,grad}})();
