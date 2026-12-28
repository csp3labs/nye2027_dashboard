# the music and sound effects of the last minute of the year and the midnight show, made from scratch here (no samples), so it is free to use anywhere.
# The melodies are our own, except Auld Lang Syne (traditional, in the public domain), which plays under the well wishes.
# python3 music.py <folder>  -> show.mp3: 210 seconds, from 11:59:00 PM to 2:30 after midnight.  needs: numpy, scipy, ffmpeg
# 120 beats a minute, in D major; the whole last minute stands on A, which leads home to D at midnight and fits the dashboard's beeps (A and E).
# T below is seconds after midnight, as in SETTINGS in show.src.html: change the times here when they change there.
import sys,subprocess,functools
# the instruments are those of the launch page: everything in its music.py above the first recording
src=open('../launch/music.py').read();MARK='# ---- 0. press';assert src.count(MARK)==1;exec(src[:src.index(MARK)])
PRE,END=60,150;out=sys.argv[1]
WHEEL,HORSE,GOAT,HEAD,DUO,LOGOS,WISHES,FINALE=37,45,51,56,76,82,92,124;CITIES=(16,23,30);LAST=144
BEEPS=(-60,-50,-40,-30,-20,-10)                            # the dashboard beeps here: the music steps back for it
m=Mix(PRE+END);kicks=[]
def add(bus,T,x,g=1,p=0,send=0):m.add(bus,T+PRE,x,g,p,send)
def thump(T,g=.95):add('drum',T,kick(),g);kicks.append(T+PRE)
memo=functools.lru_cache(None);pluck,bassn=memo(pluck),memo(bassn)
@memo
def chord(nn,d,f,a=.02,r=.12):return filt(supersaw(nn,d,a,r),f)
@memo
def lead(nn,d):return filt(supersaw(nn,d,.01,.08,.09),6800)
# ---- party sounds
def res(x,f,bw):return filt(x,[f-bw/2,f+bw/2],'band',1)
def torotot(m0,d):
    """the paper horn of a Filipino New Year: a buzzing reed that scoops up to its note"""
    t=tt(d);f=hz(m0)*(1-.10*np.exp(-t*22))*(1+.007*np.sin(2*np.pi*27*t));p=np.cumsum(f)/SR%1;y=np.where(p<.22,1.,-.28)
    y=filt(y,5200);return (res(y,950,500)+.8*res(y,2100,700)+.25*y)*np.clip(t/.015,0,1)*np.clip((d-t)/.05,0,1)
def horns(T,g=1,n=3):
    for i in range(n):add('fx',T+rng.uniform(0,.12),torotot(rng.choice([62,64,66,69])+rng.uniform(-.4,.4),rng.uniform(.28,.6)),.16*g,rng.uniform(-.85,.85),.3)
def cheer(d,n=46):
    """a crowd: many voices, each a gliding "whoo" or "yeah", over a wide rush of breath"""
    N=n_(d);y=np.zeros((2,N));tN=np.arange(N)/SR
    for _ in range(n):
        l=rng.uniform(.7,1.9);s=rng.uniform(0,max(.05,d-l-.2))**1.25/max(1,(d-l-.2)**.25);t=tt(l);k=t/l;f0=rng.choice([1,1,2])*rng.uniform(170,270)
        f=f0*(1+.45*np.sin(np.pi*k**.7))*(1+.012*np.sin(2*np.pi*rng.uniform(4.5,6.5)*t+rng.uniform(0,6)));v=2*(np.cumsum(f)/SR%1)-1
        a,b=((420,1000),(720,1250),(600,1750))[rng.integers(3)];v=(res(v,a,160)+.6*res(v,b,220)+.12*res(v,2800,500))*np.sin(np.pi*k**.6)**1.2
        i=n_(s);e=min(len(v),N-i);y[:,i:i+e]+=pan(v[:e],rng.uniform(-1,1))*rng.uniform(.4,1)
    air=np.stack([res(noise(d),1100,900)+.6*res(noise(d),2600,1500) for _ in 'lr'])
    return (y/n**.5*2.2+air*.55*(1+.25*np.sin(2*np.pi*.9*tN)))*np.clip(tN/.25,0,1)*np.clip((d-tN)/(d*.55),0,1)
