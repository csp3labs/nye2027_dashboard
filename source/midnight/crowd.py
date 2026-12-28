# the crowd of the midnight show: many computer voices, each shouting in its own way and place. It is run once; music.py uses the two recordings it makes.
# python3 crowd.py <work folder> sound  -> sound/crowd.flac (ten to one, then Happy New Year; begins at COUNT seconds before midnight) and sound/cheer.flac
# The voices are made with Kokoro-82M (Apache 2.0, free to use), so nobody's recording is in it. Needs in the work folder kokoro-v1.0.int8.onnx and voices-v1.0.bin from
# https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0, and: pip install kokoro-onnx scipy soundfile. The first run takes some minutes to speak the words
import sys,os,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample,fftconvolve
work,out=sys.argv[1:3];SR=44100;VS=24000;COUNT=10.5;rng=np.random.default_rng(2027)
WORDS='Ten Nine Eight Seven Six Five Four Three Two One'.split()+['Happy New Year'];YELLS=(('woo','Wooooo!'),('yeah','Yeaaah!'),('hey','Heeey!'))
OTHERS='ef_dora em_alex em_santa ff_siwis hf_alpha hm_omega if_sara im_nicola pf_dora pm_alex'.split()
def speak():
    from kokoro_onnx import Kokoro
    k=None
    for kind,words in(('raw',[(w.replace(' ','_'),w+'!',.85 if ' ' in w else .8) for w in WORDS]),('yell',[(n,t,.7 if n=='hey' else .6) for n,t in YELLS])):
        for v in names:
            f=f'{work}/{kind}_{v}.npz'
            if os.path.exists(f) or kind=='yell' and v in OTHERS:continue
            k=k or Kokoro(work+'/kokoro-v1.0.int8.onnx',work+'/voices-v1.0.bin')
            np.savez(f,**{n:k.create(t,voice=v,speed=s,lang='en-gb' if v[0]=='b' else 'en-us')[0].astype('f4') for n,t,s in words})
# af_nicole whispers and am_echo is hard to understand, so they are not in the crowd
names=[v for v in sorted(np.load(work+'/voices-v1.0.bin').files) if v[0] in'ab' and v not in('af_nicole','am_echo')]+OTHERS;speak()
LEADERS='am_michael am_adam am_puck af_heart af_bella bm_george bf_emma af_sarah'.split()
def filt(x,f,kind='low',o=2):return sosfilt(butter(o,f,kind,fs=SR,output='sos'),x,axis=-1)
def trim(a):
    e=np.convolve(a*a,np.ones(480)/480,'same');w=np.where(e>e.max()*.012)[0];return a[w[0]:w[-1]]
def shout(a,pitch,longest):
    """someone shouting: higher, sharper and pressed against the limit of the voice"""
    n=len(a)/VS/pitch;n=min(n,longest);x=resample(a,int(n*SR));x/=abs(x).max()+1e-9;x=filt(x,140,'high')
    x=x+1.5*filt(x,[900,3400],'band',1);x=np.tanh(3.2*x/np.sqrt((x**2).mean())*.35);k=np.minimum(np.arange(len(x))/200,1)*np.minimum((len(x)-np.arange(len(x)))/1300,1);return x*k
def place(y,x,at,g,far,p):
    x=filt(x,9000-6300*far);i=int(at*SR);e=min(len(x),y.shape[1]-i);y[0,i:i+e]+=x[:e]*g*np.cos((p+1)*np.pi/4);y[1,i:i+e]+=x[:e]*g*np.sin((p+1)*np.pi/4)
ir=np.stack([filt(rng.normal(size=int(1.6*SR)),5200)*np.exp(-np.arange(int(1.6*SR))/SR*4.6) for _ in 'lr']);ir/=np.sqrt((ir**2).sum(1,keepdims=True))
def air(y,wet):return y+wet*np.stack([fftconvolve(c,i)[:y.shape[1]] for c,i in zip(y,ir)])
people=[]                                                    # each voice comes back as three people: their pitch, place, distance and how late they shout
for v in names:
    z=np.load(f'{work}/raw_{v}.npz');z={k:trim(z[k]) for k in z.files}
    for _ in range(4):people.append((z,rng.uniform(1.0,1.22),rng.uniform(-1,1),rng.random()**.7,rng.normal(0,.022)))
y=np.zeros((2,int((COUNT+4)*SR)))
for i,w in enumerate(WORDS):
    joining=.55+.45*min(1,i/6)                               # more people join in as it goes on
    for z,p,side,far,late in people:
        if rng.random()>joining:continue
        x=shout(z[w.replace(' ','_')],p*(1+.012*i+rng.normal(0,.015)),.78 if i<10 else 1.35);place(y,x,COUNT-10+i+.05+max(-.045,late+rng.normal(0,.018)+.045*far),(1-.78*far)*(.75+.03*i),far,side)
    for v in LEADERS:                                        # a few close, clear voices carry the words
        x=shout(trim(np.load(f'{work}/raw_{v}.npz')[w.replace(' ','_')]),1.06+.01*i,.78 if i<10 else 1.35);x=x+1.2*filt(x,3500,'high');place(y,x,COUNT-10+i+.05,1.9,0,rng.uniform(-.5,.5))
y=air(y,.22);y/=abs(y).max()*1.02;sf.write(out+'/crowd.flac',np.tanh(1.5*y.T)/np.tanh(1.5)*.95,SR)
D=11;y=np.zeros((2,D*SR))
for v in names:
    if v in OTHERS:continue
    z=np.load(f'{work}/yell_{v}.npz')
    for _ in range(9):
        x=shout(trim(z[rng.choice(['woo','woo','yeah','yeah','hey'])]),rng.uniform(1.05,1.5),2.4);far=rng.random()**.6;place(y,x,rng.random()**1.5*(D-2.6),1-.8*far,far,rng.uniform(-1,1))
t=np.arange(D*SR)/SR;hands=np.zeros_like(y)
for _ in range(2600):
    n=int(.02*SR);place(hands,filt(rng.normal(size=n),[900,5200],'band')*np.exp(-np.arange(n)/SR*260),rng.random()*(D-.1),rng.uniform(.1,.6),0,rng.uniform(-1,1))
y=air(y+hands*1.4,.5)*np.clip((D-t)/6,0,1);y/=abs(y).max();sf.write(out+'/cheer.flac',np.tanh(1.4*y.T)/np.tanh(1.4)*.9,SR)
