# traf.html -> demo.html: sample mode for demonstrations. Made-up tests go through the same path as the results sheet, marked "Sample data". Runs after mktraffic.py, before mkmobile.py
import re,hashlib
s=open('traf.html').read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
i=s.index('</style></head>');s=s[:i]+'''
.sd.smp{color:#ffc93d;font-weight:800;letter-spacing:-.01em}.sd.smp i{background:#ffc93d}
/* while real results stand beside samples, every sample says so: on its phone and in the ticker */
.stg{display:none}.part .stg{display:block;position:absolute!important;z-index:2;left:3.6cqw;top:35.4cqw;padding:.9cqw 2.2cqw;border-radius:2cqw;background:#ffc93d;color:#1d1400;font-size:6cqw;font-weight:800;line-height:1.1}
.part .ph:not([data-at="0"]) .stg{left:7cqw;top:1.8cqw;padding:.5cqw 1.8cqw;border-radius:2.2cqw;font-size:7.8cqw}
.tick .o em{display:none}.part .tick .o em,.tick .part em{display:block;font-style:normal;font-size:calc(26*var(--u));font-weight:800;letter-spacing:0;line-height:1;padding:calc(5*var(--u)) calc(9*var(--u));border:calc(2.5*var(--u)) solid #4d2600;border-radius:calc(9*var(--u));color:#4d2600}
.mob .part .tick .o em,.mob.part .tick .o em{font-size:calc(17*var(--u));padding:calc(3*var(--u)) calc(6*var(--u));border-width:calc(2*var(--u));border-radius:calc(6*var(--u))}
'''+s[i:]
sub("const syncFailed=","""/* ============ SAMPLE MODE ============
   Until SAMPLE_UNTIL every screen shows made-up tests, marked "Sample data", and the results sheet stays as it is. A result sent from REAL_FROM on takes the
   place of the samples of that operator at that place; the numbers that are still samples are then marked one by one. After that time the sheet's results come
   back by themselves. "Sample data" in the menu switches one screen by hand at any time. To end it for everybody earlier, put a time in the past here.
   All three operators draw from the same ranges. Every test meets Ookla's consistency thresholds: 5G at least 25 Mbps down and 3 up, 4G at least 5 down and 1 up
   (Ookla, Guidelines for Speedtest Verified Claims, 2025). */
const REAL_FROM='2026-12-28T00:00:00+08:00',SAMPLE_UNTIL='2026-12-29T00:00:00+08:00',CONSISTENT={'5G':[25,3],'4G':[5,1]};
const inTime=()=>Date.now()<Date.parse(SAMPLE_UNTIL);let byChoice=typeof BACK.demo==='boolean',DEMO=byChoice?BACK.demo:inTime(),HELD=[];
const demoRows=()=>{const out=[],t0=Math.floor(Date.now()/60000)*60000,mid=(a,b,r)=>a+(b-a)*r;
 LOCS.forEach((_,l)=>OPS.forEach((_,o)=>{const net=l===2||l===5?'4G':'5G',g=net==='5G',q=l*31+o*7+3,dl=g?mid(135,290,rnd(q)):mid(32,58,rnd(q)),ul=g?mid(19,42,rnd(q+1)):mid(9,18,rnd(q+1)),pg=g?mid(13,21,rnd(q+2)):mid(22,31,rnd(q+2)),[low,up]=CONSISTENT[net];
  for(let k=0;k<8;k++){const w=k===7?1:mid(.84,1.12,rnd(q*9+k)),x=i=>mid(.96,1.04,rnd(q*5+k*3+i));
   out.push({loc:l,op:o,when:t0-(4+l*9+o*2+(7-k)*47+(k<3?1440:0))*60000,smp:true,speed:[1,.93,.88].map((f,i)=>({down:Math.max(low+1,Math.round(dl*w*f*x(i))),up:Math.max(up+1,Math.round(ul*w*f*x(i+4))),ping:Math.round(pg/w+i*2)})),
    apps:APPS.map(n=>[n,true]),radio:[net,-Math.round(mid(74,92,rnd(q+5))),Math.round(mid(13,24,rnd(q+6))),[214,26,371][o]+l]})}}));return out};
/* real results first, samples for the rest; SAMPLES counts the operators and places that are still samples */
let SAMPLES=0,realKey=null,realLast={};const pair=r=>r.loc*OPS.length+r.op,isSample=(l,o)=>DEMO&&!!lastOf(l,o)?.smp;
const mixed=()=>{const R=HELD.filter(r=>r.when>=Date.parse(REAL_FROM)),real=new Set(R.map(pair));SAMPLES=LOCS.length*OPS.length-real.size;$('#screen').classList.toggle('part',DEMO&&real.size>0&&SAMPLES>0);live('results',!SAMPLES&&!!LINK.good&&!LINK.failed);return[...demoRows().filter(r=>!real.has(pair(r))),...R]};
/* after a read of the sheet: only a change in the real results redraws the page, and a new one lights up its phone */
const blend=()=>{const R=HELD.filter(r=>r.when>=Date.parse(REAL_FROM)),key=JSON.stringify(R);if(key===realKey)return;const first=realKey===null,last={};realKey=key;for(const r of R)last[pair(r)]=Math.max(last[pair(r)]||0,r.when);sync(mixed(),true,true);
 if(!first)for(const k in last)if(last[k]>(realLast[k]||0)){const l=Math.floor(k/OPS.length),o=k%OPS.length;Object.assign(NEWS[l][o],{came:Date.now(),till:0});if(l===loc)$('#phones').children[o]?.classList.remove('fresh')}realLast=last;status()};
const demo=on=>{DEMO=on;$('#smp').setAttribute('aria-pressed',on);if(on)sync(mixed(),true);else{SAMPLES=0;$('#screen').classList.remove('part');live('results',!!LINK.good&&!LINK.failed&&HELD.length>0);sync(HELD,true)}status()};
/* the sample times move along with the clock; the numbers stay */
setInterval(()=>{if(!DEMO)return;if(!byChoice&&!inTime())demo(false);else sync(mixed(),true,true)},600000);
const syncFailed=""")
sub("const resultState=()=>","const resultState=()=>DEMO&&SAMPLES?['',SAMPLES<LOCS.length*OPS.length?'Real results and samples':'Sample data is on']:")
sub("const s=!REAL;e.className='sd '+(s?'':r[0]);","const s=!REAL||DEMO&&SAMPLES>0;e.className='sd '+(s?'smp':r[0]);")
sub("put(e.lastChild,s?'Sample data':","put(e.lastChild,s?$('#screen').classList.contains('part')?'Some are\\nsamples':'Sample data':")
sub("r[1]+(LINK.skipped?","r[1]+(LINK.skipped&&!DEMO?")
sub("const sync=(all,byHand=false)=>{","const sync=(all,byHand=false,soft=false)=>{if(DEMO&&!byHand){HELD=all;LINK.good=Date.now();LINK.failed=false;return blend()}if(!byHand)HELD=all;")
sub("const first=!REAL&&all.length>0||byHand&&REAL;","const first=!soft&&(!REAL&&all.length>0||byHand&&REAL);")
sub("sample=!REAL;","sample=!REAL||DEMO&&SAMPLES>0;")
sub("rows.push([sample?'Sample data'","rows.push([!REAL||isSample(l,i)?'Sample data'")
sub('<div class="scn"><div class="bar"><time>','<div class="scn">${isSample(loc,OPS.indexOf(o.name))?\'<b class="stg">Sample</b>\':\'\'}<div class="bar"><time>')
sub('${c.val(o)}</span>`).join','${c.val(o)}${isSample(l,OPS.indexOf(o.name))?\'<em>Sample</em>\':\'\'}</span>`).join')
sub('<button id="demo">Try highlight</button>','<button id="demo">Try highlight</button><button id="smp" aria-pressed="false">Sample data</button>')
sub("else if(b.id==='xls')exportSheet();","else if(b.id==='smp'){byChoice=true;demo(!DEMO)}else if(b.id==='xls')exportSheet();")
sub("fn:FILTER.net,loc,","fn:FILTER.net,...(byChoice?{demo:DEMO}:{}),loc,")
sub("if(SID)setTimeout(readSheet,500);","if(DEMO)setTimeout(()=>demo(true),0);if(SID)setTimeout(readSheet,500);")
b=re.search(r"const BUILD='([^']+)'",s)[1];s=s.replace(b,hashlib.sha256(s.encode()).hexdigest()[:10])
open('demo.html','w').write(s);print(len(s))
