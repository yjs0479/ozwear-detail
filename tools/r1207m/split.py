import sys,math,os,shutil
from PIL import Image
code=sys.argv[1]; W=f'/home/claude/w{code}'; od=W+'/out/'+code; R=f'/home/claude/ozwear-detail/r1207ev/{code}/'; os.makedirs(R,exist_ok=True)
for src,p in [('FULLBIG.jpg','cp'),('ND_FULL.jpg','nd'),('HJ_FULL.jpg','hj')]:
    im=Image.open(od+'/'+src).convert('RGB'); h=math.ceil(im.height/8)
    for i in range(8): im.crop((0,i*h,im.width,min(im.height,(i+1)*h))).save(R+f'{p}_{i+1:02d}.jpg',quality=88)
for f in os.listdir(W+'/img'):
    if f[:2] in ('o_','x_'): shutil.copy(W+'/img/'+f,R+f)
im=Image.open(od+'/FULLBIG.jpg'); n=4; h=math.ceil(im.height/n); c=Image.new('RGB',(n*400,int(h*400/780)),'white')
for i in range(n):
    p=im.crop((0,i*h,780,min(im.height,(i+1)*h))); p=p.resize((400,int(p.height*400/780))); c.paste(p,(i*400,0))
c.save(f'/home/claude/work/full_{code}.jpg',quality=70); print(sorted(os.listdir(R)))
