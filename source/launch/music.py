# the launch page's own music and sound effects, made from scratch here (no samples), so it is free to use anywhere.
# python3 music.py <folder>  -> press.mp3, rise.mp3, load.mp3, count.mp3.  needs: numpy, scipy, ffmpeg
# 120 beats a minute. The cue times are the page's own (SETTINGS in launch.src.html); change them here when they change there.
import sys,subprocess,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100;rng=np.random.default_rng(27);out=sys.argv[1]
FIRST,EACH,SUM,REST,PAN,LUZON,COUNTRY,HOLD,OPEN=.7,5,3.8,1.7,1.1,3.4,5,13,3
GLIDE,TURN,STAY=1.2,3,5.8                                  # the solutions step; all three 0 when SOLUTIONS is false in the page. Together 16 s, two rounds of the chords
CITY=FIRST+3*EACH;ASK=CITY+SUM;WIDE=ASK+GLIDE+3*TURN+STAY;TER=[];x=WIDE+.9
for zoom in(0,0,1,1,1):x+=PAN*zoom;TER.append(x);x+=REST          # Territories 4, 3, 2, 1, 5
FULL=x;PHIL=FULL+LUZON;LOAD=PHIL+PAN+COUNTRY
n_=lambda s:int(round(s*SR));tt=lambda d:np.arange(n_(d))/SR;hz=lambda m:440*2**((m-69)/12)
def filt(x,f,kind='low',o=2):return sosfilt(butter(o,f,kind,fs=SR,output='sos'),x,axis=-1)
def noise(d):return rng.uniform(-1,1,n_(d))
def saw(f,t,ph=0):
    p=(f*t+ph)%1;d=f/SR;y=2*p-1;a=p<d;y[a]-=2*(p[a]/d)-(p[a]/d)**2-1;b=p>1-d;q=(p[b]-1)/d;y[b]-=q*q+2*q+1;return y
def adsr(d,a,r,s=1,dec=.1):
    t=tt(d);return np.clip(t/a,0,1)*(s+(1-s)*np.exp(-t/dec))*np.clip((d-t)/r,0,1)
def pan(x,p):return np.stack([x*np.cos((p+1)*np.pi/4),x*np.sin((p+1)*np.pi/4)])
class Mix:
    def __init__(s,d):s.d=d;s.b={k:np.zeros((2,n_(d))) for k in('drum','bass','pad','arp','lead','fx','send')}
    def add(s,bus,at,x,g=1,p=0,send=0):
        x=pan(x,p) if x.ndim==1 else x;i=n_(at)
        if i<0:x=x[:,-i:];i=0
        e=min(x.shape[1],s.b[bus].shape[1]-i)
        if e<=0:return
        s.b[bus][:,i:i+e]+=x[:,:e]*g
        if send:s.b['send'][:,i:i+e]+=x[:,:e]*g*send
# ---- instruments
def kick(g=1):t=tt(.42);f=46+130*np.exp(-t*34);return (np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*7.5)+.5*filt(noise(.42),3000,'high')*np.exp(-t*320))*np.clip((.42-t)/.05,0,1)
def clap():
    t=tt(.35);e=sum(np.exp(-np.clip(t-k,0,None)*(140 if k<.03 else 17))*(t>=k) for k in(0,.012,.024,.034));return filt(filt(noise(.35),900,'high'),7500)*e*.5
def hat(d=.05):t=tt(max(.08,d*3));return filt(noise(max(.08,d*3)),8000,'high')*np.exp(-t/d)
def snare():t=tt(.2);return filt(noise(.2),1500,'high')*np.exp(-t*22)*.7+np.sin(2*np.pi*190*t)*np.exp(-t*30)*.6
def tom(f):t=tt(.6);return np.sin(2*np.pi*np.cumsum(f*(1+.8*np.exp(-t*22)))/SR)*np.exp(-t*6)
def crash(d=3):t=tt(d);return np.stack([filt(noise(d),4500,'high')*np.exp(-t*1.7) for _ in 'lr'])*np.clip(t/.003,0,1)
def supersaw(m,d,a=.02,r=.12,spread=.13,v=5):
    t=tt(d);y=np.zeros((2,len(t)));e=adsr(d,a,r)
    for i in range(v):
        c=(i-(v-1)/2)/((v-1)/2);y+=pan(saw(hz(m+c*spread),t,rng.random()),c*.8)
    return y*e/v**.5
