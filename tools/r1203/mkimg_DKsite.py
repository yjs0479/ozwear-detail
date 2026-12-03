# 12/03 DK 신발 — DK 사이트 대표사진(800px 1장, 체스트넛)만 있음. 로고 = DK099 대문의 UGG D&KSHEEPSKIN 로고
import numpy as np, sys
from PIL import Image
LOGO=Image.open('/home/claude/ozwear-detail/r1202ev/DK099/o_cream.jpg').convert('RGB').crop((670,20,975,160))
def trim(im,th=238):
    a=np.asarray(im).astype(int); m=a.min(axis=2)<th; ys,xs=np.where(m); return im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
def sq(im,out,box=(70,220,930,940),logo=True):
    im=trim(im); x0,y0,x1,y1=box; im=im.copy()
    s=min((x1-x0)/im.width,(y1-y0)/im.height); im=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS)
    c=Image.new('RGB',(1000,1000),'white'); c.paste(im,(x0+(x1-x0-im.width)//2,y0+(y1-y0-im.height)//2))
    if logo: c.paste(LOGO,(660,28))
    c.save(out,quality=92)
def det(im,out,pad=0.05):
    w,h=im.size; e=int(max(w,h)*pad); c=Image.new('RGB',(w+2*e,h+2*e),'white'); c.paste(im,(e,e)); c.save(out,quality=92)
def crop(t,fx0,fy0,fx1,fy1,out,z=2):
    w,h=t.size; c=t.crop((int(w*fx0),int(h*fy0),int(w*fx1),int(h*fy1))); c=c.resize((c.width*z,c.height*z),Image.LANCZOS); c.save(out,quality=92)
CROPS={'DK401':{'d_fur':(0.0,0.0,0.6,0.75),'d_lace':(0.35,0.0,0.8,0.65),'d_sole':(0.0,0.6,1.0,1.0)},
       'DK399':{'d_fur':(0.0,0.0,0.7,0.5),'d_logo':(0.0,0.3,0.5,0.8),'d_sole':(0.0,0.6,1.0,1.0)},
       'DK168':{'d_shaft':(0.05,0.0,0.75,0.6),'d_logo':(0.05,0.15,0.42,0.55),'d_sole':(0.0,0.6,1.0,1.0)},
       'DK248':{'d_fur':(0.0,0.0,0.75,0.55),'d_toe':(0.45,0.15,1.0,0.75),'d_sole':(0.0,0.55,1.0,1.0)},
       'DK250':{'d_fur':(0.0,0.0,0.55,0.55),'d_strap':(0.12,0.05,0.6,0.85),'d_toe':(0.5,0.25,1.0,0.85)}}
for code in sys.argv[1:]:
    W=f'/home/claude/w{code}/'; I=W+'img/'; src=Image.open(W+'src.png').convert('RGB')
    col='black' if code=='DK168' else 'chestnut'; sq(src,I+f'o_{col}.jpg'); sq(src,I+'x_plain.jpg',box=(60,120,940,900),logo=False)
    t=trim(src); det(t,I+'d_pair.jpg')
    for k,b in CROPS[code].items(): crop(t,*b,I+k+'.jpg')
    print(code,t.size)
