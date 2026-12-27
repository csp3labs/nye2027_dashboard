/* ============ SPARKS ============ one cloud of N lights that turns from one picture into the next, with the backgrounds and lanterns that go with it.
   Everything is worked out from the time alone, so the show can jump to any second */
function makeSparks(N){
const T=THREE,HW=960,HH=540,cam=new T.PerspectiveCamera(2*Math.atan(HH/1800)*180/Math.PI,16/9,10,6000);cam.position.z=1800;
let sd=11;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;
const U={uT:{value:0},uM:{value:1},uH:{value:1},uB:{value:0},uSp:{value:new T.Vector2},uCa:{value:new T.Vector2},uCb:{value:new T.Vector2},uWa:{value:0},uTop:{value:new T.Vector2},uDim:{value:1},uSz:{value:new T.Vector2(4,4)},uV:{value:1080},uEy:{value:1200}},EM=[2300,1200];

/* a picture -> places and colours. kind of light (w): -1 floating ember, 0 to 1 steady with a running glow, 2 to 3 flame that rises off the picture */
const FIRE=[1,.55,.16];
const shape=(draw,o={})=>{const p=new Float32Array(N*3),q=new Float32Array(N*4);let n=0,size=4;
 if(draw){draw();const d=ART.g.getImageData(0,0,1920,1080).data,at=[];for(let i=3;i<d.length;i+=4)if(d[i]>140)at.push(i>>2);
  n=Math.min(Math.round(N*.94),Math.round(at.length/(o.thin||5.5)));size=Math.min(o.big||6.5,Math.max(2.6,(o.dens||1.55)*Math.sqrt(at.length/n)));
  const cx=o.cx??960,w=o.w||900;
  for(let i=0;i<n;i++){const j=at[Math.floor((i+rnd())/n*at.length)],x=j%1920+rnd(),y=(j/1920|0)+rnd(),k=j*4,f=o.fire&&rnd()<o.fire;
   p.set([x-HW,HH-y,(o.deep?o.deep*(1-((x-cx)/w*2)**2):0)+(rnd()-.5)*(o.thick||14)],i*3);
   q.set([(d[k]/255)**1.6,(d[k+1]/255)**1.6,(d[k+2]/255)**1.6,f?2+rnd():(o.run?o.run(x,y):x/1920)%1],i*4);if(f)q.set(FIRE,i*4)}
  /* so that sparks don't all start from the same side */
  for(let i=n-1;i>0;i--){const j=rnd()*(i+1)|0;for(let c=0;c<3;c++){const v=p[i*3+c];p[i*3+c]=p[j*3+c];p[j*3+c]=v}for(let c=0;c<4;c++){const v=q[i*4+c];q[i*4+c]=q[j*4+c];q[j*4+c]=v}}}
 for(let i=n;i<N;i++){if(o.ball){/* one giant firework: 220 rays, dense at their tips */const y=i%220,u=1-2*(y+.5)/220,a=y*2.39996,l=rnd()**.55,r=o.ball*(.12+.88*l)*(.9+.1*Math.sin(y*7)),s=Math.sqrt(1-u*u),j=()=>(rnd()-.5)*(4+16*l);p.set([Math.cos(a)*s*r+j(),u*r+(o.by||0)+j(),Math.sin(a)*s*r*.6],i*3);const g=y%5===0;q.set(g?[.35,.75,1,rnd()]:y%5===2?[1,.22,.26,rnd()]:[1,.42+l*.4,.08+l*.4,rnd()],i*4)}
  else{p.set([(rnd()-.5)*EM[0],(rnd()-.5)*EM[1],(rnd()-.5)*900],i*3);const c=o.ember||[1,.62,.25];q.set([...c,i-n<(o.embers??900)?-1:-2],i*4)}}
 return{p,q,size,o}};

const geo=new T.BufferGeometry(),A={};for(const[k,s]of[['position',3],['aB',3],['aCa',4],['aCb',4]]){A[k]=new T.Float32BufferAttribute(new Float32Array(N*s),s);A[k].setUsage(35048);geo.setAttribute(k,A[k])}
{const r=new Float32Array(N*4);for(let i=0;i<r.length;i++)r[i]=rnd();geo.setAttribute('aR',new T.Float32BufferAttribute(r,4))}
const mat=(vs,fs,o={})=>new T.ShaderMaterial({uniforms:{...U,...o.u},vertexShader:vs,fragmentShader:'precision highp float;'+fs,transparent:true,depthTest:false,depthWrite:false,blending:o.add?T.AdditiveBlending:T.NormalBlending});
const pts=new T.Points(geo,mat(`attribute vec3 aB;attribute vec4 aCa,aCb,aR;uniform float uT,uM,uH,uV,uEy,uB,uWa,uDim;uniform vec2 uSp,uCa,uCb,uTop,uSz;varying vec4 c;
vec3 turn(vec3 p,vec2 o,float a){p.xy-=o;float s=sin(a),k=cos(a);p.xy=vec2(p.x*k+p.y*s,p.y*k-p.x*s)+o;return p;}
/* where a light of this kind is right now, and how bright */
vec4 live(vec3 p,float w,vec2 o,float a,float top){
 if(w<-1.5)return vec4(p,0.);
 if(w<-.5){float v=25.+60.*aR.x;p.y=mod(p.y+uEy*.5+uT*v,uEy)-uEy*.5;p.x+=sin(uT*(.3+aR.y)+aR.z*40.)*50.;return vec4(p,.75*(.4+.6*sin(uT*(1.+2.*aR.w)+aR.x*50.)));}
 p=turn(p,o,a);
 if(w>1.5){float l=fract(uT*(.35+.45*aR.x)+aR.y);p.y+=l*(90.+150.*aR.z);p.x+=sin(uT*3.+p.y*.02+aR.w*4.)*26.*l;p.z+=30.;return vec4(p,(1.-l)*.8);}
 float run=pow(.5+.5*sin((w-uT*.22)*12.566),8.),b=.72+.28*sin(uT*(2.+4.*aR.x)+aR.y*60.)+run*.55;
 if(top>.5){float n=smoothstep(330.,120.,abs(p.x-o.x))*step(o.y,p.y);b*=mix(.5,2.1,n);}
 return vec4(p,b);}
void main(){float s=.55,k=clamp(uM*(1.+s)-aR.w*s,0.,1.);k=k*k*(3.-2.*k);
 vec4 a=live(position,aCa.w,uCa,uSp.x,uTop.x),b=live(aB,aCb.w,uCb,uSp.y,uTop.y);float arc=sin(k*3.14159);
 vec3 p=mix(a.xyz,b.xyz,k),d=normalize(aR.xyz-.5);
 p+=arc*uB*(d*vec3(1.,.8,1.)*(.3+aR.z)+vec3(sin(p.y*.006+uT)*.35,cos(p.x*.005+uT*.8)*.35,0.));
 float q=p.x*0.;vec2 o=mix(uCa,uCb,k);float x=p.x-o.x,cs=cos(uWa),sn=sin(uWa);p.x=o.x+x*cs+p.z*sn;p.z=p.z*cs-x*sn;
 vec4 m=modelViewMatrix*vec4(p,1.);gl_Position=projectionMatrix*m;
 float sz=mix(aCa.w<-.5?5.+7.*aR.z:uSz.x,aCb.w<-.5?5.+7.*aR.z:uSz.y,k);
 gl_PointSize=max(1.4,sz*(.75+.5*aR.x)*uH/uV*1800./-m.z);
 c=vec4(mix(aCa.rgb,aCb.rgb,k)*(1.+arc*.5),mix(a.w,b.w,k)*uDim);if(c.a<=0.001)gl_Position=vec4(9.,9.,9.,1.);}`,
`varying vec4 c;void main(){float d=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(c.rgb*c.a*(smoothstep(1.,.35,d)*.85+.5*exp(-d*d*9.)),1.);}`,{add:1}));pts.frustumCulled=false;

/* the backgrounds: red lacquer with gold waves for the zodiac, and blue light meeting red light for the two partners */
const BU={uRed:{value:0},uDuo:{value:0},uA:{value:0},uX:{value:0},uMeet:{value:0},uAr:{value:1.7778}};
const back=new T.Mesh(new T.BufferGeometry().setAttribute("position",new T.Float32BufferAttribute([-1,-1,0,1,-1,0,1,1,0,-1,-1,0,1,1,0,-1,1,0],3)),mat('varying vec2 n;void main(){n=position.xy;gl_Position=vec4(position.xy,0.,1.);}',
`varying vec2 n;uniform float uT,uRed,uDuo,uA,uX,uMeet,uAr;
float hs(vec2 p){return fract(sin(dot(p,vec2(41.3,289.1)))*43758.5);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hs(i),hs(i+vec2(1,0)),f.x),mix(hs(i+vec2(0,1)),hs(i+1.),f.x),f.y);}
float fb(vec2 p){return ns(p)*.55+ns(p*2.1+7.)*.3+ns(p*4.3+3.)*.15;}
/* one row of waves: half circles, one inside the other, drawn as gold lines */
vec4 wave(vec2 p,float y,float r,float sh){float X=mod(p.x+sh,r*2.)-r,d=length(vec2(X,p.y-y)),in1=step(d,r)*step(y-r,p.y);float b=fract(d/r*4.),l=smoothstep(.0,.07,b)*smoothstep(.24,.17,b);return vec4(vec3(1.,.66,.26)*l,in1);}
void main(){vec2 p=vec2(n.x*uAr,n.y);vec3 c=vec3(0.);
 if(uRed>0.){float d=length(p-vec2(uX,.05)),f=fb(p*1.3+vec2(uT*.03,-uT*.06));vec3 r=mix(vec3(.38,.022,.035),vec3(.13,.008,.028),smoothstep(.1,1.75,d));r+=vec3(.20,.04,.01)*exp(-d*d*1.9)*(.8+.2*sin(uT*.9));r*=.78+.44*f;
  float a=atan(p.y-.05,p.x-uX);r+=vec3(.30,.09,.03)*pow(.5+.5*sin(a*14.+uT*.12),6.)*smoothstep(.2,.9,d)*smoothstep(2.1,.9,d)*.45;
  for(int i=0;i<4;i++){float k=float(i),y=-.70-.115*k+.014*sin(uT*.8+k*1.4);vec4 w=wave(p,y,.20,k*.20+sin(uT*.35+k)*.05);r=mix(r,vec3(.24,.012,.03)*(1.15-.17*k)+w.rgb*(.62-.07*k),w.a);}
  c+=r*uRed;}
 if(uDuo>0.){p.x=n.x*max(uAr,1.35);float f=fb(vec2(p.x*1.1,p.y*2.2+uT*.05)),g=fb(vec2(p.x*1.6-uT*.10,p.y*3.+f*1.6)),h=fb(vec2(p.x*1.6+uT*.10+9.,p.y*3.-f*1.6));
  float s=p.x+(f-.5)*.7,bl=smoothstep(.25-uMeet*.1,-1.6,s),rd=smoothstep(-.25+uMeet*.1,1.6,s),y=p.y*(.9)+.25*sin(p.x*1.4+uT*.25);
  float band=exp(-y*y*1.7);vec3 r=vec3(.010,.014,.050)+vec3(.02,.20,.85)*bl*(.18+band*(.25+1.1*g*g))+vec3(.80,.03,.09)*rd*(.18+band*(.22+1.1*h*h));
  r+=vec3(1.,.62,.28)*uMeet*exp(-s*s*5.)*(.06+band*.30*(.6+.6*f));c+=r*uDuo;}
 gl_FragColor=vec4(c,uA);}`,{u:BU}));back.frustumCulled=false;back.renderOrder=-5;

/* paper lanterns: each one a point with a lantern drawn on it, rising slowly */
const LU={uLa:{value:0},uLs:{value:0},uLx:{value:1},uLh:{value:1400}};const lg=new T.BufferGeometry();{const n=46,p=[],a=[];for(let i=0;i<n;i++){const z=-1500+1700*(i/n)**1.3;const x=(rnd()<.5?-1:1)*(560+rnd()*480)*(1800-z)/1800;p.push(x,rnd()*3000,z);a.push(rnd(),rnd(),rnd())}lg.setAttribute('position',new T.Float32BufferAttribute(p,3));lg.setAttribute('aR',new T.Float32BufferAttribute(a,3))}
const lan=new T.Points(lg,mat(`attribute vec3 aR;uniform float uT,uH,uV,uLa,uLs,uLx,uLh;varying vec4 v;void main(){vec3 p=position;p.x*=uLx;float far=(1800.-p.z)/1800.,H=uLh*far;p.y=mod(p.y+uT*(30.+26.*aR.x)*far*.8,H)-H*.5;p.x+=sin(uT*.35+aR.y*30.)*34.;vec4 m=modelViewMatrix*vec4(p,1.);gl_Position=projectionMatrix*m;gl_PointSize=(150.+50.*aR.z)*uH/uV*1800./-m.z;v=vec4(.82+.18*sin(uT*3.+aR.x*30.),sin(uT*.6+aR.y*20.)*.10,uLa*mix(.45,1.,smoothstep(2600.,1700.,-m.z)),uLs);}`,
`varying vec4 v;void main(){vec2 p=(gl_PointCoord-.5)*2.;p=vec2(p.x*cos(v.y)-p.y*sin(v.y),p.x*sin(v.y)+p.y*cos(v.y));vec3 c=vec3(0.);float a=0.;
 vec2 b=p-vec2(0.,-.12);float r=v.w>.5?0.:length(b*vec2(1.75,2.3)),body=smoothstep(1.,.94,r);
 if(v.w>.5){float w=mix(.40,.30,smoothstep(-.6,.35,b.y))*(b.y<-.38?sqrt(max(0.,1.-pow((-.38-b.y)/.22,2.))):1.);body=smoothstep(w+.02,w,abs(b.x))*step(b.y,.40)*step(-.60,b.y);c=mix(vec3(1.,.40,.10),vec3(1.,.86,.48),smoothstep(-.5,.42,b.y))*(1.-.35*abs(b.x)/.4)*v.x;a=body;}
 else{float rib=abs(b.x)*1.75/sqrt(max(.02,1.-pow(b.y*2.3,2.)));c=mix(vec3(1.,.36,.12),vec3(.62,.02,.03),smoothstep(0.,1.,r))*v.x*1.05;c*=.80+.20*smoothstep(.10,.22,abs(fract(rib*3.)-.5));a=body;
  float cap=step(abs(b.x),.21)*step(abs(abs(b.y)-.42),.045);c=mix(c,vec3(1.,.74,.30),cap);a=max(a,cap);float st=step(abs(b.x),.012)*step(-.80,b.y)*step(b.y,-.44)+step(abs(b.x),.055-.02*sin(p.x*90.))*step(.46,b.y)*step(b.y,.90)*.9;c=mix(c,vec3(1.,.55,.20),step(.01,st)*(1.-a));a=max(a,min(1.,st));}
 float gl=exp(-dot(b,b)*5.)*.30;c=mix(vec3(1.,.36,.10),c,a);gl_FragColor=vec4(c,max(a,gl)*v.z);}`,{u:LU}));lan.frustumCulled=false;lan.renderOrder=-4;

const S=new T.Scene();S.add(back,lan,pts);let la=null,lb=null;
const put=(k,a)=>{A[k].array.set(a);A[k].needsUpdate=true};
return{shape,BU,LU,U,
 /* the part of the space that is seen: w x h sheet units. An upright screen sees a narrow, high part, so the embers and lanterns keep to it. Call it before shape() */
 view(w,h){const up=h>w;cam.aspect=w/h;cam.fov=2*Math.atan(h/3600)*180/Math.PI;cam.updateProjectionMatrix();U.uV.value=h;BU.uAr.value=w/h;[EM[0],EM[1]]=up?[1300,2300]:[2300,1200];U.uEy.value=EM[1];LU.uLx.value=up?.52:1;LU.uLh.value=up?2500:1400},
 /* a: picture we come from, b: picture we go to, m: how far (0 to 1) */
 set(a,b,m,{burst=0,sa=0,sb=0,sway=0,dim=1}={}){if(a!==la){put('position',a.p);put('aCa',a.q);la=a}if(b!==lb){put('aB',b.p);put('aCb',b.q);lb=b}
  U.uM.value=m;U.uB.value=burst;U.uSp.value.set(sa,sb);U.uWa.value=sway;U.uDim.value=dim;U.uSz.value.set(a.size,b.size);U.uTop.value.set(a.o.top?1:0,b.o.top?1:0);
  const c=s=>[(s.o.cx??960)-960,540-(s.o.cy??540)];U.uCa.value.set(...c(a));U.uCb.value.set(...c(b))},
 draw(R,t){U.uT.value=t;U.uH.value=R.domElement.height;back.visible=BU.uA.value>.001;lan.visible=LU.uLa.value>.001;R.autoClear=false;R.render(S,cam);R.autoClear=true}}}
