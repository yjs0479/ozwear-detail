# 12/03 DK 장갑 DS001·DS003 — DK 공급사 사이트 대표사진(800px, 1장)만 있음. 로고 = 우리 DK099 대문의 UGG D&KSHEEPSKIN 로고
import numpy as np, sys
from PIL import Image
LOGO=Image.open('/home/claude/ozwear-detail/r1202ev/DK099/o_cream.jpg').convert('RGB').crop((670,20,975,160))
def trim(im,th=238):
    a=np.asarray(im).astype(int); m=a.min(axis=2)<th; ys,xs=np.where(m); return im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
def sq(im,out,box=(90,200,910,950),logo=True):
    im=trim(im); x0,y0,x1,y1=box; im=im.copy(); im.thumbnail((x1-x0,y1-y0),Image.LANCZOS)
    c=Image.new('RGB',(1000,1000),'white'); c.paste(im,(x0+(x1-x0-im.width)//2,y0+(y1-y0-im.height)//2))
    if logo: c.paste(LOGO,(660,28))
    c.save(out,quality=92)
def det(im,out):
    im=trim(im); w,h=im.size; e=int(max(w,h)*0.05); c=Image.new('RGB',(w+2*e,h+2*e),'white'); c.paste(im,(e,e)); c.save(out,quality=92)
for code in sys.argv[1:]:
    W=f'/home/claude/w{code}/'; I=W+'img/'; src=Image.open(W+'src.png').convert('RGB')
    sq(src,I+'o_chestnut.jpg')
    t=trim(src); w,h=t.size
    L=t.crop((0,0,w//2-5,h)); R=t.crop((w//2+5,0,w,h))
    sq(L,I+'x_left.jpg'); sq(R,I+'x_right.jpg')
    det(src,I+'d_pair.jpg'); det(L,I+'d_left.jpg'); det(R,I+'d_right.jpg')
    # 커프·로고 라벨 확대 (오른쪽 장갑 아래쪽)
    cuff=R.crop((0,int(R.height*0.62),R.width,R.height)); cuff=cuff.resize((cuff.width*2,cuff.height*2),Image.LANCZOS); cuff.save(I+'d_cuff.jpg',quality=92)
    print(code,t.size)