def crackers(d,rate=17):
    """a string of firecrackers"""
    y=np.zeros((2,n_(d)+n_(.12)));s=0
    while s<d:
        q=filt(noise(.1),[500,9000],'band')*np.exp(-tt(.1)*rng.uniform(55,110));i=n_(s);y[:,i:i+len(q)]+=pan(q,rng.uniform(-.5,.5))*rng.uniform(.35,1);s+=rng.exponential(1/rate)+.012
    return y
def rocket(d=1.0):t=tt(d);k=t/d;return np.sin(2*np.pi*np.cumsum(700+1900*k**1.4+60*np.sin(2*np.pi*11*t))/SR)*np.sin(np.pi*k)**1.5*.5+filt(noise(d),[2500,7000],'band')*k*(1-k)
def sky(a,b,every,g=.26,near=.55):
    """fireworks from a to b"""
    T=a
    while T<b:
        p=rng.uniform(-.9,.9)
        if rng.random()<.4:add('fx',T-1,rocket(),.09,p,.4)
        add('fx',T,firework(near),g,p,.45);T+=every*rng.uniform(.6,1.4)
def stab(T,notes,g=.2,d=.2):                                # brass
    for nn in notes:add('lead',T,chord(nn,d,4200,.008,.06),g,0,.12)
def roll(a,b,lo=.06,hi=.42):
    n=int(round((b-a)*8))
    for i in range(n):add('drum',a+i/8,snare(),lo+(hi-lo)*(i/n)**1.6,(-.15,.15)[i%2],.08)
def fall(T,g=.4):add('fx',T,sweep(2.6,400,9000,False),g,0,.4)
def hit(T,g=1):impact(m,T+PRE,g)
def rise(T,d,g):riser(m,T+PRE,d,g)
def swoosh(T,g=.5):add('fx',T,whoosh(1.3),g,0,.3)
# ---- Chinese festival sounds
def drum(f=88,g=1):t=tt(.7);return (np.sin(2*np.pi*np.cumsum(f*(1+.55*np.exp(-t*30)))/SR)*np.exp(-t*7)+.45*np.sin(2*np.pi*f*1.59*t)*np.exp(-t*13)+filt(noise(.7),1800)*np.exp(-t*70)*.8)*g
def rim():t=tt(.09);return (np.sin(2*np.pi*1150*t)+.6*np.sin(2*np.pi*1730*t))*np.exp(-t*75)+filt(noise(.09),2500,'high')*np.exp(-t*160)*.5
def gong(d=5,f=92):
    t=tt(d);y=np.zeros((2,len(t)))
    for r,a,q in((1,1,.7),(1.48,.6,.9),(2.03,.7,.9),(2.74,.5,1.2),(3.41,.45,1.5),(4.13,.4,1.8),(5.4,.3,2.4),(6.8,.25,3)):y+=pan(np.sin(2*np.pi*f*r*(1-.02*np.exp(-t*3))*t+rng.uniform(0,6))*np.exp(-t*q)*a*(1-np.exp(-t*(60/r**.8))),rng.uniform(-.5,.5))
    return (y*.5+np.stack([filt(noise(d),[1500,7000],'band')*np.exp(-t*2)*(1-np.exp(-t*9)) for _ in 'lr'])*.35)*np.clip((d-t)/.4,0,1)
