# the sound of the midnight show: a crowd that shouts the last ten numbers, then heroic film-style music from midnight on, which turns into epic rock after the zodiac. Free to use anywhere:
# the melodies are our own, except Auld Lang Syne (traditional, in the public domain) under the well wishes; the orchestra is MuseScore_General (MIT licence); the crowd is made by crowd.py
# python3 music.py <folder>  -> show.mp3: 162 seconds, from 12 seconds before midnight to 2:30 after it.
# needs: numpy, scipy, soundfile, mido, ffmpeg, fluidsynth and the sound font (Ubuntu: apt install fluidsynth musescore-general-soundfont)
# 120 beats a minute, a bar is 2 seconds. T below is seconds after midnight, as in SETTINGS in show.src.html: change the times here when they change there.
import sys,subprocess,functools,tempfile,os
import soundfile,mido
from scipy.signal import resample_poly
# the drums, bells, whooshes and fireworks are those of the launch page: everything in its music.py above the first recording
src=open('../launch/music.py').read();MARK='# ---- 0. press';assert src.count(MARK)==1;exec(src[:src.index(MARK)])
PRE,END=12,150;out=sys.argv[1];FONT='/usr/share/sounds/sf3/MuseScore_General.sf3'
WHEEL,HORSE,GOAT,HEAD,DUO,LOGOS,WISHES,FINALE=37,45,51,56,76,82,92,124;CITIES=(16,23,30);LAST=144
m=Mix(PRE+END)
def add(bus,T,x,g=1,p=0,send=0):m.add(bus,T+PRE,x,g,p,send)
memo=functools.lru_cache(None)
@memo
def recording(f):return soundfile.read(f'sound/{f}.flac',dtype='float64')[0].T
def cheer(T,d,g):
    """the crowd cheers for d seconds"""
    x=recording('cheer');o=n_(rng.uniform(0,1.2));x=x[:,o:o+n_(d)][::rng.choice([-1,1])];t=np.arange(x.shape[1])/SR;add('fx',T,x*np.clip(t/.12,0,1)*np.clip((x.shape[1]/SR-t)/(d*.6),0,1),g)
# ---- effects
def res(x,f,bw):return filt(x,[f-bw/2,f+bw/2],'band',1)
def crackers(d,rate=17):
    """a string of firecrackers"""
    y=np.zeros((2,n_(d)+n_(.12)));s=0
    while s<d:
        q=filt(noise(.1),[500,9000],'band')*np.exp(-tt(.1)*rng.uniform(55,110));i=n_(s);y[:,i:i+len(q)]+=pan(q,rng.uniform(-.5,.5))*rng.uniform(.35,1);s+=rng.exponential(1/rate)+.012
    return y
def rocket(d=1.0):t=tt(d);k=t/d;return np.sin(2*np.pi*np.cumsum(700+1900*k**1.4+60*np.sin(2*np.pi*11*t))/SR)*np.sin(np.pi*k)**1.5*.5+filt(noise(d),[2500,7000],'band')*k*(1-k)
def sky(a,b,every,g=.24,near=.55):
    """fireworks from a to b"""
    T=a
    while T<b:
        p=rng.uniform(-.9,.9)
        if rng.random()<.35:add('fx',T-1,rocket(),.07,p,.4)
        add('fx',T,firework(near),g,p,.45);T+=every*rng.uniform(.6,1.4)
def fall(T,g=.3):add('fx',T,sweep(2.6,400,9000,False),g,0,.4)
def rise(T,d,g):riser(m,T+PRE,d,g)
def swoosh(T,g=.4):add('fx',T,whoosh(1.3),g,0,.3)
def drum(f=88):t=tt(.8);return np.sin(2*np.pi*np.cumsum(f*(1+.55*np.exp(-t*30)))/SR)*np.exp(-t*6.5)+.45*np.sin(2*np.pi*f*1.59*t)*np.exp(-t*13)+filt(noise(.8),1800)*np.exp(-t*70)*.8
def rim():t=tt(.09);return (np.sin(2*np.pi*1150*t)+.6*np.sin(2*np.pi*1730*t))*np.exp(-t*75)+filt(noise(.09),2500,'high')*np.exp(-t*160)*.5
def gong(d=5,f=92):
    t=tt(d);y=np.zeros((2,len(t)))
    for r,a,q in((1,1,.7),(1.48,.6,.9),(2.03,.7,.9),(2.74,.5,1.2),(3.41,.45,1.5),(4.13,.4,1.8),(5.4,.3,2.4),(6.8,.25,3)):y+=pan(np.sin(2*np.pi*f*r*(1-.02*np.exp(-t*3))*t+rng.uniform(0,6))*np.exp(-t*q)*a*(1-np.exp(-t*(60/r**.8))),rng.uniform(-.5,.5))
    return (y*.5+np.stack([filt(noise(d),[1500,7000],'band')*np.exp(-t*2)*(1-np.exp(-t*9)) for _ in 'lr'])*.35)*np.clip((d-t)/.4,0,1)
