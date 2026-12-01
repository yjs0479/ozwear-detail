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
    im=Image.open(S[i]).convert('RGB'); w,h=im.size; im=im.crop((0,int(h*0.115),w,int(h*0.90)))
    w,h=im.size; s=min(w,h); im=im.crop(((w-s)//2,(h-s)//2,(w-s)//2+s,(h-s)//2+s)).resize((1000,1000),Image.LANCZOS)
    im.save('img/'+out,quality=92)
def det(i,out):
    im=trim(S[i]); w,h=im.size; e=int(max(w,h)*0.05); c=Image.new('RGB',(w+2*e,h+2*e),'white'); c.paste(im,(e,e)); c.thumbnail((1400,1400)); c.save('img/'+out,quality=92)
# AS2084 Calla: 체스트넛 플랫폼 양털 슬리퍼 (자수 밴드). 0~8 화보, 9 색카드 제외
# AS2054 Remi: 블랙만 재고(EU35·36). 3~10 블랙 화보(위 NO.코드·아래 로고 잘라냄), 다른 색 사진 제외
sq(106,'x_all.jpg'); sq(107,'o_black.jpg'); sq(108,'x_black2.jpg'); sq(109,'x_back.jpg'); sq(111,'x_top.jpg'); sq(112,'x_sole.jpg'); sq(110,'x_front.jpg'); sq(56,'x_black3.jpg')
life(3,'x_life1.jpg'); life(6,'x_life2.jpg'); life(7,'x_life3.jpg')
for i,n in [(107,'d_side'),(109,'d_insole'),(112,'d_sole'),(111,'d_top'),(108,'d_back'),(106,'d_pair'),(110,'d_front'),(106,'d_black')]: det(i,n+'.jpg')
for i,n in [(8,'d_band'),(4,'d_life')]:
    im=Image.open(S[i]).convert('RGB'); w,h=im.size; im.crop((0,int(h*0.115),w,int(h*0.90))).save('img/'+n+'.jpg',quality=92)
