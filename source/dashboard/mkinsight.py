# in.html -> out.html: the ticker takes turns between speed test results and insights from the traffic and user totals. Runs after mkfirst.py
# Use: python3 mkinsight.py first.html insight.html
import re,sys,hashlib
s=open(sys.argv[1]).read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
i=s.index('</style></head>');s=s[:i]+'''
/* ---- traffic and user insights in the ticker ---- */
.tick .tr{color:#1a1033;gap:calc(14*var(--u))}.tick .tr small{font-size:.6em;font-weight:700;letter-spacing:-.01em}.tick .tr i{font-style:normal;font-size:.76em;font-weight:800;letter-spacing:-.02em;color:#4d2600}
.tick .tr u{text-decoration:none;color:#fff;background:#5420c4;border-radius:calc(12*var(--u));padding:calc(9*var(--u)) calc(16*var(--u));font-size:.66em;font-weight:800;letter-spacing:0;line-height:1}
.mob .tick .tr u{padding:calc(5*var(--u)) calc(9*var(--u));border-radius:calc(7*var(--u))}.mob .tick .part em{font-size:calc(17*var(--u));padding:calc(3*var(--u)) calc(6*var(--u));border-width:calc(2*var(--u));border-radius:calc(6*var(--u))}
'''+s[i:]
# ---- the busiest site of each group, from the "Top" tab of the same sheet
sub("const readTotals=async()=>{try{takeTotals(await totalsTab());","""/* the "Top" tab: Time, Area, Top site, Site traffic GB and, once the tool writes them, Top site users, Site users. The newest time of each group is kept, but one that counts both 4G and 5G goes before a newer one with only one of them; without the tab nothing is said about sites */
const TOP={};const takeTop=t=>{const H=t[0].map(h=>String(h).trim().toLowerCase()),c=n=>H.indexOf(n),T=c('time'),A=c('area'),N=c('counted'),K=[[c('top site'),c('site traffic gb')],[c('top site users'),c('site users')]];if(T<0||A<0)return;
 for(const r of t.slice(1)){const m=/^(20\\d\\d-\\d\\d-\\d\\d)[ T](\\d\\d:\\d\\d)/.exec(String(r[T]??'').trim()),g=String(r[A]??'').trim();if(!m||!TF_GROUPS.flat().includes(g))continue;const at=Date.parse(m[1]+'T'+m[2]+':00+08:00');
  K.forEach(([n,v],k)=>{const name=String(r[n]??'').trim().replace(/[<>&"]/g,''),x=+String(r[v]??'').replace(/,/g,'');const of=k||N<0?'':String(r[N]??'').trim(),old=TOP[g]?.[k],both=of.includes('+');if(n>=0&&v>=0&&name&&x>0&&!(old&&(both===old.both||at-old.at>3*STEP?old.at>at:old.both)))(TOP[g]??=[])[k]={at,name,x,both,of}})}};
const readTotals=async()=>{totalsTab('Top').then(takeTop,()=>{});try{takeTotals(await totalsTab());""")
sub("const totalsTab=async()=>{","const totalsTab=async(tab='Totals')=>{")
sub("""range:"'Totals'!A1:G2500\"""","""range:`'${tab}'!A1:I2500`""");sub("gviz/tq?sheet=Totals&","gviz/tq?sheet=${tab}&");sub("const cb='tf'+Date.now()","const cb='tf'+tab+Date.now()")
# ---- the insights
sub("let at=pick(BACK.at,","""/* INSIGHTS: after the results of each main location comes one insight about that location: users, then traffic, then the busiest site, in turns.
   Only good news and plain facts: a zero, a missing value or a sudden drop (under DROP of the usual level of the hour before) is left out, and the peak is shown alone. A rise over the last hour is told, a fall is not.
   Every number has its time, with the day when it is not from today. New high: the highest so far, after at least HISTORY values. During the event it counts from TF_START on, also past midnight; for the trial data from 6 AM of its day. The peak counts from the same time */
const DROP=.7,HISTORY=12,THEMES=[['Users',2,3,''],['Traffic',0,1,'GB']];
const dayStart=t=>!TF_TRIAL?TF_START:Math.floor((t+2*36e5)/864e5)*864e5-2*36e5,fresh=()=>now()-TF.end<=TF_LATE||TF_TRIAL&&tfDay.format(TF.end)===tfDay.format(now()),NEW=()=>'New high'+(tfDay.format(TF.end)===tfDay.format(dayStart(TF.end))?' today':'');
const factsOf=(g,k)=>{const v=[...TF.by[g]?.[k]||[]].filter(x=>x[1]>0&&x[0]<=TF.end&&x[0]>=dayStart(TF.end)).sort((a,b)=>a[0]-b[0]);if(!v.length)return null;const[t,n]=v.at(-1),p=v[peakOf(v)],w=v.filter(x=>x[0]>=t-12*STEP&&x[0]<t).map(x=>x[1]).sort((a,b)=>a-b),usual=w[w.length>>1],h=v.find(x=>x[0]===t-12*STEP)?.[1];
 const fine=TF.end-t<=4*STEP&&!(usual&&n<usual*DROP);return{t,n,fine,peak:p[1],at:p[0],rise:fine&&fresh()&&h&&n>h*1.01?Math.round((n/h-1)*100):0,high:fine&&fresh()&&v.length>=HISTORY&&p[0]===t}};
const saidAt=t=>(tfDay.format(t)===tfDay.format(now())?'':tfDay.format(t)+', ')+clockH(t),amount=(n,u)=>tidy(n,u)+(u?` <small>${u}</small>`:''),bit=h=>`<span class="o tr">${h}</span>`,trialTag=()=>TF_TRIAL?'<span class="o part"><em>Trial data</em></span>':'';
const factText=(net,q,u)=>!q?'':bit(`<i>${net}</i>`+(q.high?`${amount(q.n,u)}<u>${NEW()}</u>`:(q.fine&&tidy(q.n,u)!==tidy(q.peak,u)?`${amount(q.n,u)}${q.t===TF.end?'':`<i>as of ${saidAt(q.t)}</i>`}<i>, peak</i>`:'<i>peak</i>')+`${amount(q.peak,u)}<i>as of ${saidAt(q.at)}</i>`)+(q.high&&q.t!==TF.end?`<i>as of ${saidAt(q.t)}</i>`:'')+(q.rise?`<i>+${q.rise}% in an hour</i>`:''));
const insight=(g,k)=>{if(k<2){const[name,a,b,u]=THEMES[k],q=()=>[factsOf(g,a),factsOf(g,b)];return{logo:'',get tag(){const l=q().filter(x=>x?.fine);return`${name}${l.length?`<small>${saidAt(Math.max(...l.map(x=>x.t)))}</small>`:''}`},title:g,on:()=>!TF_SAMPLE&&q().some(Boolean),body:()=>{const[x,y]=q();return factText('4G',x,u)+factText('5G',y,u)+trialTag()}}}
 const l=()=>[0,1].map(i=>TOP[g]?.[i]).map(x=>x&&x.at>=dayStart(TF.end)&&TF.end-x.at<=12*STEP?x:null);return{logo:'',get tag(){const e=l().filter(Boolean);return`Busiest site<small>${e.length?saidAt(Math.max(...e.map(x=>x.at))):''}</small>`},title:g,on:()=>!TF_SAMPLE&&l().some(Boolean),body:()=>{const[x,y]=l();return(y?bit(`<i>Most 4G users</i>${y.name}<i>${tidy(y.x,'')}</i>`):'')+(x?bit(`<i>Most ${x.both||!x.of?'':x.of+' '}traffic</i>${x.name}<i>${tidy(x.x,'GB')} GB</i>`):'')+trialTag()}}};
{const n=LOCS.length,cut=ORDER.map((l,i)=>i+1===n||areaOf(ORDER[i+1])!==areaOf(l)?i:-1).filter(i=>i>=0),out=[];let turn=0;FEED.forEach((f,i)=>{out.push(f);const c=cut.indexOf(i%n);if(c<0)return;const a=areaOf(ORDER[i%n]),k=(i/n|0)%3;for(const g of TF_GROUPS[a])out.push(insight(g,k),...(k===2?[Object.assign(insight(g,(i/n|0)%2),{spare:g})]:[]))});
 for(const f of out)if(f.spare){const on=f.on,top=insight(f.spare,2);f.on=()=>on()&&!top.on()} /* while there is no busiest site to tell, its turn goes to users or traffic */
 FEED.splice(0,FEED.length,...out)}
/* a new high goes next in the ticker, once for every 5-minute value: users before traffic, three at most */
const HIGH=FEED.push({logo:'',tag:'',title:'',on:()=>false,body:()=>''})-1;let highAt=0,highDue=false;
const watchHighs=()=>{if(TF_SAMPLE||TF.end===highAt)return;highAt=TF.end;highDue=false;if(!fresh())return;
 const L=[2,3,0,1].flatMap(k=>TF_GROUPS.flat().map(g=>({g,k,...factsOf(g,k)}))).filter(q=>q.high&&q.t===TF.end).slice(0,3);if(!L.length)return;highDue=true;
 Object.assign(FEED[HIGH],{tag:`${NEW()}<small>${saidAt(highAt)}</small>`,title:'Users and traffic',body:()=>L.map(q=>bit(`<u>${NEW()}</u>${q.g}<i>${q.k%2?'5G':'4G'} ${q.k<2?'traffic':'users'}</i>${amount(q.n,q.k<2?'GB':'')}`)).join('')+trialTag()})};
setInterval(watchHighs,5000);
let at=pick(BACK.at,""")
sub("const add=()=>{for(","const add=()=>{if(highDue&&rail.firstChild){highDue=false;const d=document.createElement('div');d.className='it';d.n=HIGH;d.innerHTML=`<i class=\"mk\">${PIN}</i>${FEED[HIGH].body()}`;return rail.append(d)}for(")
sub("at=rail.firstChild.n;box(FEED[at]);","const shown=rail.firstChild.n;if(shown!==HIGH)at=shown;box(FEED[shown]);")
sub('aria-label="Latest results from all test spots"','aria-label="Latest results from all test spots, and traffic and user highlights"')
b=re.search(r"const BUILD='([^']+)'",s)[1];s=s.replace(b,hashlib.sha256(s.encode()).hexdigest()[:10])
open(sys.argv[2],'w').write(s);print(len(s))
