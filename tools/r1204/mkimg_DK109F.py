# 12/04 02시 DK109F Olessa Fur Strap Slipper — DK 가격표 드롭박스(색별 흰배경 HSY_*, 화보 7~12). 파는 색 Sand·Walnut Brown만(체스트넛·클레이 품절 → 그 색 나온 사진 안 씀)
import numpy as np, sys
from PIL import Image, ImageOps
S='/tmp/claude-0/dk109f/x/'; I='/home/claude/wDK109F/img/'
LOGO=Image.open('/home/claude/ozwear-detail/r1202ev/DK099/o_cream.jpg').convert('RGB').crop((670,20,975,160))
def op(p): return ImageOps.exif_transpose(Image.open(S+p)).convert('RGB')
def trim(im,th=238):
    a=np.asarray(im).astype(int); m=a.min(axis=2)<th; ys,xs=np.where(m); return im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
def fit(im,w,h):
    s=min(w/im.width,h/im.height); return im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS)
def sq(im,out,box=(70,220,930,940),logo=True):
    im=fit(trim(im),box[2]-box[0],box[3]-box[1]); c=Image.new('RGB',(1000,1000),'white')
    c.paste(im,(box[0]+(box[2]-box[0]-im.width)//2,box[1]+(box[3]-box[1]-im.height)//2))
    if logo: c.paste(LOGO,(660,28))
    c.save(out,quality=92)
def mix(a,b,out):
    A=fit(trim(a),470,640); B=fit(trim(b),470,640); c=Image.new('RGB',(1000,1000),'white')
    c.paste(A,(20+(470-A.width)//2,230+(640-A.height)//2)); c.paste(B,(510+(470-B.width)//2,230+(640-B.height)//2)); c.paste(LOGO,(660,28)); c.save(out,quality=92)
def life(p,out):
    im=op(p); im=fit(im,1000,1000); c=Image.new('RGB',(1000,1000),'white'); c.paste(im,((1000-im.width)//2,(1000-im.height)//2)); c.save(out,quality=90)
def crop(im,f,out,W=1200):
    w,h=im.size; c=im.crop((int(w*f[0]),int(h*f[1]),int(w*f[2]),int(h*f[3]))); c=fit(c,W,W); c.save(out,quality=90)
sand=op('Sand/HSY_1180.JPG'); wal=op('Walnut Brown/HSY_1201.JPG')
sq(sand,I+'o_sand.jpg'); sq(wal,I+'o_walnut.jpg'); mix(sand,wal,I+'o_mix.jpg')
sq(op('Sand/HSY_1175.JPG'),I+'x_sand_side.jpg',logo=False); sq(op('Walnut Brown/HSY_1196.JPG'),I+'x_walnut_side.jpg',logo=False)
sq(op('Sand/HSY_1178.JPG'),I+'x_sole.jpg',logo=False); sq(op('Walnut Brown/HSY_1200.JPG'),I+'x_walnut_in.jpg',logo=False)
for p,n in [('Sand/7.jpg','l_sand1'),('Sand/9.jpg','l_sand2'),('Walnut Brown/11.jpg','l_wal1'),('Walnut Brown/12.jpg','l_wal2')]: life(p,I+n+'.jpg')
# 상세용
t=trim(op('Sand/HSY_1175.JPG')); crop(t,(0.0,0.0,0.7,0.75),I+'d_fur.jpg'); crop(t,(0.35,0.35,0.8,0.8),I+'d_logo.jpg')
trim(op('Sand/HSY_1178.JPG')).save(I+'d_sole.jpg',quality=90); trim(op('Sand/HSY_1179.JPG')).save(I+'d_in.jpg',quality=90)
trim(sand).save(I+'d_pair.jpg',quality=90); trim(wal).save(I+'d_pair_w.jpg',quality=90)
for p,n in [('Sand/8.jpg','d_life_s'),('Walnut Brown/10.jpg','d_life_w')]: op(p).save(I+n+'.jpg',quality=90)
print('ok')
