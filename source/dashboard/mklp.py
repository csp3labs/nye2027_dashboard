# logo.html -> lp.html: "Launch page" in the menu. Runs last, after mkmenu.py <version> and mklogo.py
import re,hashlib
s=open('logo.html').read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
sub('<p class="note ver" id="ver"></p>','<h4>Kickoff</h4><div class="opt"><a id="lp" href="launch.html">Launch page</a></div><p class="note ver" id="ver"></p>')
s=re.sub(r'\.opt button(?=[^{}]*\{)',r'.opt :is(button,a)',s)
i=s.index('</style></head>');s=s[:i]+'.opt a{display:inline-flex;align-items:center;text-decoration:none;color:inherit;cursor:pointer}'+s[i:]
sub("/* ============ EXPORT ============ */","""/* ============ LAUNCH PAGE ============
   Inside the kickoff page this asks that page to start again. Alone, it opens launch.html from the same folder; on claude.ai the launch page has its own address */
const LAUNCH_PAGE='launch.html',LAUNCH_ONLINE='https://claude.ai/artifact/EMcBPa4DCUM812RgVTw6Nk';
{const a=$('#lp'),inside=self!==top&&window.name==='nye-launch',online=!inside&&!!window.claude?.use;
 a.href=online?LAUNCH_ONLINE:LAUNCH_PAGE;if(online){a.target='_blank';a.rel='noopener'}
 a.onclick=async e=>{if(online)return menu(false);e.preventDefault();menu(false);
  if(inside){parent.postMessage('nye:restart','*');setTimeout(()=>toast('Reload the page to start the launch again.',7000),3000);return}
  if(/^http/.test(location.protocol)){const r=await fetch(LAUNCH_PAGE,{method:'HEAD',cache:'no-store'}).catch(()=>null);if(!r?.ok){toast(r?'launch.html is not in the same folder as the dashboard.':'No connection. Try again.',7000);return}}
  location.href=LAUNCH_PAGE}}
/* ============ EXPORT ============ */""")
b=re.search(r"const BUILD='([^']+)'",s)[1];s=s.replace(b,hashlib.sha256(s.encode()).hexdigest()[:10])
open('lp.html','w').write(s);print(len(s))