def pluck(m,d=.28):t=tt(d);y=saw(hz(m),t)+.5*saw(hz(m+12)*1.003,t);return filt(y,min(9000,hz(m)*7))*np.exp(-t*13)*np.clip((d-t)/.02,0,1)
def bassn(m,d):t=tt(d);y=filt(saw(hz(m),t)+saw(hz(m)*1.006,t,.4),900,o=2)*.55+np.sin(2*np.pi*hz(m)*t)*.8;return y*adsr(d,.004,.03,.7,.12)
def bell(m,d=1.6,g=1):t=tt(d);f=hz(m);return (np.sin(2*np.pi*f*t+1.6*np.exp(-t*7)*np.sin(2*np.pi*f*2.76*t))*np.exp(-t*3.4)+.35*np.sin(2*np.pi*f*2*t)*np.exp(-t*6))*np.clip((d-t)/.1,0,1)
def boom(d=2.6,f0=36):t=tt(d);return np.tanh(2.2*np.sin(2*np.pi*np.cumsum(f0+85*np.exp(-t*9))/SR)*np.exp(-t*1.9))*.8+filt(noise(d),700)*np.exp(-t*7)*.9
def sweep(d,lo,hi,up=True,shape=2.2):
    """a whoosh or riser: noise whose tone slides"""
    t=tt(d);k=t/d;c=[lo*(hi/lo)**(i/7) for i in range(8)];w=(k if up else 1-k)*7;y=np.zeros((2,len(t)))
    for i,f in enumerate(c):
        g=np.clip(1-abs(w-i),0,1)
        y+=np.stack([filt(noise(d),[f*.7,min(f*1.4,19000)],'band') for _ in 'lr'])*g
    e=k**shape*np.clip((1-k)/.02,0,1) if up else np.clip(k/.03,0,1)*(1-k)**1.6
    return y*e*1.6
def whoosh(d=1.2):t=tt(d);k=t/d;y=sweep(d,250,5000,True,0)*np.sin(np.pi*k**1.4)**2;pn=(k*2-1)*.7;return y*np.stack([1-np.clip(pn,0,1),1+np.clip(pn,-1,0)])*1.2
def tick(f=2400):t=tt(.07);return np.sin(2*np.pi*f*t)*np.exp(-t*90)
def lock():
    y=np.zeros(n_(.5));
    for k,f in((0,1200),(.06,1800),(.13,2700)):q=tick(f);y[n_(k):n_(k)+len(q)]+=q
    return y
def power(d=.9,lo=90,hi=700):t=tt(d);k=t/d;f=lo*(hi/lo)**(k**.7);return filt(np.tanh(3*np.sin(2*np.pi*np.cumsum(f)/SR)),2600)*np.sin(np.pi*k)**.8*.6
def firework(far=.5):
    d=2.4;t=tt(d);y=filt(noise(d),260)*np.exp(-t*5)*3.2+np.sin(2*np.pi*np.cumsum(38+60*np.exp(-t*14))/SR)*np.exp(-t*6)*.7
    c=np.zeros(len(t))
    for _ in range(70):
        i=n_(.22+rng.gamma(2,.28));q=filt(noise(.03),2500,'high')*np.exp(-tt(.03)*170)
        if i+len(q)<len(c):c[i:i+len(q)]+=q*rng.uniform(.2,1)
    return y*.8+c*.7*(1-far)
def swirl(d):  # many small lights running in
    y=np.zeros((2,n_(d)))
    for i in range(int(d*34)):
        k=i/(d*34);m=rng.choice([74,77,81,84,86,89,93]);q=pan(np.sin(2*np.pi*hz(m)*tt(.12))*np.exp(-tt(.12)*42),rng.uniform(-.9,.9));j=n_(k*d);e=min(q.shape[1],y.shape[1]-j);y[:,j:j+e]+=q[:,:e]*(.3+.7*k)
    return y
