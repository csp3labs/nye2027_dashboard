# filt.html -> ping.html: every label that said RTT says PING (phones, chart, ticker, loading card, exported sheet). Runs after mkfilter.py
import re,hashlib
s=open('filt.html').read()
s,n=re.subn(r"'RTT( ms)?'",r"'PING\1'",s);assert n==6,n
# PING is wider than RTT: on the side phones the second line gets smaller from five digits on, not six
for a,b in[("`.length>5?\"q6\"","`.length>4?\"q6\""),(".mini .q6 .q{zoom:.8}",".mini .q6 .q{zoom:.78}")]:
    assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
assert not re.search(r"[^A-Za-z0-9+/]RTT[^A-Za-z0-9+/=]",re.sub(r'/\*.*?\*/','',re.sub(r'data:[^"\')]*','',s),flags=re.S)),'an RTT is left'
b=re.search(r"const BUILD='([^']+)'",s)[1];s=s.replace(b,hashlib.sha256(s.encode()).hexdigest()[:10])
open('ping.html','w').write(s);print(len(s))
