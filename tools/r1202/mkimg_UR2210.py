import numpy as np, sys, os
from PIL import Image
LOGO=Image.open('/home/claude/ozwear-detail/tools/r1202/logo.png')
def trim(p):
    im=Image.open(p).convert('RGB'); a=np.asarray(im).astype(int); m=a.min(axis=2)<232; ys,xs=np.where(m)
    return im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
def sq(p,out,box=(60,190,940,950)):
    im=trim(p); x0,y0,x1,y1=box; im.thumbnail((x1-x0,y1-y0),Image.LANCZOS)
    c=Image.new('RGB',(1000,1000),'white'); c.paste(im,(x0+(x1-x0-im.width)//2,y0+(y1-y0-im.height)//2)); c.paste(LOGO,(660,28),LOGO); c.save(out,quality=92)
def det(p,out):
    im=trim(p); w,h=im.size; e=int(max(w,h)*0.05); c=Image.new('RGB',(w+2*e,h+2*e),'white'); c.paste(im,(e,e)); c.thumbnail((1400,1400)); c.save(out,quality=92)
def grid(ps,out,logo=True,size=(1000,1000),cell=(440,330),gap=(480,370),org=(40,230)):
    c=Image.new('RGB',size,'white')
    for i,p in enumerate(ps):
        im=trim(p); im.thumbnail(cell,Image.LANCZOS); x=org[0]+(i%2)*gap[0]; y=org[1]+(i//2)*gap[1]
        c.paste(im,(x+(cell[0]-im.width)//2,y+(cell[1]-im.height)//2))
    if logo: c.paste(LOGO,(660,28),LOGO)
    c.save(out,quality=92)
code=sys.argv[1]; S='/home/claude/wur/'+code+'_20261202/small/'; I='/home/claude/w'+code+'/img/'
if code=='UR221006':
    E={'green':'ecom__MG_7927','grey':'ecom__MG_7582','blue':'ecom__MG_7662','black':'ecom__MG_7621'}
    for k,v in E.items(): sq(S+v+'.jpg',I+'o_'+k+'.jpg'); det(S+v+'.jpg',I+'d_'+k+'.jpg')
    grid([S+E[k]+'.jpg' for k in ['green','grey','blue','black']],I+'x_all.jpg')
    grid([S+E[k]+'.jpg' for k in ['green','grey','blue','black']],I+'d_all.jpg',logo=False,size=(1400,1050),cell=(640,440),gap=(680,500),org=(40,60))
    for k,v in {'top':'Grey__MG_7590','inner':'Grey__MG_7591','sole':'Green__MG_7928','pair':'Blue__MG_7655','back':'Black__MG_7617','box':'Green__MG_7935'}.items(): det(S+v+'.jpg',I+'d_'+k+'.jpg')
else:
    E={'black':'Black__MG_7512'}
    sq(S+E['black']+'.jpg',I+'o_black.jpg'); det(S+E['black']+'.jpg',I+'d_black.jpg')
    for k,v in {'side':'Black__MG_7513','inner':'Black__MG_7523','top':'Black__MG_7522','sole':'Black__MG_7514','pair':'Black__MG_7506','back':'Black__MG_7519','angle':'Black__MG_7914'}.items():
        sq(S+v+'.jpg',I+'o_'+k+'.jpg'); det(S+v+'.jpg',I+'d_'+k+'.jpg')
print(sorted(os.listdir(I)))
