import numpy as np, glob
from PIL import Image
S=sorted(glob.glob('small/*.jpg')); LOGO=Image.open('logo.png')
def trim(p):
    im=Image.open(p).convert('RGB'); a=np.asarray(im).astype(int); m=a.min(axis=2)<235; ys,xs=np.where(m)
    return im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
def sq(i,out,box=(60,190,940,950)):
    im=trim(S[i]); x0,y0,x1,y1=box; im.thumbnail((x1-x0,y1-y0),Image.LANCZOS)
    c=Image.new('RGB',(1000,1000),'white'); c.paste(im,(x0+(x1-x0-im.width)//2,y0+(y1-y0-im.height)//2)); c.paste(LOGO,(660,28),LOGO); c.save('img/'+out,quality=92)
def life(i,out,sqr=True):  # 화보: 위쪽 NO.코드 잘라냄
    im=Image.open(S[i]).convert('RGB'); w,h=im.size; im=im.crop((0,int(h*0.115),w,h))
    if sqr:
        w,h=im.size; s=min(w,h); im=im.crop(((w-s)//2,h-s,(w-s)//2+s,h)); im=im.resize((1000,1000),Image.LANCZOS)
    im.save('img/'+out,quality=92)
def det(i,out):
    im=trim(S[i]); w,h=im.size; e=int(max(w,h)*0.05); c=Image.new('RGB',(w+2*e,h+2*e),'white'); c.paste(im,(e,e)); c.thumbnail((1400,1400)); c.save('img/'+out,quality=92)

# UR12611 Urban Ultra Mini: 흰배경 옆모습 4장뿐(색별 1장). 0=chestnut 1=black 2=grey 3=chocolate
N=['chestnut','black','grey','chocolate']
for i,n in enumerate(N): sq(i,'o_'+n+'.jpg'); det(i,'d_'+n+'.jpg')
# 4색 모음(2x2) — 사진 그대로 배치만
c=Image.new('RGB',(1000,1000),'white')
for i in range(4):
    im=trim(S[i]); im.thumbnail((440,330),Image.LANCZOS); x=40+(i%2)*480; y=230+(i//2)*370
    c.paste(im,(x+(440-im.width)//2,y+(330-im.height)//2))
c.paste(LOGO,(660,28),LOGO); c.save('img/x_all.jpg',quality=92)
c2=Image.new('RGB',(1400,1050),'white')
for i in range(4):
    im=trim(S[i]); im.thumbnail((640,440),Image.LANCZOS); x=40+(i%2)*680; y=60+(i//2)*500
    c2.paste(im,(x+(640-im.width)//2,y+(440-im.height)//2))
c2.save('img/d_all.jpg',quality=92)
