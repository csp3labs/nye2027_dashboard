from PIL import Image,ImageFilter,ImageChops,ImageDraw
import numpy as np
def load(f):
    im=Image.open('tick_src/'+f).convert('RGBA')
    k=(190 if 'dito' in f else 150)/im.height
    return im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS)
def outline(im,r):
    p=r+3;c=Image.new('RGBA',(im.width+2*p,im.height+2*p));c.paste(im,(p,p));a=c.getchannel('A')
    # round spread of the shape: blur then harden
    b=a
    for _ in range(r):b=ImageChops.lighter(b.filter(ImageFilter.MaxFilter(3)) if _%2 else b,b.filter(ImageFilter.GaussianBlur(1.2)).point(lambda v:min(255,int(v*2.6))))
    w=Image.new('RGBA',c.size,(255,255,255,0));w.putalpha(b);return Image.alpha_composite(w,c)
def dark(im,kind):
    a=np.array(im).astype(float);h,w=a.shape[:2];x=np.arange(w)[None,:].repeat(h,0);y=np.arange(h)[:,None].repeat(w,1)
    if kind=='smart':m=x>w*.27;col=(0,72,38)
    elif kind=='globe':m=x>w*.40;col=(10,38,120)
    else:
        m=y>h*.70;col=(10,38,120)
        red=(a[...,0]>150)&(a[...,1]<110)&(y<h*.7);a[red,:3]=(172,8,30)
    a[m,:3]=col
    if kind=='dito':a[...,3]=np.where(m,np.minimum(255,a[...,3]*1.9),a[...,3])
    return Image.fromarray(a.astype('uint8'))
if __name__=='__main__':
    o=Image.new('RGB',(1500,640));d=ImageDraw.Draw(o)
    for r,(n,fn) in enumerate([('bare',lambda i,k:i),('outline',lambda i,k:outline(i,7)),('dark',dark)]):
        y=r*210;d.rectangle((0,y,1500,y+200),fill=(255,188,40));x=20
        for k in('globe','smart','dito'):
            im=fn(load(k+'.png'),k);o.paste(im,(x,y+100-im.height//2),im);sm=im.resize((im.width*60//im.height,60),Image.LANCZOS);x+=im.width+30
        for k in('globe','smart','dito'):
            im=fn(load(k+'.png'),k);H=54;sm=im.resize((im.width*H//im.height,H),Image.LANCZOS)
    o.save('sheet.png')