def cymbal(d=.4):t=tt(d);y=filt(noise(d),3500,'high')*.6+sum(np.sign(np.sin(2*np.pi*f*t)) for f in(3170,4210,5330,6890))*.12;return filt(y,3000,'high')*np.exp(-t*(9 if d>.3 else 30))*np.clip((d-t)/.03,0,1)
# ---- the orchestra. Every section is played by fluidsynth into its own recording and then set to its own loudness
VIOLINS,CELLO,BASS,TREMOLO,PIZZ,HARP,TIMPANI,STRINGS,CHOIR,TRUMPET,TROMBONE,TUBA,HORN,BRASS,FLUTE,BELLS,TUBULAR,ZITHER,TAIKO,KIT=40,42,43,44,45,46,47,48,52,56,57,58,60,61,73,9,14,107,116,-48
GAIN=dict(high=1.64,low=2.79,horn=2.50,trumpet=2.39,trombone=.88,choir=1.79,solo=2.47,perc=2.75)
ELECTRIC,MUTED,PICKBASS,ROCKKIT=27,28,34,-16;ROCK=dict(left=.082,right=.082,lead=.105,twin=.070,clean=.060,bassgtr=.070,kit=.120)      # the rock band: loudness of each
score={k:[] for k in(*GAIN,*ROCK)}
# an amplifier makes soft and loud alike, so the rock band's loudness over time is set here: seconds, share
GROW=dict(lead=((92,99,100.5,107,109,115,117,123,124.2),(.50,.52,.62,.65,.82,.85,.95,.95,1.1)),band=((76,82,82.5,92,99.5,107,108.5,115,116.5,123,124.2),(.30,.75,.95,.95,.38,.55,.80,.85,1,1,1.15)))
def play(sec,T,prog,nn,d,v):score[sec].append((T,prog,nn,d,max(1,min(127,int(v)))))
def played(ev):
    """fluidsynth plays these notes"""
    mid=mido.MidiFile(ticks_per_beat=480);tr=mido.MidiTrack();mid.tracks.append(tr);ch={};L=[]
    for T,prog,nn,d,v in ev:
        if prog not in ch:
            c=9 if prog<0 else [x for x in range(16) if x!=9][len([p for p in ch if p>=0])];ch[prog]=c;L.append((0,0,mido.Message('program_change',channel=c,program=abs(prog))));L.append((0,1,mido.Message('control_change',channel=c,control=10,value={VIOLINS:40,CELLO:84,BASS:90,HORN:44,TRUMPET:78,TROMBONE:88,TUBA:80,TREMOLO:52,HARP:34,FLUTE:58}.get(prog,64))))
        a=round((T+PRE)*960);L.append((a,3,mido.Message('note_on',channel=ch[prog],note=nn,velocity=v)));L.append((a+max(30,round(d*960)),2,mido.Message('note_off',channel=ch[prog],note=nn)))
    L.sort(key=lambda e:e[:2]);last=0
    for a,_,msg in L:tr.append(msg.copy(time=a-last));last=a
    with tempfile.TemporaryDirectory() as tmp:
        mid.save(tmp+'/a.mid');subprocess.run(['fluidsynth','-ni','-q','-R','0','-C','0','-g','.35','-r',str(SR),'-F',tmp+'/a.wav',FONT,tmp+'/a.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);x=soundfile.read(tmp+'/a.wav')[0].T
    return np.pad(x,((0,0),(0,max(0,n_(PRE+END)-x.shape[1]))))[:,:n_(PRE+END)]
def amp(x,drive,bright=4600):
    """a guitar amplifier: pushed hard into two valve stages, then through the box of its loudspeaker"""
    x=filt(x,110,'high');x=x/np.percentile(abs(x[abs(x)>abs(x).max()*.02]),90);x=x+.8*filt(x,[700,2200],'band',1);x=resample_poly(x,4,1)
    x=np.tanh(drive*x+.18)-np.tanh(.18);x=np.tanh(2.2*x);x=resample_poly(x,1,4)
    return filt(filt(x,bright,o=4),85,'high')+.45*filt(x,[1800,3300],'band',1)-.30*filt(x,[330,560],'band',1)
def sway(x,ev):
    """the finger that rocks on the string of a long note"""
    t=np.arange(len(x))/SR;k=np.zeros(len(x))
    for T,_,_,d,_ in ev:
        if d>.4:a,b=n_(T+PRE+.18),n_(T+PRE+d);k[a:b]=np.clip(np.arange(b-a)/SR/.3,0,1)
    return np.interp(t-.00042*k*np.sin(2*np.pi*5.6*t),t,x)
def perform():
    t=np.arange(n_(PRE+END))/SR-PRE;back=1-.30*np.clip((t-LOGOS)/3,0,1)*(1-np.clip((t-WISHES+.5),0,1))-.32*np.clip((t-WISHES-15)/2,0,1)      # the orchestra makes room when the rock band plays out
    for sec,ev in score.items():
        x=played(ev)
        if sec in GAIN:
            x=x*GAIN[sec]
            if sec in('low','trombone'):x=x+.5*filt(x,[900,3000],'band')                     # more bite
            x=x+.6*filt(x,5000,'high');x*=1-.6*np.clip((t-.02)/.08,0,1)*np.clip((1.45-t)/.25,0,1)                      # room for the crowd's Happy New Year
            if sec!='horn':x*=back
            m.add('fx',0,x,1,0,.42);continue
        y=x.mean(0)
        if sec in('left','right'):y=amp(y,9)
        elif sec in('lead','twin'):y=amp(sway(y,ev),14,5200)
        elif sec=='clean':y=amp(y,.9,6500)
        elif sec=='bassgtr':y=filt(y,2600)+.35*amp(y,5,2400)
        x=x if sec=='kit' else pan(y,dict(left=-.8,right=.8,lead=.08,twin=-.3,clean=-.25).get(sec,0))
        e=np.sqrt((x[:,:x.shape[1]//22050*22050].reshape(2,-1,22050)**2).mean((0,2)));x=x*ROCK[sec]/np.percentile(e[e>e.max()*.15],80)
        x=x*np.interp(t,*GROW['lead' if sec in('lead','twin','clean') else 'band'])
        if sec in('lead','twin'):                                                            # echo
            for q in(1,2):o=n_(.375*q);x[:,o:]+=.24**q*x[::-1,:-o]
        m.add('fx',0,x,1,0,dict(kit=.30,lead=.45,twin=.45,clean=.6).get(sec,.12))
# chords: bass note, then the close notes above it
D_,Dm,Bb,C_,F_,G_,Gm,BM,A_,EM,Eb=(38,(62,66,69)),(38,(62,65,69)),(34,(62,65,70)),(36,(64,67,72)),(41,(60,65,69)),(43,(62,67,71)),(43,(62,67,70)),(35,(62,66,71)),(33,(61,64,69)),(40,(64,67,71)),(39,(63,67,70))
def strike(T,v=110):
    """drums of war: one great hit"""
    for f in(62,84):add('drum',T,drum(f),.55*v/110,0,.3)
    play('perc',T,TAIKO,45,1,v);play('perc',T,TIMPANI,38,1.2,v);play('perc',T,KIT,36,.5,v)
def hit(T,g=1):strike(T,min(127,80+40*g));add('fx',T,boom(),.75*g,0,.25);add('fx',T,crash(),.17*g,0,.2);play('perc',T,KIT,49,2.5,70+45*g)
def drums(T0,beats,L):
    """L 1: heartbeat, 2: drive, 3: march with snares, 4: everything"""
    for b in range(beats):
        T=T0+b*B;p=b%4
        for q,v in {0:((0,1),(.75,.6)) if L>1 else ((0,.8),),1:((.5,.7),) if L>1 else (),2:((0,.9),(.5,.6)) if L>1 else ((0,.6),),3:((0,.7),(.5,.75),(.75,.7)) if L>1 else ()}[p]:
            add('drum',T+q*B,drum(66 if v>.75 else 92),.30*v*(.7+.12*L),rng.uniform(-.25,.25),.25);play('perc',T+q*B,TAIKO,(43 if v>.75 else 52),.6,60+45*v+4*L)
        if p==0 or p==2 and L>2:play('perc',T,TIMPANI,38 if p==0 else 45,.9,64+10*L)
        if L>2:
            for q,v in((0,.9 if p in(1,3) else .5),(.25,.35),(.5,.6),(.75,.45)):play('perc',T+q*B,KIT,38,.1,(38+9*L)*v+12)
        if L>3 and p in(0,2):play('perc',T,KIT,57 if p else 49,1.4,58)
def swell(T,d=2,hi=112):
    """a timpani and cymbal roll into T"""
    n=int(d*16)
    for i in range(n):
        k=(i/n)**1.5;play('perc',T-d+i/16,TIMPANI,45,.1,30+(hi-35)*k);play('perc',T-d+i/16,KIT,38,.08,14+(hi-40)*k)
    rise(T,d+.6,.38)
def band(T0,beats,ch,L,per=4,drum_=None):
    """the players under the melody. L 1: soft strings, 2: driving strings, 3: low brass, 4: choir, 5: everyone"""
    drums(T0,beats,min(4,max(1,L-1)) if drum_ is None else drum_) if drum_!=0 else None
    for b in range(0,beats,per):
        r,ns=ch[(b//per)%len(ch)];T=T0+b*B;n=min(per,beats-b);d=n*B
        for nn in ns:play('high',T,STRINGS,nn,d+.05,58+8*L);play('high',T,TREMOLO,nn+12,d,38+9*L) if L>=3 else None
        play('low',T,BASS,r,d,80+6*L)
        if L>=3:
            for nn,p in((r,TUBA),(r+12,TROMBONE),(r+19 if (r+19)%12 in [x%12 for x in ns] else ns[1]-12,TROMBONE),(ns[0]-12 if ns[0]-12>r+12 else ns[2]-12,TROMBONE)):play('trombone',T,p,nn,d*.93,72+7*L)
        if L>=4:
            for nn in ns:play('choir',T,CHOIR,nn,d+.05,86);play('choir',T,CHOIR,nn+12,d+.05,62)
        add('bass',T,filt(supersaw(r,d+.03,.03,.1),420),.10+.035*L)
        if L<2:
            for i in range(n*2):play('solo',T+i*B/2,HARP,(ns[0]-12,ns[1]-12,ns[2]-12,ns[0],ns[1],ns[2],ns[1],ns[0])[i%8],.8,66)
            continue
        for i in range(n):                                    # the gallop of the low strings, and the running violins
            for q,v in((0,1),(.5,.72),(.75,.8)):
                nn=r+12 if q!=.5 else r+19 if (r+19)%12 in [x%12 for x in ns] else r+12
                for p,o in((CELLO,0),(STRINGS,0),(PIZZ,0),(BASS,-12)):play('low',T+(i+q)*B,p,nn+o if nn+o>27 else nn,.12,(78+7*L)*v)
            if L>=3:
                for q in range(4):
                    nn=ns[(0,1,2,1,0,2,1,2)[(i*4+q)%8]]+12
                    for p in(VIOLINS,PIZZ,STRINGS):play('high',T+(i+q/4)*B,p,nn,.11,(66+8*L)*(1 if q==0 else .78))
def sing(T0,notes,v=100,who='horn',oct=0):
    """the melody: horn, trumpet, violin, flute, bells or zither"""
    for b,nn,l in notes:
        T=T0+b*B;d=l*B*.96;nn=nn+oct
        for sec,p,o,k in dict(horn=(('horn',HORN,0,1),('horn',HORN,-12,.85),('horn',BRASS,0,.7),('trombone',TROMBONE,-12,.8)),softhorn=(('horn',HORN,0,.75),),trumpet=(('trumpet',TRUMPET,0,1),('trumpet',BRASS,0,.85)),violin=(('high',STRINGS,12,1),('high',VIOLINS,12,.9),('high',STRINGS,0,.9)),
            flute=(('solo',FLUTE,0,1),('solo',FLUTE,12,.6)),bells=(('solo',BELLS,12,.75),('solo',HARP,0,.9)),zither=(('solo',ZITHER,-12,1),('solo',ZITHER,0,.8)),choir=(('choir',CHOIR,0,1.1),))[who]:play(sec,T,p,nn+o,d,v*k)
def upto(notes,b):return [x for x in notes if x[0]<b]
def after(notes,a,b=99):return [(x[0]-a,)+x[1:] for x in notes if a<=x[0]<b]
# ---- the rock band
def guitars(T0,beats,ch,style,per=4,v=104):
    """two rhythm guitars, left and right. mute: damped strings, ring: long chords, drive: chords with damped strings between, run: faster"""
    for b in range(0,beats,per):
        r0=ch[(b//per)%len(ch)][0];r_=r0 if r0>=38 else r0+12;n=min(per,beats-b);T=T0+b*B
        for side,late in(('left',0),('right',.011)):                 # played twice, never quite the same
            def chord_(q,l,notes=(0,7,12)):
                for o in notes:play(side,T+q*B+late+rng.uniform(0,.007),ELECTRIC,r_+o,l*B*.97,v+rng.integers(-8,8))
            def damp(q,k=1):play(side,T+q*B+late+rng.uniform(0,.005),MUTED,r_,.11,(v+6)*k)
            if style=='mute':
                for i in range(n*2):damp(i/2,1 if i%4==0 else .8)
            elif style=='ring':chord_(0,n)
            else:
                for i in range(n*4):
                    q=i/4;hits={0:1.4,1.5:.5,2:1,3:.5,3.5:.5} if per>2 else {0:1,1:.5}
                    if q in hits:chord_(q,hits[q])
                    elif not any(a<q<a+l for a,l in hits.items()) and (style=='run' or i%2==0):damp(q,.85)
        for i in range(n*2):play('bassgtr',T+i*B/2,PICKBASS,r0 if r0>=33 else r0+12,B/2*.92,100 if i%2 else 112) if style!='ring' else None
        if style=='ring':play('bassgtr',T,PICKBASS,r0,n*B*.95,108)
def kit(T0,beats,style):
    """rock drums. tick: only the hats, half: slow and wide, full: the big beat, double: with two bass drums"""
    def bd(T,v=1):play('kit',T,ROCKKIT,36,.2,118*v);add('drum',T,kick(),.42*v)
    def sd(T,v=1):play('kit',T,ROCKKIT,40,.2,122*v);play('kit',T,ROCKKIT,38,.2,110*v);add('drum',T,snare(),.34*v,0,.55);add('drum',T,clap(),.16*v,0,.4)
    for b in range(beats):
        T=T0+b*B;p=b%4
        if style=='tick':
            for q in(0,.5):play('kit',T+q*B,ROCKKIT,42,.1,(52+34*b/beats)*(1 if q==0 else .75))
            continue
        if style=='half':
            if p==0:bd(T);bd(T+.75*B,.7) if b%8 else None
            if p==1:bd(T+B/2,.75)
            if p==2:sd(T)
            play('kit',T,ROCKKIT,46 if b>=8 else 42,.3,84)
        else:
            for q in((0,.25,.5,.75) if style=='double' and p in(0,2) else (0,.5) if style=='double' else ((0,),(.5,),(0,.5),())[p]):bd(T+q*B,1 if q==0 else .72)
            if p in(1,3):sd(T)
            for q in(0,.5):play('kit',T+q*B,ROCKKIT,51 if style=='full' else 46,.3,92 if q==0 else 70)
        if b%8==0:play('kit',T,ROCKKIT,49 if b%16==0 else 57,2.5,116)
def fill(T,d=1):
    """the drums tumble down into T"""
    n=int(round(d*8))
    for i in range(n):k=i/n;play('kit',T-d+i/8,ROCKKIT,(40,40,50,48,47,45,43,41)[int(k*8)],.2,92+30*k);add('drum',T-d+i/8,tom(150-85*k),.34+.2*k,.6-1.2*k,.25)
def solo(T0,notes,v=108,oct=0,ch=None,per=4):
    """the lead guitar; with the chords given, a second one plays along a third above"""
    for b,nn,l in notes:
        play('lead',T0+b*B,ELECTRIC,nn+oct,l*B*1.0,v)
        if ch:
            flat=ch[int(b//per)%len(ch)] in(Bb,C_);scale=(0,2,3,5,7,8,10) if flat else (0,2,4,5,7,9,11)
            k=next(o for o in(3,4,5) if (nn+o-62)%12 in scale);play('twin',T0+b*B+.008,ELECTRIC,nn+oct+k,l*B,v-6)
# our own theme, eight bars: it climbs in calls and answers, turns through B flat and C, and comes home higher the second time
HERO=[(0,66,1.5),(1.5,69,.5),(2,74,2),(4,77,1.5),(5.5,74,.5),(6,70,1),(7,72,1),(8,76,1.5),(9.5,74,.5),(10,79,2),(12,78,1),(13,76,.5),(13.5,74,.5),(14,69,2),
 (16,71,1.5),(17.5,74,.5),(18,78,2),(20,79,1.5),(21.5,78,.5),(22,74,1),(23,71,1),(24,76,1.5),(25.5,78,.5),(26,79,1),(27,76,1),(28,74,4)]
HERO2=upto(HERO,24)+[(24,79,1),(25,81,1),(26,83,1),(27,85,1),(28,86,4)]
HERO_CH=[D_,Bb,C_,D_,BM,G_,A_,D_]
# the call for the places: short notes against the drums
CALL=[(0,69,.75),(.75,69,.25),(1,74,1),(2,72,.5),(2.5,74,.5),(3,77,1),(4,77,.75),(4.75,77,.25),(5,74,1),(6,72,.5),(6.5,70,.5),(7,74,1),(8,72,.75),(8.75,72,.25),(9,76,1),(10,74,.5),(10.5,76,.5),(11,79,1),(12,81,2)]
AULD=[(-1,69,1),(0,74,1.5),(1.5,74,.5),(2,74,1),(3,78,1),(4,76,1.5),(5.5,74,.5),(6,76,1),(7,78,1),(8,74,1.5),(9.5,74,.5),(10,78,1),(11,81,1),(12,83,3),(15,83,1),
 (16,81,1.5),(17.5,78,.5),(18,78,1),(19,74,1),(20,76,1.5),(21.5,74,.5),(22,76,1),(23,78,1),(24,74,1.5),(25.5,71,.5),(26,71,1),(27,69,1),(28,74,3),(31,83,1),
 (32,81,1.5),(33.5,78,.5),(34,78,1),(35,74,1),(36,76,1.5),(37.5,74,.5),(38,76,1),(39,83,1),(40,81,1.5),(41.5,78,.5),(42,78,1),(43,81,1),(44,83,3),(47,86,1),
 (48,81,1.5),(49.5,78,.5),(50,78,1),(51,74,1),(52,76,1.5),(53.5,74,.5),(54,76,1),(55,78,1),(56,74,1.5),(57.5,71,.5),(58,71,1),(59,69,1)]
AULD_CH=[D_,A_,D_,G_,D_,A_,G_,D_]*2
LUCK=[(0,81,1),(1,83,.5),(1.5,81,.5),(2,78,1),(3,76,.5),(3.5,78,.5),(4,81,1.5),(5.5,83,.5),(6,86,2),(8,88,1),(9,86,.5),(9.5,83,.5),(10,81,1),(11,78,.5),(11.5,81,.5),(12,76,1.5),(13.5,78,.5),(14,74,2),
 (16,74,.5),(16.5,76,.5),(17,78,1),(18,81,1),(19,78,.5),(19.5,76,.5),(20,83,1.5),(21.5,86,.5),(22,83,.5),(22.5,81,.5),(23,78,1),(24,76,1),(25,78,.5),(25.5,81,.5),(26,83,1),(27,88,.5),(27.5,86,.5),(28,86,3)]

# ======== the last ten seconds: no music, only the crowd and one deep hit for every number
x=recording('crowd');add('fx',-10.5,x,.95,0,.08)
murmur=recording('cheer')[:,:n_(9)][:,::-1];k=np.arange(murmur.shape[1])/murmur.shape[1];add('fx',-9.2,filt(murmur*(.25+.75*k**2)*np.clip((1-k)*9/.25,0,1),5000),.16)
low=recording('cheer')[:,:n_(5)];k=np.arange(low.shape[1])/low.shape[1];add('fx',-12,filt(low*np.sin(np.pi*k)**.7,3000),.09)
for i in range(10):add('drum',-10+i,drum(58),.42+.03*i,0,.25);add('fx',-10+i,boom(1.3,40),.28+.025*i)
# ======== midnight: the hit, the crowd, and the theme with the 2027
hit(0,.8);add('fx',0,boom(3.4,30),.4);fall(1.2,.3);cheer(1.3,9,.45);add('fx',.6,crackers(5),.14,.35,.25);sky(.4,3,.45,.26);sky(3,15.5,1.1,.19)
for nn in(50,57,62,66,69,74):play('horn',0,HORN if nn<70 else BRASS,nn,1.85,118);play('high',0,TREMOLO,nn+12,1.95,100);play('choir',0,CHOIR,nn+(12 if nn<60 else 0),1.95,110)
for nn in(26,38,45):play('trombone',0,TUBA if nn<40 else TROMBONE,nn,1.85,118);play('low',0,BASS,max(28,nn),1.9,110)
for nn in(74,78,81):play('trumpet',0,TRUMPET,nn,1.7,112)
add('bass',0,filt(supersaw(38,1.95,.01,.1),450),.36);swell(2,1.4)
hit(2,.9);band(2,28,HERO_CH,5);sing(2,upto(HERO2,28),112);sing(2,upto(HERO2,28),88,'violin');sing(10,after(HERO2,16,28),104,'trumpet');hit(10,.6);cheer(9.8,4,.20);swell(16)
# ======== the three cities
for i,T in enumerate(CITIES):
    hit(T,.95);swoosh(T-.9);sky(T+.5,T+6.6,1.0,.20);cheer(T+.1,3.4,.22)
    band(T,14,([Dm,Bb,C_,D_],[Dm,Bb,C_,A_],[D_,Bb,C_,D_])[i],(3,4,5)[i],4,(3,4,4)[i])
    if i<2:sing(T,CALL,108,'horn');sing(T,CALL,96,'trumpet') if i else None
    else:sing(T,upto(HERO,14),112);sing(T,upto(HERO,14),98,'trumpet');sing(T,upto(HERO,14),90,'violin')
swell(37,1.5)
# ======== the zodiac: lion dance drums and gongs join the orchestra
LION=[(0,1),(.5,.55),(1,.9),(1.25,.5),(1.5,.8),(2,1),(2.5,.6),(2.75,.6),(3,.95),(3.25,.6),(3.5,.75),(3.75,.6)];CYM=(0,1,1.5,2,3,3.5)
def lion(T0,beats,g=1,cym=1):
    for b0 in range(0,beats,4):
        for b,v in LION:
            if b0+b<beats:add('drum',T0+(b0+b)*B,drum(84 if v>.7 else 118),.42*v*g,(-.12,.2)[v<.7],.2);play('perc',T0+(b0+b)*B,TAIKO,48 if v>.7 else 57,.4,70+40*v*g)
        for b in CYM:
            if b0+b<beats:add('drum',T0+(b0+b)*B,cymbal(.4 if b in(0,2) else .15),.12*g*cym,.3,.15)
        for b in(.75,1.75,2.25,3.75):
            if b0+b<beats:add('drum',T0+(b0+b)*B,rim(),.11*g,-.4,.2)
hit(WHEEL,.8);add('fx',WHEEL,gong(6),.42,0,.3);band(WHEEL,16,[BM,G_,EM,A_],2,4,0);lion(WHEEL+1,14)
for k in range(1,13):add('fx',WHEEL+(HORSE-WHEEL)*(1-(1-k/12)**(1/4)),rim(),.30,(-1)**k*.5,.3)      # the wheel clicks past each animal, slower and slower
sing(WHEEL+1,upto(LUCK,14),96,'zither')
hit(HORSE,.7);add('fx',HORSE,gong(4,110),.30,0,.3);band(HORSE,9,[BM,G_],3,4,0);lion(HORSE,9,.9);sing(HORSE,upto(LUCK,8),104,'flute');sing(HORSE,upto(LUCK,8),92,'horn',-12)
swell(GOAT,1.25);hit(GOAT,1);add('fx',GOAT,gong(5,98),.38,0,.3);cheer(GOAT,3.6,.26);add('fx',GOAT+.1,crackers(3.4),.11,-.4,.25)
band(GOAT,10,[D_,G_,A_],5,4,0);lion(GOAT,10,.9);sing(GOAT,upto(HERO,4),112);sing(GOAT+2,[(0,79,1.5),(1.5,78,.5),(2,74,1),(3,76,1),(4,81,2)],112);sing(GOAT+2,[(0,79,1.5),(1.5,78,.5),(2,74,1),(3,76,1),(4,81,2)],98,'trumpet');rise(HEAD,2.4,.3)
hit(HEAD,.9);add('fx',HEAD,swirl(2.6),.13,0,.4);add('fx',HEAD+2.7,gong(5,82),.30,0,.3);add('fx',HEAD+2,crackers(3),.09,.5,.25)
LUCK_CH=[D_,BM,G_,EM,BM,G_,A_,D_];band(HEAD,16,LUCK_CH,3,4,0);band(HEAD+8,16,LUCK_CH[4:],4,4,0);band(HEAD+16,7,[BM,A_],5,4,0);lion(HEAD,38,.85,.8)
sing(HEAD,LUCK,100,'flute');sing(HEAD,LUCK,92,'zither');sing(HEAD+8,after(LUCK,16),84,'violin',-12)
sing(HEAD,[(4,71,4),(8,74,2),(10,71,2),(12,67,4),(16,71,2),(18,74,2),(20,74,2),(22,71,2),(24,69,2),(26,73,2),(28,74,4)],92)
sing(HEAD+16,[(0,78,1.5),(1.5,76,.5),(2,74,2),(4,76,1),(5,78,1),(6,81,1)],110);swell(DUO-.5,1)
# ======== Globe and Huawei: one call from each side, together at the logos. Damped guitars and a ticking hat creep in under the orchestra
hit(DUO,.8);add('fx',DUO+.2,whoosh(2.4),.35,-.6,.3);add('fx',DUO+.5,whoosh(2.4),.35,.6,.3);DUO_CH=[Bb,C_,A_];band(DUO,12,DUO_CH,3,4,2)
for i in range(3):guitars(DUO+2*i,4,DUO_CH[i:],'mute',4,(58,78,98)[i])
kit(DUO+1,10,'tick')
sing(DUO,[(0,65,1.5),(1.5,70,.5),(2,74,2),(4,67,1.5),(5.5,72,.5),(6,76,2),(8,69,1),(9,73,1),(10,76,1),(11,79,1)],106)
sing(DUO,[(2,77,1),(3,74,1),(6,79,1),(7,76,1),(8,81,1),(9,79,1),(10,81,1),(11,85,1)],100,'trumpet');swell(LOGOS,2.5);fill(LOGOS)
LOGO_CH=[D_,Bb,C_,D_,A_]
hit(LOGOS,1.2);fall(LOGOS,.3);cheer(LOGOS,6,.36);sky(LOGOS+.4,WISHES-1,1.3,.18,.6);band(LOGOS,20,LOGO_CH,5,4,0);guitars(LOGOS,20,LOGO_CH,'ring');kit(LOGOS,20,'half')
for who,v in(('horn',114),('trumpet',100),('violin',90)):sing(LOGOS,upto(HERO,14),v,who);sing(LOGOS+7,[(0,78,1),(1,79,1)],v,who);sing(LOGOS+8,[(0,81,1.9)],v,who)
solo(LOGOS+8,[(0,81,1.5),(1.5,79,.5),(2,76,1),(3,73,1)],104)                       # the lead guitar answers for the first time
# ======== the well wishes: Auld Lang Syne as a rock ballad, from one guitar to the whole band
for i in range(4):
    T=WISHES+8*i;add('fx',T-.3,swirl(1.8),.09,0,.4)
    if i:swoosh(T-.8,.3);hit(T,.25+.15*i)
band(WISHES,16,AULD_CH,1,4,0);band(WISHES+8,16,AULD_CH[4:],2,4,0);band(WISHES+16,16,AULD_CH,4,4,0);LASTBARS=[D_,A_,G_,A_];band(WISHES+24,16,LASTBARS,5,4,0)
v1,v2,c1,c2=[[x for x in AULD if a<=x[0]<b] for a,b in((-1,15),(15,31),(31,47),(47,60))];c2+=[(60,76,1),(61,79,1),(62,81,1),(63,85,1)]      # the last bar runs up into the finale
for b in range(32):                                          # the clean guitar picks the chords
    r0,ns=AULD_CH[b//4]
    for q in(0,1):play('clean',WISHES+(b+q/2)*B,ELECTRIC,((r0 if r0>=38 else r0+12),ns[0]-12 if ns[0]-12>r0 else ns[0],ns[1],ns[2],ns[0]+12,ns[2],ns[1],ns[0])[(b*2+q)%8],1.1,92)
solo(WISHES,v1,86);sing(WISHES,v1,80,'softhorn');solo(WISHES,v2,98);sing(WISHES,v2,88,'violin',-12);sing(WISHES,v2,92,'softhorn')
kit(WISHES+8,14,'tick');guitars(WISHES+8,16,AULD_CH[4:],'mute',4,80);fill(WISHES+16)
guitars(WISHES+16,16,AULD_CH,'ring');kit(WISHES+16,16,'half');solo(WISHES,c1,108);sing(WISHES,c1,98,'violin');sing(WISHES,c1,100,'horn');fill(WISHES+24)
guitars(WISHES+24,16,LASTBARS,'drive');kit(WISHES+24,14,'full');solo(WISHES,c2,114);sing(WISHES,c2,100,'violin');sing(WISHES,c2,106,'horn')
cheer(WISHES+16,4,.18);cheer(WISHES+24,4,.20);swell(FINALE,2,120);fill(FINALE)
# ======== finale: the theme once more, rock band and orchestra together, as large as it gets
hit(FINALE,1.3);add('fx',FINALE,boom(3.2,32),.45);fall(FINALE,.35);cheer(FINALE,9,.45);add('fx',FINALE+.3,crackers(6),.13,-.3,.25);sky(FINALE+.5,LAST,.7,.21);sky(LAST+.3,END-1.8,.8,.20)
FIN_CH=HERO_CH+[Bb,C_];band(FINALE,40,FIN_CH,5,4,0);guitars(FINALE,16,FIN_CH,'drive');guitars(FINALE+8,24,FIN_CH[4:],'run',4,110);kit(FINALE,14,'full');fill(FINALE+8);kit(FINALE+8,14,'double');fill(FINALE+16);kit(FINALE+16,6,'double');fill(LAST)
CLOSE=[(0,82,2),(2,77,1),(3,82,1),(4,84,2),(6,79,1),(7,84,1)]
for who,v in(('horn',118),('trumpet',98),('violin',92),('choir',100)):sing(FINALE,HERO2,v,who);sing(FINALE+16,CLOSE,v,who,-12 if who in('horn','choir') else 0)
solo(FINALE,HERO2,116,0,FIN_CH);solo(FINALE+16,CLOSE,118,0,FIN_CH[8:])
for T in(FINALE+8,FINALE+16):hit(T,.7);cheer(T,4.5,.22)
swell(LAST,2,120);hit(LAST,1.3);fall(LAST,.35);add('fx',LAST,gong(5.5,73),.25,0,.3);cheer(LAST,6,.42);add('fx',LAST+.3,crackers(3),.10,.4,.25)
for i in range(3):                                            # three last blows, then the long chord
    T=LAST+(0,.75,1)[i];l=(.6,.2,4)[i]
    if i:strike(T,118);play('perc',T,KIT,49,2.5,110)
    play('kit',T,ROCKKIT,(49,57,49)[i],3,122);play('kit',T,ROCKKIT,36,.3,122);play('kit',T,ROCKKIT,40,.3,118);guitars(T,1 if i<2 else 8,[D_],'ring',1 if i<2 else 8,116);play('lead',T,ELECTRIC,86 if i>1 else 81,l,116);play('twin',T,ELECTRIC,78 if i>1 else 74,l,110)
    for nn in(50,57,62,66,69,74):play('horn',T,HORN if nn<70 else BRASS,nn,l,116);play('choir',T,CHOIR,nn+(12 if nn<60 else 0),l,112);play('high',T,TREMOLO,nn+12,l,104)
    for nn in(26,38,45):play('trombone',T,TUBA if nn<40 else TROMBONE,nn,l,118);play('low',T,BASS,max(28,nn),l,112)
    for nn in(74,78,81,86):play('trumpet',T,TRUMPET,nn,l,110)
add('bass',LAST+1,filt(supersaw(26,4.5,.01,3.5),420),.4)
for j,nn in enumerate((74,78,81,86,90,93)):add('fx',LAST+1.8+j*.13,bell(nn,2.6),.11,(j-2.5)*.3,.6)

# the picture splits open onto the dashboard: the launch page's sound for it, under the last chord
SPLIT=END-3;rise(SPLIT+.5,2,.30);add('fx',SPLIT+.1,power(1.1,70,900),.25,0,.4);add('fx',SPLIT+.35,whoosh(2.2),.70,0,.4);hit(SPLIT+.5,.45)
for j,nn in enumerate((74,78,81,86,90,93)):add('fx',SPLIT+1.0+j*.11,bell(nn,1.8),.15,(j-2.5)*.3,.5)

perform()
if os.environ.get('SCORE'):raise SystemExit
write=subprocess.run;subprocess.run=lambda *a,**k:0             # finish() only mixes here
t=np.arange(m.b['fx'].shape[1])/SR-PRE;m.b['fx']*=1+.20*np.clip((t-WISHES-.6)/1.5,0,1)*np.clip((WISHES+15.6-t)/2,0,1)          # the quiet verse, a little closer
y=finish(m,[],'show',1.3)
write(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','libmp3lame','-b:a','128k',f'{out}/show.mp3'],input=y.T.astype('<f4').tobytes(),check=True)
print('show.mp3',y.shape[1]/SR,'s')
