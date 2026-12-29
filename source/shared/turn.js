/* Phones only (the launch page and the celebration): sideways the page goes full screen, upright a small button suggests turning the phone. Nothing here runs on a computer or
   projector, and nothing touches the show or its sound. Inside another page (the dashboard starts the celebration in a frame) the outer page looks after full screen.
   Browsers allow full screen without a tap only at the moment the phone is turned (Chrome and Samsung Internet do). Otherwise the start button does it, or a button that shows for a while */
(()=>{const so=screen.orientation,h=document.documentElement,go=document.getElementById('go');if(!PHONE||self!==top||!so)return;
const can=document.fullscreenEnabled,css=document.createElement('style'),b=document.createElement('button');
css.textContent=`.turn{position:fixed;z-index:60;left:50%;translate:-50% 0;display:flex;align-items:center;gap:10px;min-height:46px;padding:8px 20px;border:2px solid #d9c4ff;border-radius:99px;background:rgba(75,35,175,.94);color:#fff;font:700 16px/1.15 "Red Hat Display",sans-serif;white-space:nowrap;box-shadow:0 6px 30px rgba(3,7,20,.7)}
.turn[hidden]{display:none}.turn svg{flex:none;width:26px;height:26px}.turn.up{top:calc(50vh + 715*var(--u))}.turn:not(.up){bottom:16vh}
@media(prefers-reduced-motion:no-preference){.turn.up svg{animation:turn 3.2s ease-in-out infinite}}@keyframes turn{0%,22%{rotate:0deg}48%,82%{rotate:90deg}100%{rotate:0deg}}`;document.head.append(css);
b.className='turn';b.hidden=true;document.body.append(b);
const ICON={up:'<rect x="7" y="2" width="12" height="22" rx="2.6"/><path d="M11.5 20.5h3"/>',side:'<path d="M3 9V3h6M17 3h6v6M23 17v6h-6M9 23H3v-6"/>'};
let waiting=true,mine=false,timer=0;
const side=()=>innerWidth>innerHeight,full=()=>!!document.fullscreenElement;
/* on: may a button be shown now. Upright: only until the show starts. Sideways: only while the show runs, for ms after a turn; before that the start button does it */
const offer=(on,ms)=>{clearTimeout(timer);const s=side();b.hidden=!on||full()||(s?!can||waiting:!waiting);if(b.hidden)return;b.classList.toggle('up',!s);
 b.innerHTML=`<svg viewBox="0 0 26 26" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">${ICON[s?'side':'up']}</svg>${s?'Full screen':can?'Turn sideways for full screen':'Turn sideways for a bigger picture'}`;if(ms)timer=setTimeout(offer,ms,false)};
const enter=()=>can?h.requestFullscreen({navigationUI:'hide'}).then(()=>{mine=true;offer(false)},()=>offer(true,9000)):Promise.resolve();
so.addEventListener('change',()=>{if(so.type.startsWith('landscape')){if(!full())enter()}else if(mine&&full())document.exitFullscreen().catch(()=>{})});
addEventListener('resize',()=>offer(waiting||!b.hidden,waiting?0:9000));
document.addEventListener('fullscreenchange',()=>{if(!full())mine=false;offer(waiting)});
/* a tap on the suggestion turns the picture itself, also when the phone's own turning is switched off */
b.addEventListener('click',()=>{const s=side();enter().then(()=>{if(!s&&full())return so.lock?.('landscape')}).catch(()=>{})});
go?.addEventListener('click',()=>{waiting=false;offer(false);if(side()&&!full())enter()});offer(true)})();
