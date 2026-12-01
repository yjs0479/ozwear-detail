import numpy as np, glob
from PIL import Image
S=sorted(glob.glob('small/*.jpg')); LOGO=Image.open('logo.png')
def trim(p):
    im=Image.open(p).convert('RGB'); a=np.asarray(im).astype(int); m=a.min(axis=2)<235; ys,xs=np.where(m)
    return im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
def sq(i,out,box=(90,190,910,940)):
    im=trim(S[i]); x0,y0,x1,y1=box; im.thumbnail((x1-x0,y1-y0),Image.LANCZOS)
    c=Image.new('RGB',(1000,1000),'white'); c.paste(im,(x0+(x1-x0-im.width)//2,y0+(y1-y0-im.height)//2)); c.paste(LOGO,(660,28),LOGO); c.save('img/'+out,quality=92)
def life(i,out):  # 화보: 위 NO.코드·아래 @EVERAU 잘라냄
    im=Image.open(S[i]).convert('RGB'); w,h=im.size; im=im.crop((0,int(h*0.12),w,int(h*0.88)))
    w,h=im.size; s=min(w,h); im=im.crop(((w-s)//2,(h-s)//2,(w-s)//2+s,(h-s)//2+s)).resize((1000,1000),Image.LANCZOS)
    im.save('img/'+out,quality=92)
def det(i,out):
    im=trim(S[i]); w,h=im.size; e=int(max(w,h)*0.05); c=Image.new('RGB',(w+2*e,h+2*e),'white'); c.paste(im,(e,e)); c.thumbnail((1400,1400)); c.save('img/'+out,quality=92)
# EAA021 Melloo Hat 골지 니트 비니: 0~21 화보(@EVERAU), 24~ 흰배경 (블랙 24-39 체스트넛 40-55 단체 56 그레이 57-72 핑크 73-88 레드 89-104 화이트 105-120)
C={'black':(34,36),'chestnut':(50,52),'grey':(67,69),'pink':(82,84),'red':(98,100),'white':(114,116)}
for n,(p,x) in C.items(): sq(p,'o_'+n+'.jpg'); sq(x,'x_'+n+'2.jpg'); det(p,'d_'+n+'.jpg')
sq(56,'x_all.jpg'); sq(38,'x_slouch.jpg')
for i,n in [(12,'x_life_all'),(6,'x_life_black'),(9,'x_life_chestnut'),(4,'x_life_grey'),(7,'x_life_pink'),(8,'x_life_red'),(5,'x_life_white'),(14,'x_life2')]: life(i,n+'.jpg')
for i,n in [(56,'d_all'),(43,'d_rib'),(44,'d_cuff'),(38,'d_slouch'),(55,'d_flat')]: det(i,n+'.jpg')
for i,n in [(13,'d_life1'),(10,'d_life2'),(1,'d_life3'),(2,'d_life4')]:
    im=Image.open(S[i]).convert('RGB'); w,h=im.size; im.crop((0,int(h*0.12),w,int(h*0.88))).save('img/'+n+'.jpg',quality=92)