ir=np.stack([filt(noise(2.8),6500)*np.exp(-tt(2.8)*2.3) for _ in 'lr'])*np.clip(tt(2.8)/.012,0,1);ir=filt(ir,180,'high');ir/=np.sqrt((ir**2).sum(1,keepdims=True))
def finish(m,kicks,name,fade=None,gain=1):
    N=m.b['drum'].shape[1];t=np.arange(N)/SR;duck=np.ones(N)
    for k in kicks:i=n_(k);e=min(N-i,n_(.3));duck[i:i+e]=np.minimum(duck[i:i+e],.28+.72*(tt(.3)[:e]/.3)**.8)
    m.b['pad']*=duck;m.b['bass']*=duck;m.b['arp']*=.45+.55*duck;m.b['lead']*=.6+.4*duck
    d=n_(.375);A=m.b['arp'];ec=np.zeros_like(A)
    for i in(1,2,3):ec[:,d*i:]+=A[::(-1)**i,:-d*i]*.42**i
    m.b['arp']=A+ec;s=m.b['send']+.25*m.b['arp']+.35*m.b['lead']+.22*m.b['pad']
    wet=np.stack([fftconvolve(s[i],ir[i])[:N] for i in(0,1)])
    y=sum(v for k,v in m.b.items() if k!='send')+wet*.55;y=filt(y,28,'high')
    y=np.tanh(y*gain*.8)/np.tanh(1.25)
    if fade:y*=np.clip((m.d-t)/fade,0,1)**1.5
    y=np.clip(y*.93,-.98,.98);subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','libmp3lame','-b:a','160k',f'{out}/{name}.mp3'],input=y.T.astype('<f4').tobytes(),check=True);return y
