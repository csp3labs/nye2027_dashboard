# takes the launch page's holo.js and adapts it for the midnight show: fireworks that go on as long as needed, and a second layer drawn over the city
# usage: python3 mkholo.py <launch holo.js> <out>
import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a));s=s.replace(a,b)
# a burst opens from a point, not from a white disc
r("uPx/-m.z)*on;if(on<.5)","uPx/-m.z*mix(.35,1.,smoothstep(0.,.35,t)))*on;if(on<.5)");r("1.+1.6*exp(-t*9.)","mix(.45,1.,smoothstep(0.,.3,t))")
# the city's fireworks repeat every PER seconds without a seam
r("let sd=7;","const PER=15;let sd=7;")
r("float t=uUp-aP.x-aP.z,k=t/aP.y;","float t=(uPer>0.&&uUp>aP.x?mod(uUp-aP.x,uPer):uUp-aP.x)-aP.z,k=t/aP.y;")
r("uniform float uMir;varying vec3 c;","uniform float uMir,uPer;varying vec3 c;")
r("uMir:{value:o.mir||0}","uMir:{value:o.mir||0},uPer:{value:o.per||0}")
r("const works=(L,sc,rad)=>","const works=(L,sc,rad,per=0)=>")
r("{add:1,mir:m,free:m}","{add:1,mir:m,free:m,per}")
r("for(let i=0;i<9;i++){const l=i%2?1:-1;f.push([100.9+i*1.55,l*(400+rnd()*300),300+rnd()*90,-250-rnd()*250,70+rnd()*46,i%4===2?2:i%5===3?1:0])}","")
r("for(let i=0;i<84;i++)f.push([.1+i*.165,","for(let i=0;i<78;i++)f.push([.8+i*PER/78,")
r("works(f,1.5,2300)[0]","works(f,1.5,2300,PER)[0]")
r("for(const b of c.fl){const t=boom-b;","for(const b of c.fl){const t=c===S.city&&boom>b?(boom-b)%PER:boom-b;")
# the three places: twice as many bursts, over seven seconds
r("i<17;i++","i<34;i++",3);r(".45+i*.17",".3+i*.2");r(".4+i*.17",".3+i*.2",2)
# the second layer
r("far=1,tilt=0}={}","far=1,tilt=0,over}={}")
r("R.render(c.s,cam);gc.drawImage(canvas,0,0,glow.width,glow.height)}","R.autoClear=true;R.render(c.s,cam);over&&over(R);gc.drawImage(canvas,0,0,glow.width,glow.height)},\n /* only the second layer, without a city */\n only(over){R.autoClear=true;R.clear();over(R);gc.drawImage(canvas,0,0,glow.width,glow.height)},\n high(){return R.domElement.height}")
open(sys.argv[2],'w').write(s)
