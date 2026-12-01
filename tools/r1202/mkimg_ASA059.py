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
    im=Image.open(S[i]).convert('RGB'); w,h=im.size; im=im.crop((0,int(h*0.115),w,int(h*0.85)))
    w,h=im.size; s=min(w,h); im=im.crop(((w-s)//2,(h-s)//2,(w-s)//2+s,(h-s)//2+s)).resize((1000,1000),Image.LANCZOS)
    im.save('img/'+out,quality=92)
def det(i,out):
    im=trim(S[i]); w,h=im.size; e=int(max(w,h)*0.05); c=Image.new('RGB',(w+2*e,h+2*e),'white'); c.paste(im,(e,e)); c.thumbnail((1400,1400)); c.save('img/'+out,quality=92)
# ASA059 Ganis Beanie 블랙만(체스트넛 재고 1 → 제외): 4~19 블랙 흰배경
sq(13,'o_black.jpg'); sq(14,'x_black2.jpg'); sq(17,'x_front.jpg'); sq(18,'x_side.jpg'); sq(19,'x_slouch.jpg'); sq(16,'x_flat.jpg'); sq(1,'x_box.jpg')
for i,n in [(13,'d_front'),(14,'d_black2'),(10,'d_top'),(11,'d_logo'),(12,'d_logo2'),(18,'d_side'),(19,'d_slouch'),(1,'d_box')]: det(i,n+'.jpg')
