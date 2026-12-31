# in.html -> out.html: the video panel shows a camera of this PC (a camera, an HDMI capture device or the OBS virtual camera). Runs after mkinsight.py: python3 mkvideo.py insight.html video.html
import re,sys,hashlib
s=open(sys.argv[1]).read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
i=s.index('</style></head>');s=s[:i]+'''
/* ---- live video ---- */
.video video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;border-radius:inherit;display:none}.video.on video{display:block}.video.on>:is(svg,b,span){visibility:hidden}
.video iframe{position:absolute;inset:0;width:100%;height:100%;border:0;border-radius:inherit;background:#000}.video.link:has(iframe)>:is(svg,b,span){visibility:hidden}.fbv{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;overflow:hidden;border-radius:inherit}.fbv iframe{position:static;border-radius:0}.video:not(.link) .fbv{opacity:0;pointer-events:none}.video.link .fbv{background:#000}
.vlk{display:flex;gap:calc(10*var(--u));margin-top:calc(12*var(--u))}.vlk[hidden],.mob .vlk{display:none}.vlk input{flex:1;min-width:0;height:calc(52*var(--u));padding:0 calc(18*var(--u));border:calc(2*var(--u)) solid var(--blue);border-radius:calc(26*var(--u));background:#0a1238;color:#fff;font:500 calc(22*var(--u)) 'Red Hat Display',sans-serif}
.vlk input::placeholder{color:var(--soft);opacity:1}
.drawer{overflow-y:auto}.vpick{margin-top:calc(12*var(--u))}.vpick:empty{display:none}.mob :is(#cam,#vl,.vpick){display:none}
.video.bn{background:#040a20}.video.bn.fit video{object-fit:contain}
/* phones: a button below the picture opens the live on Facebook, for phones on which Facebook's player does not start */
.fbo{display:none}.mob .video.fbk{aspect-ratio:auto;height:calc(377*var(--u));padding-bottom:calc(80*var(--u))}.mob .video.fbk>:is(iframe,.fbv){height:calc(100% - 80*var(--u));border-radius:0}
.mob .video.fbk .fbo{position:absolute;left:0;right:0;bottom:0;height:calc(80*var(--u));display:flex;align-items:center;justify-content:center;gap:calc(12*var(--u));background:#1666e0;color:#fff;font-size:calc(29*var(--u));font-weight:700;text-decoration:none;z-index:2}.mob .video.fbk .fbo:active{background:#0f4fb4}.fbo svg{width:calc(28*var(--u))!important;height:calc(28*var(--u))!important}
'''+s[i:]
sub('<b>Video feed</b><span>Live video plays here</span>','<b>Video feed</b><span id="vt">Live video plays here</span><video id="vd" muted autoplay playsinline></video><a class="fbo" id="fbo" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#fff" stroke="none" d="M6 3.500v17l14-8.500z"/></svg>Watch on Facebook</a>')
sub('<button id="full" aria-pressed="false">Full screen</button>','<button id="full" aria-pressed="false">Full screen</button><button id="cam" aria-pressed="false">Live video</button><button id="vl" aria-pressed="false">Video link</button>')
sub('<div class="hid" id="hid" hidden>','<div class="vlk" id="vk" hidden><input id="vi" type="url" placeholder="Paste a video link" aria-label="Video link" autocomplete="off" spellcheck="false"><div class="opt"><button id="vs">Show</button></div></div><div class="hid" id="hid" hidden>')
sub('<h4>Results and picture</h4>','<div class="opt vpick" id="vp"></div><h4>Results and picture</h4>')
sub("/* the dashboard as it looks at this moment,","""/* ============ LIVE VIDEO ============
   "Live video" in the menu puts a camera of this PC into the video panel: a camera, an HDMI capture device or the OBS virtual camera, which can show a meeting
   window. Only this screen shows it; the picture is not sent anywhere and has no sound. The choice stays in this browser, so the video comes back by itself after
   a reload, as long as the browser may use the camera without asking. A video that stops is tried again every 5 seconds. Other visitors never see a question. */
/* VIDEO_LINK: a video that every visitor sees: a Facebook live (the address with /videos/ in it), a YouTube link, a direct .m3u8 or .mp4 address, or a viewing page that allows being shown inside another page. It is public here, so only a link that may be public.
   "Video link" in the menu shows a link on this screen only; it is kept in this browser. "Live video" (a camera) goes before both */
const VIDEO_LINK='';
/* BANNER: what the panel plays without a link and without a camera: the NYE 2027 motion graphics banner, a file beside the page, silent, over and over. When it cannot be
   loaded the panel shows its placeholder. A browser that will not start it, or a device set to show less motion, gets the finished banner as a still picture */
const BANNER='banner.mp4',BANNER_STILL=12;
try{if(/facebook\\.com|fb\\.watch/i.test(localStorage.getItem('nye_video')||''))localStorage.removeItem('nye_video')}catch{} /* the Facebook live has ended (1 January 2027) */
const bannerFit=()=>{const t=$('.video');t.classList.toggle('fit',Math.abs(t.clientWidth/t.clientHeight-16/9)>.25)};new ResizeObserver(bannerFit).observe($('.video'));
const playBanner=()=>{const v=$('#vd'),tile=$('.video'),still=()=>{v.pause();v.currentTime=BANNER_STILL};v.onerror=()=>{v.onerror=null;v.removeAttribute('src');tile.classList.remove('bn');videoState('','Live video plays here');linkTry=setTimeout(showLink,60000)};
 v.loop=true;v.muted=true;v.src=BANNER;tile.classList.add('bn');bannerFit();v.play().then(()=>{if(matchMedia('(prefers-reduced-motion:reduce)').matches)still()},()=>{if(v.getAttribute('src')===BANNER&&!v.error)still()});videoState('ok','');return true};
const linkNow=()=>{try{return localStorage.getItem('nye_video')||VIDEO_LINK}catch{return VIDEO_LINK}};
const frameOf=u=>{const y=/(?:youtu\.be\/|youtube(?:-nocookie)?\.com\/(?:watch\?(?:.*&)?v=|live\/|embed\/|shorts\/))([\w-]{11})/.exec(u);return y?`https://www.youtube-nocookie.com/embed/${y[1]}?autoplay=1&mute=1&playsinline=1`:u};
/* the address of a Facebook video as Facebook's player wants it; '' for a short link, which it does not take */
const fbUrl=u=>{if(!/^https:\\/\\/(?:[\\w-]+\\.)?(?:facebook\\.com|fb\\.watch)\\/(?!plugins\\/)/i.test(u))return null;/* a /plugins/ address (Facebook's embed code) is shown as it is */const v=/facebook\\.com\\/(?:watch\\/?(?:live\\/?)?|video\\.php)\\?(?:.*&)?v=(\\d+)/i.exec(u)||/facebook\\.com\\/[^?#]+\\/videos\\/(?:[^\\/?#]+\\/)?(\\d+)/i.exec(u);return!v?'':/\\/videos\\//i.test(u)?u.split(/[?#]/)[0].replace(/\\/\\/[\\w-]+\\.facebook/i,'//www.facebook'):'https://www.facebook.com/video.php?v='+v[1]};
/* Facebook's own player, silent at first because browsers only start a silent video by themselves; a visitor turns the sound on in the player. It is shown while it plays.
   Until the live starts, and when Facebook cannot be reached, the panel shows its placeholder and tries again every FB_TRY ms. After the end the placeholder stays: trying again would
   play the recording, and a new live has a new address anyway. Facebook does not start videos by itself on phones, so there the player is shown at once and the visitor taps it, or the button below it */
const FB_TRY=60000,FB_SHOW=10000;let fbReady=null,fbTurn=0;
const fbLoad=()=>fbReady||=new Promise((ok,no)=>{window.fbAsyncInit=()=>{FB.init({xfbml:false,version:'v24.0'});ok()};const e=document.createElement('script');e.src='https://connect.facebook.net/en_US/sdk.js';e.crossOrigin='anonymous';e.onerror=()=>{e.remove();fbReady=null;no()};document.head.append(e)});
const fbShow=href=>{let ended=false;const tile=$('.video'),turn=++fbTurn,id='fb'+turn,mine=()=>turn===fbTurn,shown=on=>{videoState(on?'ok':'',on?'':'Live video plays here');tile.classList.remove('on');tile.classList.toggle('link',on)},wait=()=>{clearTimeout(linkTry);linkTry=setTimeout(showLink,FB_TRY)};
 if(mob()||matchMedia('(pointer:coarse)').matches&&Math.min(screen.width,screen.height)<600){/* phones: Facebook's plain embed, without our script around it, so that a tap goes to the player alone */
  const f=document.createElement('iframe');f.title='Live video';f.allow='autoplay; clipboard-write; encrypted-media; picture-in-picture; web-share; fullscreen';f.allowFullscreen=true;f.src='https://www.facebook.com/plugins/video.php?'+new URLSearchParams({href,show_text:'false',autoplay:'true',mute:'1',allowfullscreen:'true',width:Math.max(220,Math.floor(tile.clientWidth))});tile.insertBefore(f,$('#vd'));return shown(true)}
 shown(false);wait();
 fbLoad().then(()=>{if(!mine())return;const box=document.createElement('div'),d=document.createElement('div');box.className='fbv';d.className='fb-video';d.id=id;Object.assign(d.dataset,{href,autoplay:'true',allowfullscreen:'true',showText:'false',width:Math.max(220,Math.floor(Math.min(tile.clientWidth,tile.clientHeight*16/9)))});box.append(d);tile.insertBefore(box,$('#vd'));
  const ready=m=>{if(m.type!=='video'||m.id!==id)return;FB.Event.unsubscribe('xfbml.ready',ready);if(!mine())return;const p=m.instance,on=(e,f)=>p.subscribe(e,()=>mine()&&f());
   on('startedPlaying',()=>{clearTimeout(linkTry);shown(true)});on('paused',()=>clearTimeout(linkTry));on('startedBuffering',()=>{if(tile.classList.contains('link'))wait()});on('finishedBuffering',()=>{if(tile.classList.contains('link'))clearTimeout(linkTry)});
   on('finishedPlaying',()=>{ended=true;clearTimeout(linkTry);shown(false)});on('error',()=>{ended=true;shown(false);wait()});
   if(mob()||matchMedia('(pointer:coarse)').matches){clearTimeout(linkTry);shown(true)}p.mute();p.play()};
  FB.Event.subscribe('xfbml.ready',ready);FB.XFBML.parse(box);
  /* a player that is there but does not start by itself, or does not report it: shown anyway, so that the visitor can press play */
  setTimeout(()=>{if(mine()&&!ended&&box.querySelector('iframe')&&!tile.classList.contains('link')){clearTimeout(linkTry);shown(true)}},FB_SHOW)},()=>{})};
let linkTry=0;
const showLink=()=>{clearTimeout(linkTry);const u=linkNow(),tile=$('.video'),v=$('#vd');fbTurn++;tile.querySelector('.fbv')?.remove();tile.querySelector('iframe')?.remove();tile.classList.remove('link','fbk','bn');if(v.getAttribute('src')){v.onerror=null;v.removeAttribute('src');v.load();tile.classList.remove('on')}$('#vl').setAttribute('aria-pressed',!!u&&!VIDEO.want);if(VIDEO.want)return false;if(!u&&BANNER)return playBanner();if(!/^https:\/\//i.test(u))return false;
 if(/\.(m3u8|mp4|webm)(\?|#|$)/i.test(u)){const again=()=>{videoState('bad','The video cannot play. Trying again');linkTry=setTimeout(showLink,10000)};v.onerror=again;v.loop=/\.(mp4|webm)/i.test(u);v.src=u;v.play().then(()=>videoState('ok',''),()=>{});return true}
 const fb=fbUrl(u);if(fb!==null){if(!fb)return false;$('#fbo').href=fb;tile.classList.add('fbk');fbShow(fb);return true}
 const f=document.createElement('iframe');f.title='Live video';f.allow='autoplay; fullscreen; encrypted-media; picture-in-picture';f.referrerPolicy='strict-origin-when-cross-origin';f.src=frameOf(u);tile.insertBefore(f,v);videoState('ok','');tile.classList.remove('on');tile.classList.add('link');return true};
const VIDEO={name:(()=>{try{return localStorage.getItem('nye_cam')||''}catch{return''}})(),stream:null,busy:false,want:false,due:0};
const cameras=async()=>(await navigator.mediaDevices.enumerateDevices()).filter(d=>d.kind==='videoinput');
const videoState=(k,t)=>{LINK.video=k;live('video',k!=='bad');put($('#vt'),t);$('.video').classList.toggle('on',k==='ok');$('#cam').setAttribute('aria-pressed',VIDEO.want);status()};
const letGo=()=>{VIDEO.stream?.getTracks().forEach(t=>{t.onended=t.onmute=t.onunmute=null;t.stop()});VIDEO.stream=null;$('#vd').srcObject=null};
const videoPick=async()=>{const box=$('#vp');if(!VIDEO.want||!VIDEO.stream)return box.replaceChildren();const L=await cameras();box.replaceChildren(...(L.length<2?[]:L.map(d=>{const b=document.createElement('button');b.textContent=d.label.replace(/ \\([0-9a-f]{4}:[0-9a-f]{4}\\)$/,'');b.dataset.cam=d.label;b.setAttribute('aria-pressed',d.label===VIDEO.name);return b})))};
/* asked: the person pressed the button, so the browser may ask for the camera */
const startVideo=async asked=>{if(VIDEO.busy)return;VIDEO.busy=true;try{
  if(!navigator.mediaDevices?.getUserMedia)throw Object.assign(new Error,{name:'NoCamera'});
  letGo();let L=await cameras();const known=L.some(d=>d.label);if(!known){if(!asked)throw Object.assign(new Error,{name:'NotAllowedError'});(await navigator.mediaDevices.getUserMedia({video:true})).getTracks().forEach(t=>t.stop());L=await cameras()}
  const d=L.find(d=>d.label===VIDEO.name)||(VIDEO.name?null:L.find(d=>/obs/i.test(d.label))||L[0]);if(!d)throw Object.assign(new Error,{name:'NotFoundError'});
  const st=await navigator.mediaDevices.getUserMedia({audio:false,video:{deviceId:{exact:d.deviceId},width:{ideal:1920},height:{ideal:1080}}});if(!VIDEO.want){st.getTracks().forEach(t=>t.stop());return}
  VIDEO.stream=st;VIDEO.name=d.label;try{localStorage.setItem('nye_cam',d.label)}catch{}
  const t=st.getVideoTracks()[0],v=$('#vd');t.onended=()=>{letGo();VIDEO.due=Date.now()+1000;videoState('bad','The video stopped')};t.onmute=()=>videoState('bad','No picture from the camera');t.onunmute=()=>videoState('ok','');
  v.srcObject=st;await v.play().catch(()=>{});videoState('ok','')
 }catch(e){VIDEO.due=Date.now()+5000;if(e.name==='NotAllowedError')VIDEO.want=false;videoState('bad',{NotAllowedError:'Press Live video in the menu',NotFoundError:'The camera is not connected',NotReadableError:'Another app is using the camera',NoCamera:'This view cannot use a camera'}[e.name]||'The video cannot start');if(asked&&e.name==='NotAllowedError')toast('Allow the camera for this page in the browser.',7000)}
 finally{VIDEO.busy=false;videoPick()}};
const video=on=>{VIDEO.want=on;if(on){showLink();startVideo(true)}else{VIDEO.name='';try{localStorage.removeItem('nye_cam')}catch{}letGo();videoState('','Live video plays here');videoPick();showLink()}};
setInterval(()=>{if(VIDEO.want&&!VIDEO.stream&&Date.now()>VIDEO.due)startVideo(false)},1000);
if(VIDEO.name&&!mob()){VIDEO.want=true;setTimeout(()=>startVideo(false),0)}else setTimeout(showLink,0);
/* the dashboard as it looks at this moment,""")
sub("if(e.tagName==='INPUT')twin[i].setAttribute('value',e.value)});","if(e.tagName==='INPUT')twin[i].setAttribute('value',e.value);if(e.tagName==='VIDEO'&&e.videoWidth&&(VIDEO.stream||e.getAttribute('src')===BANNER&&/^http/.test(location.protocol))){const c=document.createElement('canvas'),p=document.createElement('img');c.width=e.videoWidth;c.height=e.videoHeight;c.getContext('2d').drawImage(e,0,0);p.src=c.toDataURL('image/jpeg',.9);p.style.cssText='position:absolute;inset:0;width:100%;height:100%;object-fit:cover;border-radius:inherit';twin[i].replaceWith(p)}});")
sub("else if(b.id==='xls')exportSheet();","else if(b.id==='cam')video(!VIDEO.want);else if(b.id==='vl'){const k=$('#vk');k.hidden=!k.hidden;if(!k.hidden){$('#vi').value=linkNow();$('#vs').textContent='Show';$('#vi').focus()}}else if(b.id==='vs'){const u=$('#vi').value.trim();if(u&&!/^https:\/\/\S+$/i.test(u))toast('The link must start with https://',6000);else if(fbUrl(u)==='')toast('Open the video on Facebook and copy the address that has /videos/ in it.',8000);else{try{u?localStorage.setItem('nye_video',u):localStorage.removeItem('nye_video')}catch{}$('#vk').hidden=true;if(VIDEO.want)video(false);else if(!showLink())videoState('','Live video plays here')}}else if(b.dataset.cam){VIDEO.name=b.dataset.cam;VIDEO.want=true;startVideo(true)}else if(b.id==='xls')exportSheet();")
sub("copy.querySelectorAll('script,.drawer,.toast,.cards,.hb')","copy.querySelectorAll('script,.drawer,.toast,.cards,.hb,.video iframe,.fbv')")
b=re.search(r"const BUILD='([^']+)'",s)[1];s=s.replace(b,hashlib.sha256(s.encode()).hexdigest()[:10])
open(sys.argv[2],'w').write(s);print(len(s))
