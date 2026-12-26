# DITO logo: original red letters with a white outline; yellow line kept; small text stays white
from PIL import Image,ImageFilter
import numpy as np,math
K=4;Q=2;P=5;O=4.0
A=Image.open('ic/26.png').convert('RGBA');W,H=A.size
F=K*Q
C=Image.new('L',(W+2*P,H+2*P));C.paste(A.getchannel('A').crop((0,0,W,94)),(P,P))
big=C.resize((C.width*F,C.height*F),3).filter(ImageFilter.GaussianBlur(F*.45)).point(lambda v:255 if v>127 else 0)
m=np.array(big)>0;o=m.copy();R=O*F
for r in (R,R/2):
    for k in range(160):
        x,y=round(r*math.cos(k*math.pi/80)),round(r*math.sin(k*math.pi/80));o|=np.roll(m,(y,x),(0,1))
f=lambda a:np.array(Image.fromarray((a*255).astype('uint8')).resize((C.width*K,C.height*K),4)).astype(float)/255
red,out=f(m),f(o)
rgb=np.array([206,17,38])*red[...,None]+255*(1-red[...,None])
img=Image.fromarray(np.dstack([rgb,out*255]).round().astype('uint8'),'RGBA')
b=Image.open('ic/46.png').convert('RGBA').crop((0,94,W,H)).resize((W*K,(H-94)*K),3)
img.alpha_composite(b,(P*K,(P+94)*K));img.save('ic/47.png');print(img.size)
