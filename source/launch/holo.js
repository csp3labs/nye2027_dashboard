/* ============ HOLOGRAMS ============ real streets and buildings (metres, y up, north = -z), drawn with three.js */
function makeHolo(canvas,glow,DATA,LIT={},WHO=[]){
const T=THREE,BG=[.010,.028,.078],R=new T.WebGLRenderer({canvas,antialias:true,preserveDrawingBuffer:true});R.setClearColor(new T.Color().setRGB(...BG,'srgb-linear'),1);R.outputColorSpace='srgb-linear';
const cam=new T.PerspectiveCamera(30,16/9,5,16000),gc=glow.getContext('2d');
let sd=7;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647,V=(a,n)=>new T.Float32BufferAttribute(a,n);
const shared={uT:{value:0},uPx:{value:1},uHz:{value:0},uAs:{value:1.78},uFl:{value:0}};
const HEAD=`precision highp float;const vec3 BG=vec3(${BG.map(v=>v.toFixed(4))});const vec3 HZ=vec3(.125,.120,.330);uniform float uT,uUp,uR,uHz,uAs,uFl;vec3 air(vec3 c,vec3 q,float a){return mix(c,HZ,1.-exp(-max(0.,distance(q,cameraPosition)-1150.)/a));}float hash(vec2 p){return fract(sin(dot(p,vec2(41.3,289.1)))*43758.5);}`;
const mat=(vs,fs,o={})=>new T.ShaderMaterial({vertexShader:'uniform float uT,uUp,uR,uPx;'+vs,fragmentShader:HEAD+fs,uniforms:{uT:shared.uT,uPx:shared.uPx,uHz:shared.uHz,uAs:shared.uAs,uFl:shared.uFl,uUp:{value:1},uR:{value:o.R||600},uMir:{value:o.mir||0}},transparent:!!o.add,blending:o.add?T.AdditiveBlending:T.NormalBlending,depthWrite:!o.add,depthTest:!o.free,side:T.DoubleSide});

/* the night sky: stars and slow ribbons of light above a glowing horizon. It brightens with each firework */
const sky=()=>{const g=new T.BufferGeometry();g.setAttribute('position',V([-1,-1,0,1,-1,0,1,1,0,-1,-1,0,1,1,0,-1,1,0],3));const m=mat('varying vec2 n;void main(){n=position.xy;gl_Position=vec4(position.xy,1.,1.);}',
 `varying vec2 n;void main(){float h=max(0.,n.y-uHz),x=n.x*uAs;vec3 c=vec3(.012,.030,.095)+(HZ-vec3(.012,.030,.095))*exp(-h*2.3)+vec3(.40,.12,.26)*exp(-h*5.)*smoothstep(-.03,.42,h)*(.75+.25*sin(x*1.3+.6));
 float w=sin(x*1.7+uT*.07+sin(x*.8-uT*.05)*1.4)*.16+.62,b=exp(-pow((h-w)*4.2,2.))*(.55+.45*sin(x*5.+uT*.13+sin(x*2.3)*2.)),w2=sin(x*1.1-uT*.05+2.)*.2+.95,b2=exp(-pow((h-w2)*3.4,2.))*(.6+.4*sin(x*3.4-uT*.1));
 c+=vec3(.03,.20,.34)*max(b,0.)*.55+vec3(.16,.08,.36)*max(b2,0.)*.5;
 vec2 g=vec2(x,n.y)*62.,i=floor(g),o=vec2(hash(i+3.1),hash(i+7.7))*.7+.15;float s=step(.90,hash(i))*smoothstep(.16,.0,length(fract(g)-o))*(.35+.65*hash(i+1.3))*(.7+.3*sin(uT*1.6+hash(i+5.)*40.));
 c+=vec3(.75,.9,1.)*s*smoothstep(.08,.6,h);c+=vec3(.26,.20,.34)*uFl*exp(-h*1.7)*(uAs<1.?.75*smoothstep(0.,.55,h):1.);gl_FragColor=vec4(c,1.);}`,{free:1});
 m.depthWrite=false;const q=new T.Mesh(g,m);q.renderOrder=-10;return q};

/* buildings: walls know their own size, so corners, floors and windows are drawn by the shader */
const buildings=(L,rad,star,night)=>{const p=[],w=[],s=[];
 for(const[h,c]of L){const n=c.length/2,id=rnd(),k=star(h,c)?1:0;
  for(let i=0;i<n;i++){const j=(i+1)%n,x=c[2*i],z=-c[2*i+1],X=c[2*j],Z=-c[2*j+1],l=Math.hypot(X-x,Z-z);p.push(x,0,z,X,0,Z,X,h,Z,x,0,z,X,h,Z,x,h,z);w.push(0,0,l,h,l,0,l,h,l,h,l,h,0,0,l,h,l,h,l,h,0,h,l,h);for(let q=0;q<6;q++)s.push(id,k)}
  const pt=[];for(let i=0;i<n;i++)pt.push(new T.Vector2(c[2*i],c[2*i+1]));
  for(const f of T.ShapeUtils.triangulateShape(pt,[]))for(const i of f){p.push(pt[i].x,h,-pt[i].y);w.push(0,h,-1,h);s.push(id,k)}}
 const g=new T.BufferGeometry();g.setAttribute('position',V(p,3));g.setAttribute('aW',V(w,4));g.setAttribute('aS',V(s,2));
 return new T.Mesh(g,mat('attribute vec4 aW;attribute vec2 aS;varying vec4 w;varying vec2 s;varying vec3 q;void main(){w=aW;s=aS;q=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 `varying vec4 w;varying vec2 s;varying vec3 q;void main(){float r=length(q.xz)/uR,top=uUp*${night?'720.':'300.'}*(1.05-.5*r);if(uUp<.999&&q.y>top)discard;
 vec3 line=mix(vec3(.25,.85,1.),vec3(1.,.72,.36),s.y),c;
 if(w.z<0.)c=vec3(.02,.09,.17)+line*.10;
 else{float fu=fwidth(w.x),fv=fwidth(w.y),e=min(w.x,w.z-w.x),lw=max(.5,1.1*fu),lh=max(.5,1.1*fv);
  float edge=1.-smoothstep(lw*.6,lw*1.5,e),roof=1.-smoothstep(lh*.8,lh*1.9,w.w-w.y);
  vec2 cell=vec2(w.x/5.,w.y/4.2),f=fract(cell);float on=step(.60,hash(floor(cell)+s.x*91.)),tw=.75+.25*sin(uT*2.+hash(floor(cell))*40.);
  float win=on*step(.2,f.x)*step(f.x,.8)*step(.28,f.y)*step(f.y,.78)*tw,far=clamp(max(fu/5.,fv/4.2)*1.6,0.,1.);win=mix(win,.13,far);
  vec3 wc=mix(vec3(.35,.80,1.),vec3(1.,.78,.45),step(${night?'.45':'.62'},hash(floor(cell)*1.7+s.x*13.)));
  float up=w.y/max(w.w,1.);c=vec3(.012,.06,.13)*(1.+up)+wc*win*(.55+.35*s.y)${night?'*1.25*mix(.5,1.,smoothstep(0.,110.,w.y));c*=mix(.38,.8,smoothstep(0.,150.,w.y));c+=line*(edge*.28*up+roof*.62)':'+line*(edge*.6*(.35+up)+roof*1.15)'};}
 c+=vec3(.5,.95,1.)*exp(-(top-q.y)*.16)*step(uUp,.999)*1.2;
 gl_FragColor=vec4(air(mix(c,BG,smoothstep(.66,1.,r)),q,2600.),1.);}`,{R:rad}))};

/* streets: flat ribbons; class 4 is where people gather, in amber with light running along it */
const streets=(L,rad,wd,flat)=>{const p=[],a=[];for(const[c,l]of L){let d=rnd()*300;const w=wd[c]/2;for(let i=2;i<l.length;i+=2){const x=l[i-2],z=-l[i-1],X=l[i],Z=-l[i+1],n=Math.hypot(X-x,Z-z)||1,nx=-(Z-z)/n*w,nz=(X-x)/n*w,y=.4+c*.25,ex=(X-x)/n*w*.4,ez=(Z-z)/n*w*.4;
  p.push(x+nx-ex,y,z+nz-ez,x-nx-ex,y,z-nz-ez,X-nx+ex,y,Z-nz+ez,x+nx-ex,y,z+nz-ez,X-nx+ex,y,Z-nz+ez,X+nx+ex,y,Z+nz+ez);a.push(d,1,c,d,-1,c,d+n,-1,c,d,1,c,d+n,-1,c,d+n,1,c);d+=n}}
 const g=new T.BufferGeometry();g.setAttribute('position',V(p,3));g.setAttribute('aD',V(a,3));
 return new T.Mesh(g,mat('attribute vec3 aD;varying vec3 d,q;void main(){d=aD;q=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 `varying vec3 d,q;void main(){float r=length(q.xz)/uR,go=uUp*1.15;if(r>go)discard;float e=1.-smoothstep(.45,1.,abs(d.y)),run=pow(.5+.5*sin(d.x*${flat?'.09':'.045'}-uT*7.),10.);
 vec3 c=d.z>3.5?${flat?'vec3(.25,.8,1.)*1.1':'vec3(1.,.62,.25)*(.55+run*1.3)'}:vec3(.10,.42,.75)*(.28+.24*d.z)+vec3(.4,.8,1.)*run*.35*step(1.5,d.z);
 c+=vec3(.6,.95,1.)*exp(-(go-r)*22.)*step(uUp,.999);gl_FragColor=vec4(c*e*(1.-smoothstep(.62,1.,r)),1.);}`,{R:rad,add:1}))};

/* the round table under each scene, with water for the seaside */
const quad=(s,y)=>{const g=new T.BufferGeometry();g.setAttribute('position',V([-s,y,-s,s,y,-s,s,y,s,-s,y,-s,s,y,s,-s,y,s],3));return g};
const table=(rad,sea,bare)=>new T.Mesh(quad(rad*9.,sea?-3:-1),mat('varying vec3 q;void main(){q=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 `varying vec3 q;void main(){float l=length(q.xz),r=l/uR;vec3 c=vec3(.010,.045,.10);${sea?'float a=sin(q.x*.11+uT*1.4+sin(q.z*.05)*2.)*sin(q.z*.035-uT*.7);c=vec3(.010,.055,.125)+vec3(.10,.42,.62)*pow(max(a,0.),7.)*.5;':''}
 float k=fwidth(l)*1.3; vec3 o=mix(c,${sea?'c*.8':'BG'},smoothstep(.66,1.,r));
 ${sea?'':'vec2 ce=floor(q.xz/26.),fr=fract(q.xz/26.)-.5;float fw=fwidth(q.x)+fwidth(q.z),sm=clamp(fw/16.,0.,1.),dn=.45+.55*sin(q.x*.0021+1.)*sin(q.z*.0027);float pt=step(.70,hash(ce))*(1.-smoothstep(.02+.02*fw,.10+.03*fw,length(fr)));vec3 pc=mix(vec3(.30,.75,1.),vec3(1.,.72,.38),step(.55,hash(ce+9.)));o+=mix(pc*pt*.8,vec3(.10,.13,.20)*.8,sm)*max(dn,.1)*smoothstep(1.16,1.5,r);'}
 float a2=atan(q.z,q.x)+uT*.12;
 ${bare?'':`o+=vec3(.2,.75,1.)*(1.-smoothstep(k,k*2.2,abs(l-uR)))*.8;o+=vec3(1.,.68,.3)*(1.-smoothstep(k*2.,k*3.4,abs(l-uR*1.07)))*step(.72,fract(a2*.9549))*.9;o+=vec3(.2,.7,1.)*step(abs(l-uR*1.16),uR*.014)*step(.62,fract(a2*-19.0986))*.35;`}
 gl_FragColor=vec4(air(o,q,2600.),1.);}`,{R:rad}));
const land=(L,rad)=>{const p=[];for(const c of L){const pt=[];for(let i=0;i<c.length-2;i+=2)pt.push(new T.Vector2(c[i],c[i+1]));for(const f of T.ShapeUtils.triangulateShape(pt,[]))for(const i of f)p.push(pt[i].x,-.5,-pt[i].y)}const g=new T.BufferGeometry();g.setAttribute('position',V(p,3));
 return new T.Mesh(g,mat('varying vec3 q;void main(){q=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}','varying vec3 q;void main(){gl_FragColor=vec4(mix(vec3(.014,.050,.10),BG,smoothstep(.66,1.,length(q.xz)/uR)),1.);}',{R:rad}))};

/* small lights: crowds, trees, the wheel. Each has a colour, a size and a moment in the wave */
const lights=()=>{const p=[],c=[],a=[];return{add(x,y,z,col,size,ph,sp=5){p.push(x,y,z);c.push(...col);a.push(size,ph,sp)},mesh(){const g=new T.BufferGeometry();g.setAttribute('position',V(p,3));g.setAttribute('aC',V(c,3));g.setAttribute('aA',V(a,3));
 return new T.Points(g,mat('attribute vec3 aC,aA;varying vec4 v;void main(){vec4 m=modelViewMatrix*vec4(position,1.);gl_Position=projectionMatrix*m;gl_PointSize=max(1.6,aA.x*uPx/-m.z);float k=.5+.5*sin(aA.y-uT*aA.z);v=vec4(aC,(.25+.95*k*k)*step(length(position.xz)/uR,uUp*1.2));}',
 'varying vec4 v;void main(){float d=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(v.rgb*v.a*pow(max(0.,1.-d),1.6),1.);}',{add:1}))}}};

/* searchlights */
const beams=L=>{const p=[],a=[];for(const[x,z,h,w,ph,k]of L)for(const s of[[0,0],[1,0]]){const dx=s[0]?0:w,dz=s[0]?w:0;p.push(x,0,z,x-dx,h,z-dz,x+dx,h,z+dz);a.push(0,0,ph,k,-1,1,ph,k,1,1,ph,k)}
 const g=new T.BufferGeometry();g.setAttribute('position',V(p,3));g.setAttribute('aB',V(a,4));
 return new T.Mesh(g,mat('attribute vec4 aB;varying vec4 b;void main(){b=aB;vec3 q=position;q.x+=sin(uT*1.3+aB.z)*aB.y*110.;q.z+=cos(uT*1.05+aB.z*2.)*aB.y*70.;gl_Position=projectionMatrix*modelViewMatrix*vec4(q,1.);}',
 'varying vec4 b;void main(){float e=b.y>0.?abs(b.x)/b.y:0.;vec3 c=mix(vec3(.3,.85,1.),vec3(1.,.55,.75),b.w);gl_FragColor=vec4(c*pow(max(0.,1.-e),2.)*pow(1.-b.y,1.4)*.55*min(1.,b.y*12.)*uUp,1.);}',{add:1}))};

/* fireworks: every spark is worked out from its start, so any moment can be drawn. list: [time,x,height,z,size,kind] */
const COL=[[1,.80,.45],[.35,.85,1],[1,.42,.62],[.72,.50,1],[.55,1,.80],[1,.95,.9]];
const works=(L,sc,rad)=>{const o=[],v=[],a=[],c=[];
 for(const[t0,x,y,z,size,kind]of L){const col=COL[rnd()*6|0],col2=COL[rnd()*6|0],k=2.2,N=kind===2?80:kind===1?54:150,life=kind===2?2.6:1.5,tl=rnd()*6.28,ti=.4+rnd()*.5;
  for(let i=0;i<14;i++){o.push(x,0,z);v.push(0,y/.75,0);a.push(t0-.75,.75+i*.03,i*.03,.001);c.push(1*(1-i/14),.75*(1-i/14),.45*(1-i/14))}
  for(let i=0;i<N;i++){let X,Y,Z;if(kind===1){const q=i/N*6.283;X=Math.cos(q);Y=Math.sin(q)*ti;Z=Math.sin(q)*Math.sqrt(1-ti*ti);const n=X*Math.cos(tl)-Y*Math.sin(tl);Y=X*Math.sin(tl)+Y*Math.cos(tl);X=n}else{const u=1-2*(i+.5)/N,q=i*2.39996,r=Math.sqrt(1-u*u);X=Math.cos(q)*r;Y=u;Z=Math.sin(q)*r}
   const s=size*k*(kind===1?1:.86+.2*rnd()),M=kind===2?[1,.72,.32]:i%3?col:col2,tail=kind===2?9:6;
   for(let j=0;j<tail;j++){const f=(1-j/tail)**1.5;o.push(x,y,z);v.push(X*s,Y*s,Z*s);a.push(t0,life*(.8+.2*rnd()),j*(kind===2?.05:.032),k);c.push(M[0]*f,M[1]*f,M[2]*f)}}}
 const g=new T.BufferGeometry();g.setAttribute('position',V(o,3));g.setAttribute('aV',V(v,3));g.setAttribute('aP',V(a,4));g.setAttribute('aC',V(c,3));
 const mk=m=>{const q=new T.Points(g,mat(`attribute vec3 aV,aC;attribute vec4 aP;uniform float uMir;varying vec3 c;void main(){float t=uUp-aP.x-aP.z,k=t/aP.y;vec3 q=position+aV*(1.-exp(-aP.w*t))/aP.w;q.y-=step(.01,aP.w)*${(sc*9).toFixed(1)}*t*t;
  if(uMir>.5){q.x+=sin(q.y*.2+uT*5.)*3.;q.y=-q.y*.9;}vec4 m=modelViewMatrix*vec4(q,1.);gl_Position=projectionMatrix*m;float on=step(0.,t)*step(k,1.);gl_PointSize=max(1.5,${(sc*7).toFixed(1)}*uPx/-m.z)*on;if(on<.5)gl_Position=vec4(9.,9.,9.,1.);
  c=aC*(1.-k*k)*(1.+1.6*exp(-t*9.))*(uMir>.5?.30:1.);}`,'varying vec3 c;void main(){float d=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(c*pow(max(0.,1.-d),1.5)*1.5,1.);}',{add:1,mir:m,free:m}));q.frustumCulled=false;if(!m)q.fires=L.map(f=>f[0]);return q};
 return[mk(0),mk(1)]};

const scene=(rad,items,shot)=>{const s=new T.Scene();for(const i of items)if(i){i.frustumCulled=false;s.add(i)}s.add(sky());const fl=[];for(const i of items)if(i?.fires)fl.push(...i.fires);return{s,rad,shot,items,fl}};
const along=(L,step,f)=>{for(const[c,l]of L)if(c===4)for(let i=2;i<l.length;i+=2){const x=l[i-2],z=-l[i-1],X=l[i],Z=-l[i+1],n=Math.hypot(X-x,Z-z);for(let d=0;d<n;d+=step)f(x+(X-x)*d/n,z+(Z-z)*d/n,(X-x)/n,(Z-z)/n)}};
const crowd=(L,g,lim=1e9)=>along(L,3.2,(x,z,dx,dz)=>{if(Math.hypot(x,z)<lim)for(let i=0;i<2;i++){const o=(rnd()-.5)*26;g.add(x-dz*o,2.5+rnd()*2,z+dx*o,rnd()<.6?[1,.8,.5]:[.6,.9,1],5,rnd()*6.28,3+rnd()*4)}});
const W=[4,5,8,12,18],S={};

/* BGC: 5th Avenue, its screens, and fireworks from two zones */
{const d=DATA.bgc,g=lights();crowd(d.r,g);
 for(const[x,z,w,h]of[[-97,27,60,34],[-150,-60,30,17],[-40,120,30,17]])for(let i=0;i<=30;i++)for(let j=0;j<=16;j++)g.add(x+(i/30-.5)*w*.9,8+j/16*h,z-(i/30-.5)*w*.45,j%8<4?[.5,.85,1]:[1,.55,.8],4.4,i*.5+j*.7,8);
 const f=[];for(let i=0;i<17;i++){const l=i%2;f.push([.45+i*.17,(l?150:-190)+(rnd()-.5)*110,290+rnd()*130,(l?-150:40)+(rnd()-.5)*90,78+rnd()*50,i%5===4?2:i%4===2?1:0])}
 S.bgc=scene(620,[table(620),streets(d.r,620,W),buildings(d.b,620,h=>h>240),g.mesh(),beams([[-97,27,330,26,0,0],[-80,40,330,26,2,1],[-150,-60,300,22,4,0],[40,-40,300,22,1,1]]),works(f,1.35,620)[0]],{y:175,d:[1180,960],el:[22,15],az:[-28,-6]})}

/* Mall of Asia: the bay in front, the wheel, the globe, and fireworks over the water with their reflection */
{const d=DATA.moa,g=lights();crowd(d.r,g);
 const wx=-170,wz=-110,wr=92,wy=102;
 for(let r of[wr,wr*.93])for(let i=0;i<260;i++){const q=i/260*6.283;g.add(wx+Math.sin(q)*r*.35,wy+Math.sin(q+1.5708)*r,wz+Math.sin(q)*r*.94,i%2?[.35,.9,1]:[1,.45,.75],8,q*6,7)}
 for(let s=0;s<16;s++)for(let i=2;i<22;i++){const q=s/16*6.283,r=i/22*wr;g.add(wx+Math.sin(q)*r*.35,wy+Math.cos(q)*r,wz+Math.sin(q)*r*.94,[1,.78,.45],6,i*.45,9)}
 for(const s of[-1,1])for(let i=0;i<24;i++)g.add(wx,wy*(1-i/24),wz+s*i*1.5,[.5,.85,1],6,i*.3,4);
 const gx=315,gz=105,gr=26;for(let i=0;i<13;i++)for(let j=0;j<44;j++){const la=(i/12-.5)*3.1416,lo=j/44*6.283;g.add(gx+Math.cos(la)*Math.cos(lo)*gr,34+Math.sin(la)*gr,gz+Math.cos(la)*Math.sin(lo)*gr,[.4,.8,1],5,lo*2,5)}
 const f=[];for(let i=0;i<17;i++)f.push([.4+i*.17,-380+(rnd()-.5)*160,250+rnd()*110,(rnd()-.5)*520,72+rnd()*42,i%4===3?2:i%5===2?1:0]);const w=works(f,1.25,900);
 S.moa=scene(900,[table(900,1),land(d.l,900),streets(d.r,900,W.map(v=>v*1.3)),buildings(d.b.map(([h,c])=>[h*1.5,c]),900,(h,c)=>c[0]>-90&&c[0]<230&&Math.abs(c[1])<360&&h>21),g.mesh(),beams([[-120,120,330,28,0,1],[-120,20,340,28,2,0],[-110,-260,320,26,4,1]]),w[1],w[0]],{y:125,d:[1220,960],el:[13,8],az:[-112,-84]})}

/* Makati: the garden in the middle of the triangle, its trees of light, and fireworks above the avenue */
{const d=DATA.mkt,g=lights();crowd(d.r,g,420);
 const P=d.g[0]||[],inside=(x,y)=>{let c=false;for(let i=0,j=P.length-2;i<P.length;j=i,i+=2)if((P[i+1]>y)!==(P[j+1]>y)&&x<(P[j]-P[i])*(y-P[i+1])/(P[j+1]-P[i+1])+P[i])c=!c;return c};
 for(let n=0,k=0;n<110&&k<9000;k++){const x=(rnd()-.5)*420,y=(rnd()-.5)*420;if(!inside(x,y))continue;n++;const h=12+rnd()*12;for(let i=0;i<16;i++){const u=i/16,q=i*2.4,r=(1-u)*5.5;g.add(x+Math.cos(q)*r,3+u*h,-y+Math.sin(q)*r,COL[n%5].map(v=>v*v*1.2),5,(x+y)*.035+u*2.5,6)}}
 const f=[];for(let i=0;i<17;i++)f.push([.4+i*.17,(rnd()-.5)*430,310+rnd()*120,(rnd()-.5)*300,76+rnd()*48,i%4===1?2:i%5===3?1:0]);
 S.mkt=scene(600,[table(600),streets(d.r,600,W),buildings(d.b,600,h=>h>=190),g.mesh(),beams([[-20,20,340,24,0,0],[10,-20,340,24,2,1],[-50,-10,330,24,4,0],[30,30,330,24,5,1]]),works(f,1.35,600)[0]],{y:165,d:[1150,900],el:[27,18],az:[196,222]})}

/* the people expected at each place: one light for every 100, running in from all sides and packing into a round crowd.
   WHO: for each place {people, at: second they start to come}. The clock is who, in seconds; below zero there is nobody */
const people=L=>{const p=[],o=[],a=[];L.forEach(([x,y],i)=>{const w=WHO[i];if(!w)return;const n=Math.round(w.people/100);for(let j=0;j<n;j++){const q=j*2.39996,r=3.3*Math.sqrt(j+.5),l=r+150+rnd()*170,b=q+(rnd()-.5)*.7;p.push(x+Math.cos(q)*r,3,-y+Math.sin(q)*r);o.push(x+Math.cos(b)*l,3,-y+Math.sin(b)*l);a.push(w.at+.9*j/n+rnd()*.25,rnd()*6.28,rnd())}});
 const g=new T.BufferGeometry();g.setAttribute('position',V(p,3));g.setAttribute('aO',V(o,3));g.setAttribute('aA',V(a,3));
 const m=new T.Points(g,mat('attribute vec3 aO,aA;uniform float uWho;varying vec4 v;void main(){float t=uWho-aA.x,k=clamp(t/.9,0.,1.);k=1.-pow(1.-k,3.);vec3 q=mix(aO,position,k);q.y+=k*max(0.,sin(uT*5.+aA.y))*2.5;vec4 m=modelViewMatrix*vec4(q,1.);gl_Position=projectionMatrix*m;gl_PointSize=max(1.8,7.5*uPx/-m.z);v=vec4(mix(vec3(1.,.70,.32),vec3(1.,.93,.78),step(.6,aA.z)),step(0.,t)*step(0.,uWho)*(.75+.35*sin(uT*4.+aA.y)));}',
 'varying vec4 v;void main(){float d=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(v.rgb*v.a*pow(max(0.,1.-d),1.2),1.);}',{add:1,free:1}));m.material.uniforms.uWho={value:-1};return m};

/* the city map with the three places */
{const d=DATA.all,g=lights(),b=[];d.p.forEach(([x,y],i)=>{b.push([x,-y,210,9,i*2,0]);for(let r=1;r<4;r++)for(let j=0;j<70;j++){const q=j/70*6.283;g.add(x+Math.cos(q)*r*13,2,-y+Math.sin(q)*r*13,[1,.75,.4],4.5,r*1.7,5)}});
 const f=[];for(let i=0;i<46;i++)f.push([.1+i*.17+(i>5?.1:0),(rnd()-.5)*1150,250+rnd()*170,(rnd()-.5)*360-60,60+rnd()*58,i%5===3?2:i%4===2?1:0]);
 S.all=scene(560,[table(560),streets(d.r,560,[0,2.2,3,4.2,4.5],1),g.mesh(),people(d.p),beams(b),works(f,1.1,560)[0]],{y:0,d:[1500,1330],el:[40,46],az:[-14,8]})}

/* the skyline for the opening screen and the Event Support page: Ayala Avenue's towers from low down, with the city carrying on behind.
   Bursts at 100 and later are the quiet loop for the opening screen, the ones from 0 are the finale */
{const d=DATA.mkt,g=lights(),more=[];crowd(d.r,g);
 for(let i=0;i<520;i++){const q=rnd()*6.283,l=640+rnd()*1500,x=Math.cos(q)*l,y=Math.sin(q)*l,w=13+rnd()*17,b=11+rnd()*15,h=28+rnd()**2.4*230*(1.25-l/2600);more.push([h,[x-w,y-b,x+w,y-b,x+w,y+b,x-w,y+b]])}
 const f=[];for(let i=0;i<9;i++){const l=i%2?1:-1;f.push([100.9+i*1.55,l*(400+rnd()*300),300+rnd()*90,-250-rnd()*250,70+rnd()*46,i%4===2?2:i%5===3?1:0])}
 for(let i=0;i<84;i++)f.push([.1+i*.165,(rnd()-.5)*1500,330+rnd()*230,-120-rnd()*420,82+rnd()*62,i%5===3?2:i%4===2?1:0]);
 S.city=scene(2300,[table(2300,0,1),streets(d.r,2300,W),buildings(d.b.map(([h,c])=>[h*1.25,c]),2300,h=>h>=235,1),buildings(more,2300,h=>h>200,1),g.mesh(),beams([[-420,-200,620,34,0,0],[-300,-320,620,34,2,1],[330,-300,620,34,1,0],[450,-180,620,34,4,1],[-60,-420,620,34,5,0]]),works(f,1.5,2300)[0]],{y:120,d:[1150,1060],el:[5,7],az:[-9,9]})}

/* Luzon, in kilometres from Metro Manila: every city and province a slab of light that rises when its territory is activated.
   LIT: name -> {at: second it lights up, col: [r,g,b], no: its territory}; '+' is the rest of the country, the nearest islands first. A place that is not in the list stays dark.
   A territory is one area: no lines are drawn between places of the same one. The scene's clock is boom, in seconds */
const geo=(lon,lat)=>[(lon-121.03)*107.53,(lat-14.56)*110.57];
if(DATA.luz){const p=[],a=[],lp=[],ln=[],la=[],own={},R6=v=>Math.round(v*20);
 const key=(r,i)=>{const A=R6(r[i])+','+R6(r[i+1]),B=R6(r[i+2])+','+R6(r[i+3]);return A<B?A+B:B+A};
 for(const[n,R]of Object.entries(DATA.luz))for(const r of R)for(let i=0;i<r.length-2;i+=2)(own[key(r,i)]??=[]).push(LIT[n]?.no??0);
 for(const[n,R]of Object.entries(DATA.luz)){const L=n[0]==='+'?LIT['+']:LIT[n],c=L?[...L.col,L.at+(n[0]==='+'?Math.hypot(R[0][0],R[0][1])/1500:0)]:[.2,.5,.7,1e6];
  for(const r of R){const pt=[];for(let i=0;i<r.length-2;i+=2)pt.push(new T.Vector2(r[i],r[i+1]));
   for(const f of T.ShapeUtils.triangulateShape(pt,[]))for(const i of f){p.push(pt[i].x,1,-pt[i].y);a.push(...c)}
   for(let i=0;i<r.length-2;i+=2){const x=r[i],z=-r[i+1],X=r[i+2],Z=-r[i+3],o=own[key(r,i)],inner=o.length>1&&o.every(v=>v===o[0]);
    if(inner)continue;{p.push(x,0,z,X,0,Z,X,1,Z,x,0,z,X,1,Z,x,1,z);for(let k=0;k<6;k++)a.push(...c)}
    const l=Math.hypot(X-x,Z-z)||1,nx=-(Z-z)/l,nz=(X-x)/l;for(const[e,s]of[[0,1],[0,-1],[1,-1],[0,1],[1,-1],[1,1]]){lp.push(e?X:x,1,e?Z:z);ln.push(nx*s,nz*s,s,inner?0:1);la.push(...c)}}}}
 const G=(p,a)=>{const g=new T.BufferGeometry();g.setAttribute('position',V(p,3));g.setAttribute('aP',V(a,4));return g};
 /* the slabs' height and the lines' width follow the camera's distance, so they look the same near and far */
 const UP='attribute vec4 aP;varying vec4 v;varying vec3 q;varying float D;uniform float uIn;vec3 rise(){D=length(cameraPosition);float t=uUp-aP.w,k=1.-exp(-max(t,0.)*5.);k*=1.+.35*exp(-max(t,0.)*3.)*sin(max(t,0.)*9.);v=vec4(aP.rgb,t);vec3 o=position;q=position;o.y*=D*(.0015+.014*k);return o;}';
 const top=G(p,a),slab=new T.Mesh(top,mat(UP+'void main(){gl_Position=projectionMatrix*modelViewMatrix*vec4(rise(),1.);}',
 `varying vec4 v;varying vec3 q;varying float D;uniform float uIn,uAll;void main(){float go=uIn*1500.,r=length(q.xz);if(r>go)discard;float s=D/95.;vec2 f=fract(q.xz/s)-.5;float dt=1.-smoothstep(.17,.35,length(f)),on=smoothstep(0.,.35,v.a);
 vec3 dark=vec3(.012,.055,.125)+vec3(.05,.20,.34)*dt*.55,lit=v.rgb*(.20+.30*dt+.07*sin(uT*2.2-r*22./D))+vec3(.01,.03,.07);
 vec3 c=mix(dark,lit,on)+(v.rgb*.7+.3)*exp(-max(v.a,0.)*4.)*step(0.,v.a)*.9;if(q.y<.999)c=mix(vec3(.02,.10,.18),v.rgb*(.12+.75*q.y),on);
 /* at the end a wave of gold runs out from Metro Manila and lights everything together */
 if(uAll>0.&&v.a>uAll){float w=uAll*1300.-r,g=smoothstep(0.,60.,w);vec3 au=vec3(1.,.70,.26)*(.62+.34*dt+.10*sin(uT*3.-r*.02));if(q.y<.999)au*=.35+.6*q.y;c=mix(c,au,g*.92)+vec3(1.,.9,.7)*exp(-abs(w-30.)/45.)*.8;}
 c+=vec3(.4,.8,1.)*exp(-(go-r)*20./D)*step(uIn,.999);gl_FragColor=vec4(c,1.);}`));
 const lg=G(lp,la);lg.setAttribute('aN',V(ln,4));
 const line=new T.Mesh(lg,mat('attribute vec4 aN;varying vec2 e;'+UP+'void main(){vec3 o=rise();float w=D*(aN.w>.5?.0017:.0009);o.xz+=aN.xy*w;o.y+=D*.0004;e=aN.zw;gl_Position=projectionMatrix*modelViewMatrix*vec4(o,1.);}',
 'varying vec2 e;varying vec4 v;varying vec3 q;varying float D;uniform float uIn,uAll;void main(){if(length(q.xz)>uIn*1500.)discard;float on=smoothstep(0.,.35,v.a),k=1.-smoothstep(.35,1.,abs(e.x)),n=e.y>.5?1.:.42*mix(1.,.0,smoothstep(300.,700.,D)*step(length(q.xz),52.));vec3 c=mix(vec3(.10,.42,.62),v.rgb*.75+.25,on);if(uAll>0.&&v.a>uAll)c=mix(c,vec3(1.,.93,.78),smoothstep(0.,60.,uAll*1300.-length(q.xz)));gl_FragColor=vec4(c*k*n,1.);}',{add:1}));
 for(const m of[slab,line])Object.assign(m.material.uniforms,{uIn:{value:1},uAll:{value:0}});
 S.luz=scene(900,[table(900,1,1),slab,line],{y:0,d:[1440,1440],el:[60,64],az:[-6,4]})}

const v3=new T.Vector3(),box=canvas.parentNode;let q=1,slow=0;
const size=()=>{const w=Math.min(1920,box.clientWidth*Math.min(2,devicePixelRatio||1))*q;cam.aspect=box.clientWidth/box.clientHeight;R.setSize(w,w/cam.aspect,false);shared.uPx.value=R.domElement.height/(2*Math.tan(cam.fov*Math.PI/360));glow.width=320;glow.height=Math.round(320/cam.aspect)};size();addEventListener('resize',size);
const mix=(a,b,k)=>a+(b-a)*k;
return{
 /* name of the scene, seconds, up = how much of it is built (0 to 1), k = how far the camera has moved (0 to 1), boom = fireworks clock,
    at = where its middle goes on the sheet, u = screen pixels per sheet pixel, sheet = the sheet's size, far = distance, tilt = degrees added to the camera's height,
    all = seconds since the whole of Luzon was lit, on = the point the camera looks at (metres, north is minus), who = clock of the crowds */
 draw(name,t,{up=1,k=0,boom=-1,at=[960,540],u=1,sheet=[1920,1080],px=0,py=0,far=1,tilt=0,all=0,on=[0,0],who=-1}={}){const c=S[name],s=c.shot;shared.uT.value=t;
  c.items.forEach(m=>{if(!m)return;const u=m.material.uniforms;u.uUp.value=m.geometry.attributes.aP?boom:up;u.uR.value=c.rad;if(u.uWho)u.uWho.value=who;if(u.uIn){u.uIn.value=up;u.uAll.value=all}});
  const e=(mix(...s.el,k)+tilt+py*5)*Math.PI/180,a=(mix(...s.az,k)+px*9)*Math.PI/180,d=mix(...s.d,k)*far*box.clientHeight/(1080*u);
  cam.position.set(on[0]+Math.sin(a)*Math.cos(e)*d,s.y+Math.sin(e)*d,on[1]+Math.cos(a)*Math.cos(e)*d);cam.lookAt(on[0],s.y,on[1]);cam.setViewOffset(box.clientWidth,box.clientHeight,-(at[0]-sheet[0]/2)*u,-(at[1]-sheet[1]/2)*u,box.clientWidth,box.clientHeight);cam.updateMatrixWorld();
  shared.uAs.value=cam.aspect;v3.set(cam.position.x-Math.sin(a)*1e6,cam.position.y,cam.position.z-Math.cos(a)*1e6).project(cam);shared.uHz.value=v3.y;
  let fl=0;if(boom>=0&&c.fl)for(const b of c.fl){const t=boom-b;if(t>0)fl+=Math.exp(-t*4.5)}shared.uFl.value=Math.min(1,fl*.55);
  R.render(c.s,cam);gc.drawImage(canvas,0,0,glow.width,glow.height)},
 /* where a place is on the city map, for draw's on */
 place(i){const[x,y]=DATA.all.p[i];return[x,-y]},
 /* where a place on the city map is on the screen, in % */
 spot(i){const[x,y]=DATA.all.p[i];v3.set(x,0,-y).project(cam);return[(v3.x+1)*50,(1-v3.y)*50]},
 /* the same for a longitude and latitude on the Luzon map */
 geo(lon,lat){const[x,y]=geo(lon,lat);v3.set(x,cam.position.length()*.0155,-y).project(cam);return[(v3.x+1)*50,(1-v3.y)*50]},
 /* a slow computer gets a smaller picture, not a slower show */
 pace(ms){slow=ms>45?slow+1:Math.max(0,slow-1);if(slow>25&&q>.5){q-=.25;slow=0;size()}},
 stop(){R.dispose();R.forceContextLoss()}}}
