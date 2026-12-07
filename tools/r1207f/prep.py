# flatten dropbox folders -> /home/claude/dl/<CODE>_<W|F>/, list file + numbered contact sheet
import sys,os,re
from PIL import Image, ImageDraw, ImageFont
src,code,kind=sys.argv[1],sys.argv[2],sys.argv[3]
O=f'/home/claude/dl/{code}_{kind}/'; os.makedirs(O,exist_ok=True)
fs=[]
for r,d,f in os.walk(src):
    for x in f:
        if x.lower().endswith(('.jpg','.jpeg','.png')): fs.append(os.path.join(r,x))
def key(p): return [int(t) if t.isdigit() else t.lower() for t in re.split(r'(\d+)',p)]
fs.sort(key=key); names=[]
for i,p in enumerate(fs):
    rel=os.path.relpath(p,src); col=os.path.dirname(rel).split('/')[-1].replace('#U','').replace(' ','_') or 'root'
    n=f'{i:03d}_{col[:20]}.jpg'; im=Image.open(p).convert('RGB'); im.thumbnail((2000,2000)); im.save(O+n,quality=93); names.append(n)
open(f'/home/claude/work/{code}_{kind}.jpg.txt','w').write('\n'.join(f'{i} {n}' for i,n in enumerate(names)))
cols=8; tw=220; th=250; rows=(len(names)+cols-1)//cols
S=Image.new('RGB',(cols*tw,rows*th),'white'); dr=ImageDraw.Draw(S)
for i,n in enumerate(names):
    im=Image.open(O+n); im.thumbnail((tw-10,th-40)); x=(i%cols)*tw; y=(i//cols)*th; S.paste(im,(x+5,y+30)); dr.text((x+5,y+5),f'{i} {n[4:20]}',fill='red')
S.save(f'/home/claude/work/{code}_{kind}.jpg',quality=75); print(code,kind,len(names))
