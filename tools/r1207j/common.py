import numpy as np, os
from PIL import Image
LOGO=Image.open('/home/claude/ozwear-detail/tools/r1206j/logo.png').convert('RGBA'); LOGO.thumbnail((300,120))
def lst(z): return [l.split(' ',1)[1] for l in open(f'/home/claude/work/{z}.jpg.txt').read().splitlines()]
class M:
    def __init__(s,code):
        s.code=code; s.D='/home/claude/dl/'; s.W=lst(code+'_W'); s.F=lst(code+'_F') if os.path.exists(f'/home/claude/work/{code}_F.jpg.txt') else []
        s.O=f'/home/claude/w{code}/img/'; os.makedirs(s.O,exist_ok=True)
    def trim(s,i):
        im=Image.open(s.D+s.code+'_W/'+s.W[i]).convert('RGB'); a=np.asarray(im).astype(int); m=a.min(axis=2)<235; ys,xs=np.where(m)
        return im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
    def sq(s,i,out,box=(60,190,940,950),logo=True):
        im=s.trim(i); x0,y0,x1,y1=box; im.thumbnail((x1-x0,y1-y0),Image.LANCZOS)
        c=Image.new('RGB',(1000,1000),'white'); c.paste(im,(x0+(x1-x0-im.width)//2,y0+(y1-y0-im.height)//2))
        if logo: c.paste(LOGO,(1000-LOGO.width-40,36),LOGO)
        c.save(s.O+out,quality=92)
    def life(s,i,out,t=0.12,b=0.90):
        im=Image.open(s.D+s.code+'_F/'+s.F[i]).convert('RGB'); w,h=im.size; im=im.crop((0,int(h*t),w,int(h*b)))
        w,h=im.size; m=min(w,h); im=im.crop(((w-m)//2,(h-m)//2,(w-m)//2+m,(h-m)//2+m)).resize((1000,1000),Image.LANCZOS); im.save(s.O+out,quality=92)
    def det(s,i,out,width=1200):
        im=s.trim(i); im.thumbnail((width-80,900),Image.LANCZOS); c=Image.new('RGB',(width,im.height+80),'white'); c.paste(im,((width-im.width)//2,40)); c.save(s.O+out,quality=92)
    def dall(s,i,out='d_all.jpg'):
        c2=Image.new('RGB',(1400,700),'white'); im=s.trim(i); im.thumbnail((1300,620),Image.LANCZOS); c2.paste(im,((1400-im.width)//2,(700-im.height)//2)); c2.save(s.O+out,quality=92)
def combo(m,idx,out,dall=False):
    if dall:
        c=Image.new('RGB',(1400,700),'white'); n=len(idx); w=1400//n
        for k,i in enumerate(idx):
            im=m.trim(i); im.thumbnail((w-60,600),Image.LANCZOS); c.paste(im,(k*w+(w-im.width)//2,(700-im.height)//2))
        c.save(m.O+out,quality=92); return
    c=Image.new('RGB',(1000,1000),'white'); n=len(idx); h=760//n
    for k,i in enumerate(idx):
        im=m.trim(i); im.thumbnail((860,h-30),Image.LANCZOS); c.paste(im,((1000-im.width)//2,190+k*h+(h-im.height)//2))
    c.paste(LOGO,(1000-LOGO.width-40,36),LOGO); c.save(m.O+out,quality=92)
