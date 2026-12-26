# every open screen follows the newest hosted version: brand.html -> live.html
import hashlib
s=open('brand.html').read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
sub("let loc=0,front=0,timer=0,scope=-1;","""/* what was on screen before a refresh, so the new version carries on from there */
const BACK=(()=>{try{const v=JSON.parse(sessionStorage.getItem('nye_view')||'null');sessionStorage.removeItem('nye_view');return v&&Date.now()-v.t<120000?v:{}}catch{return{}}})(),pick=(v,a,b,d)=>Number.isInteger(v)&&v>=a&&v<=b?v:d;
let loc=pick(BACK.loc,0,LOCS.length-1,0),front=pick(BACK.front,0,2,0),timer=0,scope=pick(BACK.scope,-1,AREAS.length-1,-1);""")
sub("areas();draw();setInterval(tick,1000);auto(true);","areas();draw();setInterval(tick,1000);auto(BACK.auto!==false);")
sub("let at=0,made=0,move=null,run=true;","let at=pick(BACK.at,0,FEED.length-1,0),made=at,move=null,run=BACK.run!==false;$('#run').setAttribute('aria-pressed',run);")
sub("document.fonts.ready.then(crawl);\n}","""document.fonts.ready.then(crawl);
if(BACK.chat===false)$('#sch').click();if(typeof BACK.draft==='string')$('#ctt').value=BACK.draft;if(BACK.name)$('#ctn').value=String(BACK.name);

/* ============ NEW VERSIONS ============
   A hosted page looks for a newer copy of itself every CHECK milliseconds and reloads when the page has changed.
   Nothing to set up: publishing a new index.html is enough. It is off for a page opened as a file or shown inside another page, except our own launch page. */
const BUILD='@BUILD@',CHECK=60000;
if(/^https?:$/.test(location.protocol)&&OWN){
 let mark=null,base=null,typed=0,due='';
 const bare=()=>{const u=new URL(location.href);u.searchParams.delete('v');u.hash='';return u},fresh=()=>{const u=bare();u.searchParams.set('_',Date.now());return u.href},wait=ms=>new Promise(r=>setTimeout(r,ms));
 const sum=t=>{let h=0;for(let i=0;i<t.length;i++)h=(h*31+t.charCodeAt(i))|0;return h+':'+t.length};
 /* the headers are enough to see whether anything changed; the page itself is read only then */
 const head=async()=>{const r=await fetch(fresh(),{method:'HEAD',cache:'no-store'});if(!r.ok)throw 0;return['etag','last-modified'].map(k=>r.headers.get(k)||'').join('|')};
 const read=async()=>{const r=await fetch(fresh(),{cache:'no-store'});if(!r.ok)throw 0;const t=await r.text();if(!t.includes('id="screen"')||!/<\\/html>\\s*$/.test(t))throw 0;return{sum:sum(t),build:(t.match(/const BUILD='([^']+)'/)||[])[1]||''}};
 addEventListener('input',()=>{typed=Date.now()},true);
 /* not while someone types, and not around midnight */
 const busy=()=>{const m=MIDNIGHT-Date.now();return Date.now()-typed<20000||(m<120000&&m>-120000)};
 const reload=()=>{const on=$('.chat').classList.contains('off');try{sessionStorage.setItem('nye_view',JSON.stringify({t:Date.now(),loc,front,scope,auto:!!timer,run,at,chat:!on,draft:$('#ctt').value,name:$('#ctn').value}));sessionStorage.setItem('nye_new',due+'@'+Date.now())}catch{}const u=bare();u.searchParams.set('v',Date.now());location.replace(u.href)};
 /* if the host still sends the old page after a reload, the same version is tried again only after five minutes */
 const tried=()=>{try{const[k,t]=(sessionStorage.getItem('nye_new')||'').split('@');return k===due&&Date.now()-t<300000}catch{return false}};
 const check=async()=>{try{const h=await head();if(due||base===null||h!==mark||h==='|'){const n=await read();if(base===null&&n.build===BUILD)base=n.sum;if(n.sum===base)due='';else{due=n.sum;if(!tried()){await wait(Math.random()*3000);while(busy())await wait(5000);return reload()}}mark=h}}catch{}setTimeout(check,CHECK)};
 setTimeout(check,3000)}
}""")
# the kickoff page (launch.html) shows the dashboard in a frame with id "dash": that counts as the page itself
sub("const pageUrl=()=>{","""/* true when this page stands on its own, or inside our own launch page on the same host */
const OWN=(()=>{if(self===top)return true;try{return parent===top&&parent.document.getElementById('dash')?.contentWindow===self}catch{return false}})();
const pageUrl=()=>{""")
sub("return self===top&&/^https?:$/.test(l.protocol)","return OWN&&/^https?:$/.test(l.protocol)")
s=s.replace('@BUILD@',hashlib.sha256(s.encode()).hexdigest()[:10])
open('live.html','w').write(s);print(len(s),s[s.index("const BUILD='"):][:26])
