# traf.html -> demo.html: sample mode for demonstrations. Made-up tests go through the same path as the results sheet, marked "Sample data". Runs after mktraffic.py, before mkmobile.py
import re,hashlib
s=open('traf.html').read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
i=s.index('</style></head>');s=s[:i]+'''
.sd.smp{color:#ffc93d;font-weight:800;letter-spacing:-.01em}.sd.smp i{background:#ffc93d}
'''+s[i:]
sub("const syncFailed=","""/* ============ SAMPLE MODE ============
   Until SAMPLE_UNTIL every screen shows made-up tests, marked "Sample data", and the results sheet stays as it is. After that time the sheet's results come
   back by themselves. "Sample data" in the menu switches one screen by hand at any time. To end it for everybody earlier, put a time in the past here.
   All three operators draw from the same ranges. Every test meets Ookla's consistency thresholds: 5G at least 25 Mbps down and 3 up, 4G at least 5 down and 1 up
   (Ookla, Guidelines for Speedtest Verified Claims, 2025). */
const SAMPLE_UNTIL='2026-12-29T00:00:00+08:00',CONSISTENT={'5G':[25,3],'4G':[5,1]};
const inTime=()=>Date.now()<Date.parse(SAMPLE_UNTIL);let byChoice=typeof BACK.demo==='boolean',DEMO=byChoice?BACK.demo:inTime(),HELD=[];
const demoRows=()=>{const out=[],t0=Math.floor(Date.now()/60000)*60000,mid=(a,b,r)=>a+(b-a)*r;
 LOCS.forEach((_,l)=>OPS.forEach((_,o)=>{const net=l===2||l===5?'4G':'5G',g=net==='5G',q=l*31+o*7+3,dl=g?mid(135,290,rnd(q)):mid(32,58,rnd(q)),ul=g?mid(19,42,rnd(q+1)):mid(9,18,rnd(q+1)),pg=g?mid(13,21,rnd(q+2)):mid(22,31,rnd(q+2)),[low,up]=CONSISTENT[net];
  for(let k=0;k<8;k++){const w=k===7?1:mid(.84,1.12,rnd(q*9+k)),x=i=>mid(.96,1.04,rnd(q*5+k*3+i));
   out.push({loc:l,op:o,when:t0-(4+l*9+o*2+(7-k)*47+(k<3?1440:0))*60000,speed:[1,.93,.88].map((f,i)=>({down:Math.max(low+1,Math.round(dl*w*f*x(i))),up:Math.max(up+1,Math.round(ul*w*f*x(i+4))),ping:Math.round(pg/w+i*2)})),
    apps:APPS.map(n=>[n,true]),radio:[net,-Math.round(mid(74,92,rnd(q+5))),Math.round(mid(13,24,rnd(q+6))),[214,26,371][o]+l]})}}));return out};
const demo=on=>{DEMO=on;$('#smp').setAttribute('aria-pressed',on);live('results',!on&&!!LINK.good&&!LINK.failed&&HELD.length>0);sync(on?demoRows():HELD,true);status()};
/* the sample times move along with the clock; the numbers stay */
setInterval(()=>{if(!DEMO)return;if(!byChoice&&!inTime())demo(false);else sync(demoRows(),true,true)},600000);
const syncFailed=""")
sub("const resultState=()=>","const resultState=()=>DEMO?['','Sample data is on']:")
sub("const s=!REAL;e.className='sd '+(s?'':r[0]);","const s=!REAL||DEMO;e.className='sd '+(s?'smp':r[0]);")
sub("r[1]+(LINK.skipped?","r[1]+(LINK.skipped&&!DEMO?")
sub("const sync=(all,byHand=false)=>{","const sync=(all,byHand=false,soft=false)=>{if(DEMO&&!byHand){HELD=all;LINK.good=Date.now();LINK.failed=false;return}if(!byHand)HELD=all;")
sub("const first=!REAL&&all.length>0||byHand&&REAL;","const first=!soft&&(!REAL&&all.length>0||byHand&&REAL);")
sub("sample=!REAL;","sample=!REAL||DEMO;")
sub('<button id="demo">Try highlight</button>','<button id="demo">Try highlight</button><button id="smp" aria-pressed="false">Sample data</button>')
sub("else if(b.id==='xls')exportSheet();","else if(b.id==='smp'){byChoice=true;demo(!DEMO)}else if(b.id==='xls')exportSheet();")
sub("fn:FILTER.net,loc,","fn:FILTER.net,...(byChoice?{demo:DEMO}:{}),loc,")
sub("if(SID)setTimeout(readSheet,500);","if(DEMO)setTimeout(()=>demo(true),0);if(SID)setTimeout(readSheet,500);")
b=re.search(r"const BUILD='([^']+)'",s)[1];s=s.replace(b,hashlib.sha256(s.encode()).hexdigest()[:10])
open('demo.html','w').write(s);print(len(s))
