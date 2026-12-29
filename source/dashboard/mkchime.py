# avg.html -> chime.html: chimes for the last minute of the year in place of the single high beep. Runs after mkavg.py, before mkmobile.py
import re,hashlib,sys
s=open('avg.html').read()
STYLE=sys.argv[1] if len(sys.argv)>1 else 'bells' # 'bells' or 'tones'
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
sub("const beep=high=>{","""/* ============ LAST MINUTE CHIMES ============
   11:59:00 PM: a rising run that opens the last minute. Then the number of strikes counts the tens of seconds left: five at 11:59:10, four at :20,
   three at :30, two at :40, each group higher and louder than the one before. At 11:59:50 one deep strike, under the crowd that takes over.
   One note: [seconds after the mark, pitch in Hz, loudness, seconds it rings]. CHIME: 'bells' or 'tones' (electronic) */
const CHIME='"""+STYLE+"""',CALLS={60:[523.25,587.33,659.26,783.99,880,1046.5].map((f,i)=>[i*.17,f,i<5?.5:.8,i<5?.9:2.6]),
 50:[523.25,784,5,.6],40:[587.33,880,4,.68],30:[659.26,987.77,3,.78],20:[783.99,1174.66,2,.9],10:[[0,130.81,1,2.4],[0,261.63,.45,2]]};
const strikes=left=>{const c=CALLS[left];if(!c)return[];if(Array.isArray(c[0]))return c;const[f,top,n,v]=c;return Array.from({length:n},(_,i)=>i<n-1?[i*.3,f,v*.8,.8]:[i*.3,top,v,2.8])};
const chime=(c,out,t0,left)=>{const bus=c.createDynamicsCompressor();bus.threshold.value=-10;bus.ratio.value=6;bus.attack.value=.002;bus.connect(out);
 /* a bell: its overtones are not whole multiples, and the higher they are the sooner they fade */
 const P=CHIME==='bells'?[[1,1,1],[2,.55,.7],[2.76,.32,.42],[4.07,.2,.26],[5.4,.13,.16],[.5,.22,1]]:[[1,1,1],[2,.35,1],[3,.18,1]];
 for(const[at,f,v,ring]of strikes(left))for(const[k,a,d]of P){const o=c.createOscillator(),g=c.createGain(),t=t0+at,l=Math.max(.08,CHIME==='bells'?ring*d:Math.min(ring*.3,.7));o.frequency.value=f*k;
  g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(v*a*.4,t+.005);if(CHIME!=='bells')g.gain.setValueAtTime(v*a*.4,t+Math.min(.14,l*.6));g.gain.exponentialRampToValueAtTime(.0001,t+l);o.connect(g).connect(bus);o.start(t);o.stop(t+l+.05)}};
const strike=left=>{if(!SOUND.on)return;wakeSound();const c=SOUND.ctx;if(c?.state!=='running')return;chime(c,c.destination,c.currentTime+.02,left);SOUND.last=now()};
const beep=high=>{""")
sub("if(isMark(m)){beep(m<60);flash(m<60);break}","if(isMark(m)){m<=60?strike(m):beep();flash(m<60);break}")
b=re.search(r"const BUILD='([^']+)'",s)[1];s=s.replace(b,hashlib.sha256(s.encode()).hexdigest()[:10])
open('chime.html','w').write(s);print(len(s))
