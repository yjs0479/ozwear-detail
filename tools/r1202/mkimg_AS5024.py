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

# AS5024 Marven: 스웨이드 클로그. 초콜릿은 재고 없음 → 체스트넛·토프만. 0~13 화보(위 NO.코드 잘라냄), 14 색카드 제외, 66 다른 모델 제외
sq(15,'o_chestnut.jpg'); sq(16,'o_taupe.jpg'); sq(67,'x_chestnut2.jpg'); sq(51,'x_taupe2.jpg')
sq(24,'x_pair_chestnut.jpg'); sq(57,'x_pair_taupe.jpg'); sq(72,'x_top_chestnut.jpg'); sq(63,'x_top_taupe.jpg')
sq(26,'x_back_chestnut.jpg'); sq(59,'x_back_taupe.jpg'); sq(32,'x_box_chestnut.jpg'); sq(65,'x_box_taupe.jpg'); sq(73,'x_sole_chestnut.jpg'); sq(53,'x_sole_taupe.jpg')
life(12,'x_life_chestnut.jpg'); life(9,'x_life_taupe.jpg')
for i,n in [(15,'d_side'),(16,'d_side2'),(21,'d_insole'),(73,'d_sole'),(72,'d_top'),(26,'d_back'),(32,'d_box'),(67,'d_chestnut'),(51,'d_taupe'),(24,'d_pair'),(70,'d_heel')]: det(i,n+'.jpg')
c2=Image.new('RGB',(1400,700),'white')
for k,i in enumerate([15,16]):
    im=trim(S[i]); im.thumbnail((640,560),Image.LANCZOS); x=40+k*680; c2.paste(im,(x+(640-im.width)//2,70+(560-im.height)//2))
c2.save('img/d_all.jpg',quality=92)