B=.5;CH=[(38,(62,65,69,74)),(34,(58,62,65,70)),(41,(60,65,69,72)),(36,(60,64,67,72))]      # Dm, B flat, F, C
ARP=[0,1,2,3,2,1,3,2,0,2,1,3,2,3,1,2]
def groove(m,t0,beats,kicks,lv):
    """lv(beat) -> how much is playing, 0 to 5"""
    for b in range(beats):
        L=lv(b);t=t0+b*B;root,notes=CH[(b//4)%4]
        if L<=0:continue
        m.add('drum',t,kick(),.95);kicks.append(t)
        m.add('drum',t+B/2,hat(.07 if L>=2 else .03),.20+.03*L,.15)
        if L>=2:
            for q in(1,3):m.add('drum',t+q*B/4,hat(.022),.13,-.3)
        if L>=2 and b%2:m.add('drum',t,clap(),.62,0,.18)
        for q in(1,2,3):m.add('bass',t+q*B/4,bassn(root+(12 if q==2 and L>=3 else 0),.115),.50)
        for q in range(4):
            m.add('arp',t+q*B/4,pluck(notes[ARP[(b*4+q)%16]]+(12 if L>=3 and (b*4+q)%8>4 else 0)),.13+.022*L,(-.5,.5)[q%2])
        if b%4==0 and L>=2:
            for nn in notes[:3]:m.add('pad',t,filt(supersaw(nn,4*B+.05),1200+1500*(L-2)),.12+.02*L)
        if L>=4 and b%8==7:
            for q in range(4):m.add('drum',t+q*B/4,snare(),.3+.1*q)
TUNE=[(0,74,1.5),(1.5,77,.5),(2,81,1.5),(3.5,79,.5),(4,77,1.5),(5.5,74,.5),(6,77,2),(8,79,1.5),(9.5,81,.5),(10,84,1.5),(11.5,81,.5),(12,79,3),(15,76,1)]
def tune(m,t0,a,b_,g):
    """the melody, always in step with the chords counted from t0, heard from a to b_"""
    for r in range(8):
        for b,nn,l in TUNE:
            t=t0+(b+16*r)*B
            if a-.01<=t<b_-.01:m.add('lead',t,filt(supersaw(nn,l*B+.04,.01,.08,.09),6500),g)
def impact(m,t,g=1):m.add('fx',t,boom(),.9*g,0,.25);m.add('fx',t,crash(),.30*g,0,.2)
def riser(m,t,d,g=.5):m.add('fx',t-d,sweep(d,300,9000),g,0,.2)

# ---- 0. press: the button
m=Mix(2.4);m.add('fx',0,boom(1.6,42),.8,0,.3);m.add('fx',.02,lock(),.3,0,.3);m.add('fx',.05,power(.9,80,900),.4,0,.4);finish(m,[],'press',.8)

# ---- 1. rise: from the film's last picture to the loading. 4.6 s
R=4.6;m=Mix(R+2);k=[]
m.add('fx',.1,whoosh(1.3),.5,0,.3);m.add('fx',.5,power(3.6,55,440),.34,0,.3);riser(m,R,3.4,.65)
for i in range(1,8):m.add('drum',R-i*B,tom(75 if i%2 else 95),.75-.06*i,(.3,-.3)[i%2],.2)
for i in range(8):m.add('drum',R-B+i*B/8,snare(),.12+.035*i)
for nn in(50,57,62):m.add('pad',.4,filt(supersaw(nn,R-.4,2.6,.1),1500),.16)
finish(m,k,'rise',.8)

# ---- 2. load. The beat drops when the first place begins. Runs on for a while in case the dashboard is slow to load
m=Mix(LOAD+11);k=[];t0=FIRST
def lv(b):
    t=b*B+t0
    if t>=LOAD:return 2
    if WIDE-1<=t<TER[0]:return 0                          # the breath before the territories
    return 1 if t<FIRST+EACH-.1 else 2 if t<FIRST+2*EACH-.1 else 3 if t<WIDE else 4 if t<FULL-.2 else 5
m.add('fx',0,whoosh(1.0),.5,0,.3);impact(m,FIRST,.9);groove(m,t0,int((LOAD+10-t0)/B),k,lv)
for i in range(3):
    t=FIRST+i*EACH
    if i:m.add('fx',t-.15,whoosh(1.3),.55,0,.3)
    m.add('fx',t+.85,lock(),.30,.35,.3);m.add('fx',t+.95,swirl(1.7),.17,0,.4);m.add('fx',t+2.65,bell(86,1.8),.22,.2,.5);m.add('fx',t+2.65,bell(93,1.8),.13,-.2,.5);m.add('fx',t+2.65,boom(1.2,48),.4)
m.add('fx',CITY-.15,whoosh(1.3),.5,0,.3)
for j,nn in enumerate((81,86,89)):m.add('fx',CITY+.95+j*.12,bell(nn),.2,(j-1)*.4,.5)
if TURN:                                                  # a close-up opens, then its solutions land one after another
    m.add('fx',ASK-.1,whoosh(1.5),.5,0,.3)
    for i in range(3):
        t=ASK+GLIDE+i*TURN;p=(.4,-.4,0)[i];m.add('fx',t-.1,whoosh(1.0),.5,p,.3);m.add('fx',t,boom(1.3,46),.5,0,.2);m.add('fx',t,power(.7,120,900),.22,p,.4);m.add('fx',t+.7,lock(),.24,p,.3)
        for j in range((12,6,5)[i]):m.add('fx',t+.8+j*1.2/(12,6,5)[i],tick(1500+60*j),.3,p,.25)
        m.add('fx',t+2.1,bell((81,86,89)[i],1.6),.2,p,.5)
    tune(m,t0,ASK+GLIDE+3*TURN,WIDE-1,.12)
riser(m,TER[0],1.9,.6);m.add('fx',WIDE-.4,whoosh(1.4),.5,0,.3)
for i,t in enumerate(TER):
    m.add('fx',t,boom(1.4,44),.62,0,.2);m.add('fx',t,power(.55,140,900),.24,(-.4,.4)[i%2],.4);m.add('fx',t+.05,bell((74,77,81,84,86)[i]),.24,(.4,-.4)[i%2],.5)
    if i>1:m.add('fx',t-1.15,whoosh(1.2),.42,0,.3)
tune(m,t0,TER[1],FULL-.2,.13)
impact(m,FULL,.8);m.add('fx',FULL,sweep(2.6,400,9000,False),.4,0,.4)
for j,nn in enumerate((74,81,86,93)):m.add('fx',FULL+j*.09,bell(nn,2.2),.2,(j-1.5)*.4,.6)
m.add('fx',PHIL-.1,whoosh(1.7),.6,0,.3);tune(m,t0,FULL-.2,LOAD,.20)
for j,t in enumerate((PHIL+1.0,PHIL+1.15,PHIL+1.3)):m.add('fx',t,bell((81,84,89)[j]),.2,(j-1)*.4,.5)
riser(m,LOAD,3,.5);finish(m,k,'load',2)

# ---- 3. count: ten seconds, the title page, the split, and the music fading over the dashboard
S=(9,);END=10+HOLD+OPEN+5;m=Mix(END);k=[]
impact(m,0,.9)
for i in range(10):                                       # a deep hit and a clear note for every number, rising to the end
    m.add('drum',i,tom(58),.95,0,.15);m.add('drum',i,kick(),.9);k.append(i);m.add('fx',i,bell(74 if i<7 else 86,1.1),.26+.012*i,0,.4);m.add('fx',i,tick(1500),.35)
    root,notes=CH[(i//3)%4]
    for q in range(8):
        if i<9 or q<4:m.add('bass',i+q/8,bassn(root,.11),.34+.02*i);m.add('arp',i+q/8,pluck(notes[ARP[(i*8+q)%16]]+(12 if i>5 else 0)),.13+.012*i,(-.5,.5)[q%2])
    if i>2:m.add('drum',i+.5,kick(),.7);k.append(i+.5)
    if i>5:m.add('drum',i+.5,clap(),.5,0,.2)
for i in(3,6):m.add('fx',i-.3,whoosh(1.1),.55,0,.3)
for i in range(3):
    for j in range(5):m.add('fx',i*3+.5+j*.48+rng.uniform(-.1,.1),firework(.35),.26,rng.uniform(-.8,.8),.35)
for i in range(3):
    for nn in CH[i][1][:3]:m.add('pad',i*3,filt(supersaw(nn,3.05,.3,.1),1300+900*i),.15+.03*i)
for i in range(32):m.add('drum',7.9+i/16,snare(),.06+.011*i)
riser(m,10,5.5,.75)
D=10                                                      # Happy New Year: D major, open and wide
impact(m,D,1.25);m.add('fx',D,sweep(3.2,300,9000,False),.55,0,.5)
MAJ=[(38,(62,66,69,74)),(43,(59,62,67,71)),(35,(59,62,66,71)),(33,(57,61,64,69))]          # D, G, Bm, A
for c in range(7):
    t=D+c*2;root,notes=MAJ[(0,1,2,3,1,3,0)[c]];d=2.05 if c<6 else 1
    for nn in notes:m.add('pad',t,filt(supersaw(nn,d,.5 if c==0 else .03,.15),1500+500*c),.13+.012*c)
    m.add('bass',t,filt(supersaw(root,d,.02,.1),500),.42)
    if c>=2:
        for b in range(4 if c<6 else 2):
            q=t+b*B;m.add('drum',q,kick(),.9);k.append(q);m.add('drum',q+B/2,hat(.08),.26,.15)
            if b%2:m.add('drum',q,clap(),.6,0,.2)
            for z in range(4):m.add('arp',q+z*B/4,pluck(notes[ARP[(b*4+z)%16]]+12),.17,(-.5,.5)[z%2])
HYMN=[(2.5,71,.5),(3,74,.5),(3.5,79,.5),(4,78,2),(6,76,1),(7,81,1),(8,79,1),(9,83,1),(10,81,1.5),(11.5,76,.5),(12,78,1)]
for a,nn,l in HYMN:m.add('lead',D+a,filt(supersaw(nn,l+.05,.02,.1,.09),7000),.24);m.add('fx',D+a,bell(nn+12),.11,0,.5)
for j in range(16):m.add('fx',D+.6+j*.8+rng.uniform(-.2,.2),firework(.5),.24,rng.uniform(-.9,.9),.45)
P=D+HOLD                                                  # the page opens
riser(m,P+.5,2.2,.55);m.add('fx',P+.1,power(1.1,70,900),.35,0,.4);m.add('fx',P+.35,whoosh(2.2),.95,0,.4);impact(m,P+.5,1.05)
for nn in(50,57,62,66,69,74,78):m.add('pad',P,filt(supersaw(nn,END-P,.02,3.5),3200),.12)
m.add('bass',P,filt(supersaw(26,3.5,.02,2.5),400),.5)
for j,nn in enumerate((74,78,81,86,90,93)):m.add('fx',P+1.1+j*.13,bell(nn,2.6),.17,(j-2.5)*.3,.6)
finish(m,k,'count',4)
print('load',LOAD,'cues',[round(t,2) for t in TER],FULL,PHIL)
