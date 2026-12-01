import numpy as np, glob
from PIL import Image
S=sorted(glob.glob('small/*.jpg')); LOGO=Image.open('logo.png')
def trim(p):
    im=Image.open(p).convert('RGB'); a=np.asarray(im).astype(int); m=a.min(axis=2)<235; ys,xs=np.where(m)
    return im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
def sq(i,out,box=(60,190,940,950)):
    im=trim(S[i]); x0,y0,x1,y1=box; im.thumbnail((x1-x0,y1-y0),Image.LANCZOS)
    c=Image.new('RGB',(1000,1000),'white'); c.paste(im,(x0+(x1-x0-im.width)//2,y0+(y1-y0-im.height)//2)); c.paste(LOGO,(660,28),LOGO); c.save('img/'+out,quality=92)
def life(i,out):  # 화보: 위 NO.코드·아래 @ASUGG 잘라냄 → 가운데 정사각
    im=Image.open(S[i]).convert('RGB'); w,h=im.size; im=im.crop((0,int(h*0.115),w,int(h*0.86)))
    w,h=im.size; s=min(w,h); im=im.crop(((w-s)//2,(h-s)//2,(w-s)//2+s,(h-s)//2+s)).resize((1000,1000),Image.LANCZOS)
    im.save('img/'+out,quality=92)
def det(i,out):
    im=trim(S[i]); w,h=im.size; e=int(max(w,h)*0.05); c=Image.new('RGB',(w+2*e,h+2*e),'white'); c.paste(im,(e,e)); c.thumbnail((1400,1400)); c.save('img/'+out,quality=92)
# AS2084 Calla: 체스트넛 플랫폼 양털 슬리퍼 (자수 밴드). 0~8 화보, 9 색카드 제외
# ASA057 Lava Hat: 뽀글이 버킷햇 3색(체스트넛·크림·블랙). 0~25 화보(위 NO.코드·아래 로고 잘라냄), 25 색카드 제외
sq(29,'x_all.jpg'); sq(26,'x_all2.jpg'); sq(53,'o_chestnut.jpg'); sq(77,'o_cream.jpg'); sq(44,'o_black.jpg')
sq(56,'x_chestnut2.jpg'); sq(80,'x_cream2.jpg'); sq(42,'x_black2.jpg'); sq(61,'x_inside.jpg'); sq(50,'x_box.jpg')
life(1,'x_life_chestnut.jpg'); life(7,'x_life_cream.jpg'); life(0,'x_life_black.jpg'); life(14,'x_life1.jpg')
for i,n in [(53,'d_chestnut'),(77,'d_cream'),(44,'d_black'),(61,'d_inside'),(62,'d_inside2'),(64,'d_trim'),(65,'d_tag'),(29,'d_all'),(31,'d_box')]: det(i,n+'.jpg')
for i,n in [(4,'d_life_in'),(14,'d_life'),(16,'d_life2')]:
    im=Image.open(S[i]).convert('RGB'); w,h=im.size; im.crop((0,int(h*0.115),w,int(h*0.86))).save('img/'+n+'.jpg',quality=92)
