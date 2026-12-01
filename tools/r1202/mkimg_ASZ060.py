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
# ASZ060 Novi Charm 양털 키위새 키링: 베이지 0-9, 체스트넛 10-19, 20 포장, 21 두 색
C={'beige':(0,2),'chestnut':(10,12)}
for n,(p,x) in C.items(): sq(p,'o_'+n+'.jpg'); sq(x,'x_'+n+'2.jpg'); det(p,'d_'+n+'.jpg')
sq(21,'x_all.jpg'); sq(6,'x_tag_beige.jpg'); sq(16,'x_tag_chestnut.jpg'); sq(8,'x_hand_beige.jpg'); sq(18,'x_hand_chestnut.jpg'); sq(14,'x_side_chestnut.jpg'); sq(4,'x_back_beige.jpg')
for i,n in [(21,'d_all'),(7,'d_tag'),(17,'d_tag2'),(18,'d_hand'),(8,'d_hand2'),(13,'d_side'),(3,'d_side2'),(15,'d_top')]: det(i,n+'.jpg')
