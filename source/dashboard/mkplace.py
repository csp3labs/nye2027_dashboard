# in.html -> out.html: the names of the two MOA test points with the place they stand at. Only the words on the page change: answers of the form are matched by "north" and "south", as before. Runs after mkvideo.py
import re,sys,hashlib
s=open(sys.argv[1]).read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
sub("'MOA North','MOA South','Makati Ave'",'\'MOA North (Biker\\\'s Cafe)\',\'MOA South (Giligan\\\'s)\',\'Makati Ave\'')
# the place goes on a line of its own under the name; only the name on the phone, whose first line has no room
sub("nameOf=l=>isAvg(l)?AREAS[areaOf(l)][0]:LOCS[l],","nameOf=l=>isAvg(l)?AREAS[areaOf(l)][0]:LOCS[l],shortOf=l=>nameOf(l).replace(/ \\(.*/,''),siteOf=l=>/\\((.*)\\)/.exec(nameOf(l))?.[1]||'',twoLines=n=>n.replace(/ \\((.*)\\)$/,'<small class=\"at\">$1</small>'),")
sub("$('#now').textContent=nameOf(loc)+(isAvg(loc)?' average':'')","$('#now').innerHTML=twoLines(nameOf(loc))+(isAvg(loc)?' average':'')")
sub("""aria-pressed="${l===loc}">${nameOf(l)}$""","""aria-pressed="${l===loc}">${twoLines(nameOf(l))}$""")
sub("""aria-pressed="${PICK.has(l)}">${LOCS[l]}</button>""","""aria-pressed="${PICK.has(l)}">${twoLines(LOCS[l])}</button>""")
sub("<span${nameOf(loc).length>12?' style=\"font-size:.86em\"':''}>${PIN}${nameOf(loc)}</span>","<span${shortOf(loc).length>12?' style=\"font-size:.86em\"':''}>${PIN}${shortOf(loc)}</span>")
sub('<span class="ar">${AREAS[a][0]}${regionOf(l)}</span><b class="sp1">${isAvg(l)?partName(a):LOCS[l]}</b>','${siteOf(l)?`<b class="sp1">${shortOf(l)}</b><span class="ar">${siteOf(l)}</span>`:`<span class="ar">${AREAS[a][0]}${regionOf(l)}</span><b class="sp1">${isAvg(l)?partName(a):LOCS[l]}</b>`}')
sub("<span>${name||LOCS[l]}</span>","<span>${name||twoLines(LOCS[l])}</span>")
sub('<b>${f.title}</b></div>`;if(!calm)','<b${/\\(/.test(f.title)?\' class="nm2"\':\'\'}>${twoLines(f.title)}</b></div>`;if(!calm)')
i=s.rindex('</style>');s=s[:i]+"""small.at{display:block;font-weight:500;letter-spacing:0;line-height:1.05}.now small.at{font-size:calc(27*var(--u));color:#c3d0ff}
.mp .cl .pt small.at{font-size:calc(21*var(--u));font-weight:600;text-align:center;margin-top:calc(2*var(--u))}.mob .mp .cl .pt small.at{font-size:calc(16*var(--u))}
.tick .lb b.nm2{font-size:calc(30*var(--u));line-height:.95}.tick .lb b.nm2 small.at{font-size:calc(20*var(--u));line-height:1}.tick .lb div:has(b.nm2)>p{font-size:calc(22*var(--u));line-height:1}
.mob .tick .lb b.nm2{font-size:calc(19*var(--u))}.mob .tick .lb b.nm2 small.at{display:none}.mob .tick .lb div:has(b.nm2)>p{font-size:calc(18*var(--u));line-height:inherit}
/* MOA North and South have their names over the sea, on the left of the pin like MOA Stage */
.mp .cl .pt:is([data-l="3"],[data-l="4"]) span,.mp .cl .pt:is([data-l="3"],[data-l="4"])[aria-pressed=true] span{bottom:auto;top:calc(-34*var(--u));translate:calc(-100% - 29*var(--u)) 0;padding-inline:calc(10*var(--u))}.mob .mp .cl .pt:is([data-l="3"],[data-l="4"]) span{top:calc(-26*var(--u))}
#fLoc small.at{font-size:calc(17*var(--u))}#fLoc button:has(small.at),#mLoc button:has(small.at){line-height:1;padding-block:0}#mLoc small.at{font-size:.76em}
"""+s[i:]
b=re.search(r"const BUILD='([^']+)'",s)[1];s=s.replace(b,hashlib.sha256(s.encode()).hexdigest()[:10])
open(sys.argv[2],'w').write(s);print(len(s))
