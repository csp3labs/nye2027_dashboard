import base64
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
n='node_modules/'
s=open('lay2.html').read()
for k,v in {'/*GRIDCSS*/':open(n+'gridstack/dist/gridstack.min.css').read(),'/*FONT*/':'data:font/woff2;base64,'+b('../shared/font.woff2'),'/*MAP*/':'data:image/webp;base64,'+b('map.webp'),'/*CITY*/':'data:image/webp;base64,'+b('city.webp'),'/*GRIDJS*/':open(n+'gridstack/dist/gridstack-all.js').read().replace('</script','<\\/script').split('//# sourceMapping')[0]}.items(): s=s.replace(k,v)
for k,f in dict(SMART=45,GLOBE=44,DITO=47,OOKLA=12,OS=10,FAST=11,FB=6,TT=7,YT=8,GC=9,VL=13,WA=14,VB=16).items(): s=s.replace('/*L_%s*/'%k,'data:image/png;base64,'+b('ic/%02d.png'%f))
open('layout.html','w').write(s);print(len(s))
