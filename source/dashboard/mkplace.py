# in.html -> out.html: the names of the two MOA test points with the place they stand at. Only the words on the page change: answers of the form are matched by "north" and "south", as before. Runs after mkvideo.py
import re,sys,hashlib
s=open(sys.argv[1]).read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
sub("'MOA North','MOA South','Makati Ave'",'\'MOA North (Biker\\\'s Cafe)\',\'MOA South (Giligan\\\'s)\',\'Makati Ave\'')
# short where there is no room for both: the phone and the big name under the map, which has the place above it instead of the area
sub("nameOf=l=>isAvg(l)?AREAS[areaOf(l)][0]:LOCS[l],","nameOf=l=>isAvg(l)?AREAS[areaOf(l)][0]:LOCS[l],shortOf=l=>nameOf(l).replace(/ \\(.*/,''),siteOf=l=>/\\((.*)\\)/.exec(nameOf(l))?.[1]||'',")
sub("<span${nameOf(loc).length>12?' style=\"font-size:.86em\"':''}>${PIN}${nameOf(loc)}</span>","<span${shortOf(loc).length>12?' style=\"font-size:.86em\"':''}>${PIN}${shortOf(loc)}</span>")
sub('<span class="ar">${AREAS[a][0]}${regionOf(l)}</span><b class="sp1">${isAvg(l)?partName(a):LOCS[l]}</b>','<span class="ar">${siteOf(l)||AREAS[a][0]}${regionOf(l)}</span><b class="sp1">${isAvg(l)?partName(a):shortOf(l)}</b>')
sub("${name===''?'':`<span>${name||LOCS[l]}</span>`}","${name===''?'':`<span${siteOf(l)&&!name?' class=\"lg\"':''}>${name||LOCS[l]}</span>`}")
sub(".replace('<span>','<i></i><i></i><span>')",".replace('<span','<i></i><i></i><span')")
sub('<b>${f.title}</b></div>`;if(!calm)','<b${/\\(/.test(f.title)?\' class="lng"\':\'\'}>${f.title}</b></div>`;if(!calm)')
i=s.rindex('</style>');s=s[:i]+".mp .cl .pt span.lg{font-size:calc(24*var(--u))}.mob .mp .cl .pt span.lg{font-size:calc(18*var(--u))}.tick .lb b.lng{font-size:calc(28*var(--u))}.mob .tick .lb b.lng{font-size:calc(14*var(--u))}\n"+s[i:]
b=re.search(r"const BUILD='([^']+)'",s)[1];s=s.replace(b,hashlib.sha256(s.encode()).hexdigest()[:10])
open(sys.argv[2],'w').write(s);print(len(s))