def cymbal(d=.4):t=tt(d);y=filt(noise(d),3500,'high')*.6+sum(np.sign(np.sin(2*np.pi*f*t)) for f in(3170,4210,5330,6890))*.12;return filt(y,3000,'high')*np.exp(-t*(9 if d>.3 else 30))*np.clip((d-t)/.03,0,1)
@memo
def zither(nn,d=1.1):
    """a plucked string: a short burst of noise that keeps going round a loop"""
    f=hz(nn);P=SR/f-.5;n=int(P);y=np.zeros(n_(d)+n);x=np.random.default_rng(nn).uniform(-1,1,n);y[:n]=filt(x,6500);y[:n]-=y[:n].mean()
    for i in range(n,len(y)-n,n):y[i:i+n]=.996*(.5*y[i-n:i]+.5*np.concatenate([y[max(0,i-n-1):i-n] if i>n else y[:1],y[i-n:i-1]]))
    y=y[:n_(d)];y=np.interp(np.arange(len(y))*n/P,np.arange(len(y)),y,right=0);return y*np.clip((d-tt(d))/.08,0,1)*1.5   # stretched to the exact pitch
def flute(nn,d):
    t=tt(d);v=1+.006*np.sin(2*np.pi*5.6*t)*np.clip((t-.12)/.2,0,1);p=2*np.pi*np.cumsum(hz(nn)*v*(1-.05*np.exp(-t*45)))/SR
    return (np.sin(p)+.38*np.sin(2*p)+.2*np.sin(3*p)+.08*np.sin(4*p)+res(noise(d),min(hz(nn)*2,9000),900)*.35)*np.clip(t/.03,0,1)*np.clip((d-t)/.06,0,1)*.6
