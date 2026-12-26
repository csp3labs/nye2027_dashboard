# the live chat on the ASEAN chat sheet, from a start date on. python3 mkchatsheet.py : sheet.html -> cs.html
s=open('sheet.html').read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
sub("   While CHAT_SHEET is empty, messages stay on this device. */\nconst CHAT_SHEET='';","""   While CHAT_SHEET is empty, messages stay on this device.
   CHAT_FROM: messages before this day are left out (the sheet still holds the ones from the ASEAN event).
   Raise it to start the event with an empty chat; nothing in the sheet has to be deleted. */
const CHAT_SHEET='https://docs.google.com/spreadsheets/d/1YbHNlI6rLVHBzKwyXyyah4JXAbrd6B-IFjp2IxnGkzE/edit',CHAT_FROM='2026-12-01';""")
# claude.ai: read through the viewer's connector
sub("const sheet=async tab=>{try{","""const inClaude=()=>!!window.claude?.use;
const viaConnector=async tab=>{const m=await window.claude.use('mcp');if(!m)throw new Error('no connector');const r=await m.callTool('Google Sheets','get_values',{spreadsheetId:LIVE,range:`'${tab}'!A1:D9999`});let p=r.payload??r;if(typeof p==='string')p=JSON.parse(p);if(!Array.isArray(p?.values)){const c=r.content?.find(c=>c.type==='text');p=c?JSON.parse(c.text):p}if(!Array.isArray(p?.values))throw new Error('no values');return p.values};
/* Google leaves out a message that is only a number ("2027"): the full export has it */
const NUM={};let numAt='';const numbers=async rows=>{const gap=rows.filter(r=>r[0]&&r[1]&&!r[2]&&!r[3]&&current(r[0])),k=gap.map(r=>r[0]+r[1]).join();if(k&&k!==numAt&&!inClaude())try{const r=await fetch(`https://docs.google.com/spreadsheets/d/${LIVE}/export?format=csv&gid=${CHAT_GID}&_=${Date.now()}`,{cache:'no-store'}),t=await r.text();if(r.ok&&!/^\\s*</.test(t)){numAt=k;for(const x of csv(t))if(x[2])NUM[x[0]+'|'+x[1]]=x[2]}}catch{}for(const r of gap)r[2]=NUM[r[0]+'|'+r[1]]||'';return rows};
const current=ts=>{const m=ts.match(/^(\\d{1,2})\\/(\\d{1,2})\\/(\\d{4})/);return!m||`${m[3]}-${pad(+m[1])}-${pad(+m[2])}`>=CHAT_FROM};
const sheet=async tab=>{if(inClaude())return viaConnector(tab);try{""")
sub("CHAT_FROM='2026-12-01';","CHAT_FROM='2026-12-26',CHAT_GID='1098661574';")
sub("for(const r of(await sheet(CFG.tab||'Form Responses 1')).slice(1)){","for(const r of await numbers((await sheet(CFG.tab||'Form Responses 1')).slice(1))){")
sub("if(!ts||!text||hide)continue;","if(!ts||!text||hide||!current(ts))continue;")
# claude.ai cannot send to the form
sub("showChat();loadChat();setInterval(loadChat,3000);","if(LIVE&&inClaude()){for(const q of[who,txt,$('#ctg'),...$('#qrx').children])q.disabled=true;txt.placeholder='Read only here'}\nshowChat();loadChat();setInterval(loadChat,LIVE&&inClaude()?15000:3000);")
open('cs.html','w').write(s);print(len(s))
