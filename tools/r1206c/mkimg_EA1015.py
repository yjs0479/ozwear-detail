import numpy as np, json, os, sys
from PIL import Image
D='/home/claude/dl/EA1015/'; L=json.load(open(D+'lists.json')); W=L['W']; F=L['F']
LOGO=Image.open('/home/claude/ozwear-detail/tools/r1206c/logo.png').convert('RGBA'); LOGO.thumbnail((300,120))
O=D+'img/'; os.makedirs(O,exist_ok=True)
def trim(p):
    im=Image.open(D+p).convert('RGB'); a=np.asarray(im).astype(int); m=a.min(axis=2)<235; ys,xs=np.where(m)
    return im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
def sq(i,out,box=(60,190,940,950),logo=True):
    im=trim(W[i]); x0,y0,x1,y1=box; im.thumbnail((x1-x0,y1-y0),Image.LANCZOS)
    c=Image.new('RGB',(1000,1000),'white'); c.paste(im,(x0+(x1-x0-im.width)//2,y0+(y1-y0-im.height)//2))
    if logo: c.paste(LOGO,(1000-LOGO.width-40,36),LOGO)
    c.save(O+out,quality=92)
def life(i,out):
    im=Image.open(D+F[i]).convert('RGB'); w,h=im.size; im=im.crop((0,int(h*0.12),w,int(h*0.90)))
    w,h=im.size; s=min(w,h); im=im.crop(((w-s)//2,(h-s)//2,(w-s)//2+s,(h-s)//2+s)).resize((1000,1000),Image.LANCZOS); im.save(O+out,quality=92)
def det(i,out,width=1200):
    im=trim(W[i]); im.thumbnail((width-80,900),Image.LANCZOS); c=Image.new('RGB',(width,im.height+80),'white'); c.paste(im,((width-im.width)//2,40)); c.save(O+out,quality=92)
# W: 0 all(7색, green 포함 → 안 씀) black 1-7, brown 8-14, goldenrod 15-21, green 22-28, grey 29-35, pink 36-42, white 43-49
C={'brown':(9,14,8),'white':(44,49,43),'grey':(30,35,29),'pink':(37,42,36),'black':(3,1,2),'goldenrod':(17,15,16)}
for e,(a,p,sd) in C.items(): sq(a,f'o_{e}.jpg'); sq(p,f'x_pair_{e}.jpg')
sq(10,'x_back.jpg'); sq(12,'x_top.jpg'); sq(13,'x_sole.jpg')
def cl(i,out):
    im=Image.open(D+F[i]).convert('RGB'); w,h=im.size; s=min(w,h); im=im.crop(((w-s)//2,(h-s)//2,(w-s)//2+s,(h-s)//2+s)).resize((1000,1000),Image.LANCZOS); im.save(O+out,quality=92)
cl(0,'x_bow.jpg'); cl(1,'x_inside.jpg'); cl(2,'x_heel.jpg'); cl(3,'x_bow_white.jpg')
# 6색 모음 (2x3)
def grid(out,size,logo):
    cw,ch=size[0]//2,(size[1]-(170 if logo else 40))//3; c=Image.new('RGB',size,'white')
    for k,e in enumerate(['brown','white','grey','pink','black','goldenrod']):
        im=trim(W[C[e][2]]); im.thumbnail((cw-60,ch-40),Image.LANCZOS); x=(k%2)*cw+(cw-im.width)//2; y=(150 if logo else 20)+(k//2)*ch+(ch-im.height)//2; c.paste(im,(x,y))
    if logo: c.paste(LOGO,(size[0]-LOGO.width-40,36),LOGO)
    c.save(O+out,quality=92)
grid('x_all.jpg',(1000,1000),True); grid('d_all.jpg',(1400,1100),False)
for i,n in [(8,'d_side'),(11,'d_side2'),(12,'d_top'),(13,'d_sole'),(10,'d_back'),(14,'d_pair'),(47,'d_top2')]: det(i,n+'.jpg')
for e in C: det(C[e][0],f'd_{e}.jpg')
print('ok')
