import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206j'); from common import *
code=sys.argv[1]; m=M(code)
def lifex(i,out,x0=0.0,x1=1.0,t=0.11,b=0.90):
    im=Image.open(m.D+code+'_F/'+m.F[i]).convert('RGB'); w,h=im.size; im=im.crop((int(w*x0),int(h*t),int(w*x1),int(h*b)))
    w,h=im.size; s=min(w,h); im=im.crop(((w-s)//2,(h-s)//2,(w-s)//2+s,(h-s)//2+s)).resize((1000,1000),Image.LANCZOS); im.save(m.O+out,quality=92)
def full(i,out,width=1200):
    im=Image.open(m.D+code+'_W/'+m.W[i]).convert('RGB'); im.thumbnail((width,width)); im.save(m.O+out,quality=92)
if code=='EAA022':
    C=[('grey',2,3),('lightblue',12,13),('mint',22,23),('cream',32,33),('pink',42,43)]
    for c,a,b in C: m.sq(a,f'o_{c}.jpg'); m.det(a,f'd_{c}.jpg'); m.sq(b,f'x_{c}2.jpg')
    m.sq(0,'x_all.jpg'); m.dall(0,'d_all.jpg'); m.sq(44,'x_pink3.jpg')
    lifex(9,'x_life_all.jpg'); lifex(4,'x_life_all2.jpg',x0=0.10); lifex(13,'x_life_mint.jpg',x0=0.12,t=0.13)
    for i,n in [(45,'d_grip'),(46,'d_open'),(48,'d_toe'),(49,'d_knit'),(50,'d_side')]: full(i,n+'.jpg')
if code=='EAA026':
    C=[('darkblue',12,2),('darkgrey',26,16)]
    for c,a,b in C: m.sq(a,f'o_{c}.jpg'); m.det(a,f'd_{c}.jpg'); m.sq(b,f'x_{c}2.jpg')
    m.sq(29,'x_all.jpg'); m.dall(29,'d_all.jpg')
    lifex(3,'x_life_all.jpg',x1=0.80); lifex(5,'x_life_all2.jpg',x1=0.80); lifex(0,'x_life_blue.jpg',x1=0.80)
    for i,n in [(4,'d_grip'),(5,'d_open'),(10,'d_side'),(8,'d_knit'),(13,'d_toe')]: full(i,n+'.jpg')
if code=='EAA025':
    C=[('black',4,13),('white',25,35)]
    for c,a,b in C: m.sq(a,f'o_{c}.jpg'); m.det(a,f'd_{c}.jpg'); m.sq(b,f'x_{c}2.jpg')
    m.sq(17,'x_all.jpg'); m.dall(18,'d_all.jpg'); m.sq(19,'x_all2.jpg')
    lifex(2,'x_life_all.jpg'); lifex(9,'x_life_all2.jpg'); lifex(1,'x_life_black.jpg')
    for i,n in [(6,'d_cuff'),(2,'d_open'),(11,'d_side'),(7,'d_knit'),(12,'d_toe')]: full(i,n+'.jpg')
print('ok',code)
