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
# ASA058 Musi Hat 스트라이프 니트 버킷햇(체스트넛): 0~8 화보(NO.코드·UGG 로고), 10~34 흰배경
sq(10,'o_chestnut.jpg'); sq(14,'x_side.jpg'); sq(15,'x_tilt.jpg'); sq(21,'x_front2.jpg'); sq(16,'x_top.jpg'); sq(31,'x_box.jpg')
for i,n in [(0,'x_life1'),(4,'x_life2'),(5,'x_life3'),(6,'x_life4'),(2,'x_life5')]: life(i,n+'.jpg')
for i,n in [(10,'d_front'),(14,'d_side'),(28,'d_label'),(29,'d_brim'),(30,'d_top'),(15,'d_tilt'),(31,'d_box')]: det(i,n+'.jpg')
for i,n in [(1,'d_life1'),(3,'d_life2'),(7,'d_life3'),(8,'d_life4')]:
    im=Image.open(S[i]).convert('RGB'); w,h=im.size; im.crop((0,int(h*0.115),w,int(h*0.85))).save('img/'+n+'.jpg',quality=92)