# ---- the band. chords: bass note and four upper notes
D_=(38,(62,66,69,74));G_=(43,(59,62,67,71));BM=(35,(59,62,66,71));A_=(33,(57,61,64,69));EM=(40,(59,64,67,71));PED=[(33,(62,66,69,74)),(33,(59,62,67,71)),(33,(59,62,66,71)),(33,(57,61,64,69))]
def band(T0,beats,ch,lv,per=4,arp=12):
    """drums, bass, runs and chords. lv: how much is playing, 0 to 5, a number or lv(beat)"""
    for b in range(beats):
        L=lv(b) if callable(lv) else lv;t=T0+b*B;root,notes=ch[(b//per)%len(ch)]
        if L<=0:continue
        thump(t);add('drum',t+B/2,hat(.07 if L>=2 else .03),.20+.03*L,.15)
        if L>=2:
            for q in(1,3):add('drum',t+q*B/4,hat(.022),.14,-.3)
            if b%2:add('drum',t,clap(),.62,0,.18)
        for q in(1,2,3):add('bass',t+q*B/4,bassn(root+(12 if q==2 and L>=3 else 0),.115),.48)
        for q in range(4):add('arp',t+q*B/4,pluck(notes[ARP[(b*4+q)%16]]+(arp if L>=3 and (b*4+q)%8>4 else 0)),.12+.02*L,(-.5,.5)[q%2])
        if b%per==0 and L>=2:
            for nn in notes[:3]:add('pad',t,chord(nn,min(per,beats-b)*B+.05,1100+900*L),.11+.02*L)
        if L>=4:                                              # brass on the off beats
            if b%4 in(1,3):stab(t+B/2,[n+(12 if n<62 else 0) for n in notes[:3]],.075)
        if b%8==7 and L>=3:
            for q in range(4):add('drum',t+q*B/4,snare(),.25+.09*q)
def sing(T0,notes,g,oct=0,inst=lead,bus='lead',stretch=.04):
    for b,nn,l in notes:add(bus,T0+b*B,inst(nn+oct,l*B+stretch),g,0,.12)
PARTY=[(0,78,.75),(.75,81,.75),(1.5,86,.5),(2,81,1),(3,78,.5),(3.5,76,.5),(4,74,.75),(4.75,79,.75),(5.5,83,.5),(6,81,1.5),(7.5,79,.5),
 (8,78,.75),(8.75,81,.75),(9.5,83,.5),(10,86,1),(11,83,.5),(11.5,81,.5),(12,81,.75),(12.75,79,.75),(13.5,76,.5),(14,76,1),(15,78,.5),(15.5,79,.5)]
def upto(notes,b):return [x for x in notes if x[0]<b]
PARTY2=PARTY[:-6]+[(12,85,.75),(12.75,83,.75),(13.5,81,.5),(14,88,2)]
AULD=[(-1,69,1),(0,74,1.5),(1.5,74,.5),(2,74,1),(3,78,1),(4,76,1.5),(5.5,74,.5),(6,76,1),(7,78,1),(8,74,1.5),(9.5,74,.5),(10,78,1),(11,81,1),(12,83,3),(15,83,1),
 (16,81,1.5),(17.5,78,.5),(18,78,1),(19,74,1),(20,76,1.5),(21.5,74,.5),(22,76,1),(23,78,1),(24,74,1.5),(25.5,71,.5),(26,71,1),(27,69,1),(28,74,3),(31,83,1),
 (32,81,1.5),(33.5,78,.5),(34,78,1),(35,74,1),(36,76,1.5),(37.5,74,.5),(38,76,1),(39,83,1),(40,81,1.5),(41.5,78,.5),(42,78,1),(43,81,1),(44,83,3),(47,86,1),
 (48,81,1.5),(49.5,78,.5),(50,78,1),(51,74,1),(52,76,1.5),(53.5,74,.5),(54,76,1),(55,78,1),(56,74,1.5),(57.5,71,.5),(58,71,1),(59,69,1),(60,74,3)]
AULD_CH=[D_,D_,A_,A_,D_,D_,G_,G_,D_,D_,A_,A_,G_,A_,D_,D_]*2       # two beats of each at a time

# ======== the last minute: a new layer every ten seconds
hit(-60,.7);fall(-60,.3)
for i in range(5):
    T=-60+10*i;band(T,20,PED,(1,2,3,3,4)[i])
    if i:hit(T,.45+.08*i);swoosh(T-.8,.4+.04*i)
    for j in range(8,20,2 if i<3 else 1):add('drum',T+j*B+B/2,tom((75,95,120)[j%3]),.18+.04*i,(-.4,.4)[j%2],.15)
    if i<4:roll(T+9,T+10,.05,.2+.04*i)
for i in range(4):                                            # the party tune looks in, higher each time
    for b,nn,l in PARTY[:(6,11,11,23)[i]]:
        T=-45+10*i+b*B
        if T<-10.2:add('arp' if i<2 else 'lead',T,lead(nn-(12 if i<2 else 0),l*B),.10+.03*i,0,.2)
for T in(-38,-34,-28,-24,-22,-18,-16,-14,-12.5):horns(T+.5,.6+.2*(T>-25),2)
for T in(-32,-21,-15):add('fx',T,cheer(3.5,18),.10+.03*(T>-25),0,.25)
rise(-10,6,.6);roll(-12,-10,.06,.34)
# ======== the last ten seconds: a hit and a rising note for every number
UP=(69,71,73,74,76,78,79,81,83,85)
for i in range(10):
    T=-10+i;g=1+.03*i;hit(T,.55 if i else .9);add('drum',T,drum(70),.55*g,0,.2);add('drum',T,clap(),.35+.04*i,0,.25)
    add('fx',T,bell(UP[i],1.2),.30,0,.4);stab(T,(57,61,64,69) if i%2 else (57,62,66,69),.09+.014*i,.3)
    for s in(0,.5) if i<6 else (0,.25,.5,.75) if i<9 else (0,.25,.5):thump(T+s,.85 if not s else .55)
    for q in range(8):
        if i<9 or q<6:add('bass',T+q/8,bassn(33,.11),.30+.02*i);add('arp',T+q/8,pluck((57,61,64,69,73,69,64,61)[q]+(12 if i>4 else 0)),.13+.013*i,(-.5,.5)[q%2])
    if i>4:horns(T+.5,.5+.12*i,1)
for i in range(3):
    for nn in((57,61,64),(62,66,69),(64,69,73))[i]:add('pad',-10+i*3.2,chord(nn,(3.25,3.25,3.4)[i],1500+1100*i,.2,.1),.15+.04*i)
add('fx',-6,cheer(6.5,40)[:,::-1],.16,0,.2);roll(-3,-.15,.08,.5);rise(-.05,7,.85)

# ======== midnight
hit(0,1.35);add('fx',0,boom(3.4,30),.7);add('fx',0,crash(4),.34,0,.3);fall(0,.55);add('fx',0,cheer(9,80),.34,0,.3);add('fx',.3,crackers(5.5),.20,.35,.25)
for nn in(50,57,62,66,69,74):add('pad',0,chord(nn,2.05,3600,.01,.1),.15)
add('bass',0,filt(supersaw(38,2,.01,.1),500),.45)
for T in(.25,.7,1.2,1.7,3.5,5.5,7.5,9.5,11.5,13.5):horns(T,1 if T<3 else .75,4 if T<3 else 2)
sky(.4,3,.45,.30);sky(3,15.5,.95,.24)
for j,nn in enumerate((74,78,81,86,90)):add('fx',1.3+j*.12,bell(nn,2.4),.2,(j-2)*.35,.5)
roll(1,2,.08,.4);hit(2,.8)
TOP=[D_,G_,BM,A_];band(2,28,TOP,5);sing(2,PARTY,.21);sing(10,upto(PARTY2,12),.21)
sing(2,PARTY,.07,12);swoosh(9.2,.4);add('fx',10,cheer(4,30),.14,0,.25);rise(16,2.5,.55);roll(15,16,.08,.4)
# ======== the three cities
for i,T in enumerate(CITIES):
    hit(T,.95);swoosh(T-.9,.5);fall(T,.3);band(T,14,(TOP,[BM,G_,D_,A_],TOP)[i],(4,4,5)[i]);sing(T,upto((PARTY,PARTY2,PARTY)[i],14),.17,(0,-12,0)[i])
    if i==1:sing(T,upto(PARTY2,14),.10,0,lambda n,d:bell(n,max(d,.7)),'fx')
    sky(T+.5,T+6.6,.8,.25);add('fx',T+.1,cheer(3.5,26),.15,0,.25);horns(T+2.4,.7,2);horns(T+4.9,.7,2)
roll(36,37,.08,.35);rise(37,2.2,.5)
# ======== the zodiac: lion dance drums, gongs, zither and flute
LION=[(0,1),(.5,.55),(1,.9),(1.25,.5),(1.5,.8),(2,1),(2.5,.6),(2.75,.6),(3,.95),(3.25,.6),(3.5,.75),(3.75,.6)];CYM=(0,1,1.5,2,3,3.5)
def lion(T0,beats,g=1,cym=1):
    for b0 in range(0,beats,4):
        for b,v in LION:
            if b0+b<beats:add('drum',T0+(b0+b)*B,drum(84 if v>.7 else 118),.62*v*g,(-.12,.2)[v<.7],.2)
        for b in CYM:
            if b0+b<beats:add('drum',T0+(b0+b)*B,cymbal(.4 if b in(0,2) else .15),.20*g*cym,.3,.15)
        for b in(.75,1.75,2.25,3.75):
            if b0+b<beats:add('drum',T0+(b0+b)*B,rim(),.16*g,-.4,.2)
LUCK=[(0,81,1),(1,83,.5),(1.5,81,.5),(2,78,1),(3,76,.5),(3.5,78,.5),(4,81,1.5),(5.5,83,.5),(6,86,2),(8,88,1),(9,86,.5),(9.5,83,.5),(10,81,1),(11,78,.5),(11.5,81,.5),(12,76,1.5),(13.5,78,.5),(14,74,2),
 (16,74,.5),(16.5,76,.5),(17,78,1),(18,81,1),(19,78,.5),(19.5,76,.5),(20,83,1.5),(21.5,86,.5),(22,83,.5),(22.5,81,.5),(23,78,1),(24,76,1),(25,78,.5),(25.5,81,.5),(26,83,1),(27,88,.5),(27.5,86,.5),(28,86,3)]
def sizzle(T0,seq,g,oct=0):
    for b,nn,l in seq:
        add('fx',T0+b*B,zither(nn+oct-12),g,-.25,.3)
        if l>=1:
            for q in np.arange(.25,l,.25):add('fx',T0+(b+q)*B,zither(nn+oct-12),g*.45,-.25,.3)
hit(WHEEL,.8);add('fx',WHEEL,gong(6),.55,0,.3);swoosh(WHEEL-.7,.5)
for nn in(38,50,57):add('pad',WHEEL,chord(nn,HORSE-WHEEL+.1,900,.3,.2),.17)
lion(WHEEL+1,14,.95)
for k in range(1,13):add('fx',WHEEL+(HORSE-WHEEL)*(1-(1-k/12)**(1/4)),rim(),.42,(-1)**k*.5,.3)      # the wheel clicks past each animal, slower and slower
sizzle(WHEEL+1,upto(LUCK,14),.30)
hit(HORSE,.7);add('fx',HORSE,gong(4,110),.40,0,.3);band(HORSE,9,[BM,G_],1);lion(HORSE,9,.85);sing(HORSE,upto(LUCK,8),.20,0,flute,'fx',0);sizzle(HORSE,upto(LUCK,8),.22)
swoosh(GOAT-1.5,.6);roll(GOAT-1.25,GOAT,.06,.3);hit(GOAT,.9);add('fx',GOAT,gong(5,98),.5,0,.3);add('fx',GOAT,cheer(3.5,30),.17,0,.25);add('fx',GOAT+.1,crackers(3.4),.16,-.4,.25)
band(GOAT,10,[D_,G_,A_],2);lion(GOAT,10,.85);sing(GOAT,upto(LUCK,8),.21,0,flute,'fx',0);rise(HEAD,2.4,.5)
hit(HEAD,.9);add('fx',HEAD,swirl(2.6),.18,0,.4);add('fx',HEAD+2.7,gong(5,82),.42,0,.3);add('fx',HEAD+2,crackers(3),.13,.5,.25)
band(HEAD,39,[D_,BM,G_,EM,BM,G_,A_,D_],lambda b:2 if b<16 else 3);lion(HEAD,38,.75,.8);sing(HEAD,LUCK,.22,0,flute,'fx',0);sizzle(HEAD,LUCK,.20);sing(HEAD+16,upto(LUCK,8),.22,0,flute,'fx',0)
roll(DUO-1.5,DUO-.5,.06,.36);rise(DUO,3,.55)
# ======== Globe and Huawei join, then the logos
hit(DUO,.95);add('fx',DUO+.2,whoosh(2.4),.5,-.6,.3);add('fx',DUO+.5,whoosh(2.4),.5,.6,.3);add('fx',DUO,power(2.8,70,520),.26,0,.3)
for i,(r,ns) in enumerate((BM,G_,A_)):
    for nn in ns:add('pad',DUO+2*i,chord(nn,2.05,1400+900*i,.05,.1),.17+.02*i)
    add('bass',DUO+2*i,filt(supersaw(r,2,.02,.1),500),.38)
for b in range(12):
    thump(DUO+b*B,.8)
    for q in range(4):add('arp',DUO+(b+q/4)*B,pluck((BM,G_,A_)[b//4][1][ARP[(b*4+q)%16]]+12),.13+.006*b,(-.5,.5)[q%2])
roll(LOGOS-2,LOGOS,.05,.44);rise(LOGOS,4,.65)
hit(LOGOS,1.15);fall(LOGOS,.4);add('fx',LOGOS,cheer(6,55),.25,0,.3);sky(LOGOS+.4,WISHES-1,1.1,.22,.6)
for j,nn in enumerate((74,78,81,86)):add('fx',LOGOS+1.2+j*.12,bell(nn,2.2),.2,(j-1.5)*.4,.5)
band(LOGOS,20,[D_,G_,BM,A_,G_],5);sing(LOGOS,PARTY,.19);sing(LOGOS+8,[(0,83,1),(1,86,1),(2,88,1)],.19);horns(LOGOS+4.5,.6,2)
# ======== the well wishes: Auld Lang Syne
def warm(b):return (1,2,3,4)[min(3,b//16)]
hit(WISHES,.55);band(WISHES,62,AULD_CH,warm,2);roll(WISHES+15,WISHES+16,.05,.3)
verse,cho=[x for x in AULD if x[0]<31],[x for x in AULD if x[0]>=31]
sing(WISHES,verse,.25,0,lambda n,d:bell(n,max(d,.9)),'fx');sing(WISHES,verse,.10,-12);sing(WISHES,cho,.20);sing(WISHES,cho,.09,-12);sing(WISHES,cho,.12,0,lambda n,d:bell(n,max(d,.7)),'fx')
for i in range(4):
    T=WISHES+8*i;add('fx',T-.3,swirl(1.8),.12,0,.4)
    if i:swoosh(T-.8,.4);hit(T,.45+.12*i)
add('fx',WISHES+16,cheer(4,34),.15,0,.25);add('fx',WISHES+24,cheer(4,34),.15,0,.25)
roll(FINALE-1.9,FINALE-.12,.08,.5);rise(FINALE-.03,4.5,.8)
# ======== finale
hit(FINALE,1.3);add('fx',FINALE,boom(3.2,32),.5);fall(FINALE,.5);add('fx',FINALE,cheer(9,80),.32,0,.3);add('fx',FINALE+.3,crackers(6),.18,-.3,.25)
band(FINALE,40,TOP,5)
sing(FINALE,PARTY,.21);sing(FINALE,PARTY,.08,12);sing(FINALE+8,PARTY2,.21);sing(FINALE+8,PARTY2,.08,12);sing(FINALE+16,upto(PARTY,8),.21);sing(FINALE+16,upto(PARTY,8),.09,12)
sky(FINALE+.5,LAST,.6,.26);sky(LAST+.3,END-1.8,.7,.22)
for T in np.arange(FINALE+1.5,LAST,2):horns(T,.75,2)
for T in(FINALE+8,FINALE+16):hit(T,.7);add('fx',T,cheer(4.5,34),.16,0,.25)
roll(LAST-1,LAST,.08,.45);rise(LAST,3,.6)
hit(LAST,1.25);fall(LAST,.5);add('fx',LAST,gong(5.5,73),.35,0,.3);add('fx',LAST,cheer(6,70),.27,0,.3);add('fx',LAST+.3,crackers(3),.14,.4,.25)
for nn in(50,57,62,66,69,74,78):add('pad',LAST,chord(nn,END-LAST,3800,.01,4.5),.15)
add('bass',LAST,filt(supersaw(26,4.5,.01,3.5),450),.5)
for j,nn in enumerate((74,78,81,86,90,93)):add('fx',LAST+.8+j*.13,bell(nn,2.6),.17,(j-2.5)*.3,.6)

write=subprocess.run;subprocess.run=lambda *a,**k:0             # finish() only mixes here; the file is written below, after the music has stepped back for the beeps
y=finish(m,kicks,'show',3)
t=np.arange(y.shape[1])/SR
y*=np.clip(.58+.42*t/(PRE-10),0,1)                           # the last minute grows from soft to full
for T in BEEPS:q=t-T-PRE;y*=1-(.62 if T<-10 else .35)*np.clip((q+.05)/.05,0,1)*np.clip((.95-q)/.4,0,1)
write(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','libmp3lame','-b:a','128k',f'{out}/show.mp3'],input=y.T.astype('<f4').tobytes(),check=True)
print('show.mp3',y.shape[1]/SR,'s')
