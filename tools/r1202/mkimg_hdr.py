import numpy as np, glob
from PIL import Image
S=sorted(glob.glob("small/*.jpg")); LOGO=Image.open("logo.png")
def trim(p):
    im=Image.open(p).convert("RGB"); a=np.asarray(im).astype(int); m=a.min(axis=2)<235; ys,xs=np.where(m)
    return im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
def sq(i,out,box=(90,190,910,940)):
    im=trim(S[i]); x0,y0,x1,y1=box; im.thumbnail((x1-x0,y1-y0),Image.LANCZOS)
    c=Image.new("RGB",(1000,1000),"white"); c.paste(im,(x0+(x1-x0-im.width)//2,y0+(y1-y0-im.height)//2)); c.paste(LOGO,(660,28),LOGO); c.save("img/"+out,quality=92)
def det(i,out):
    im=trim(S[i]); w,h=im.size; e=int(max(w,h)*0.05); c=Image.new("RGB",(w+2*e,h+2*e),"white"); c.paste(im,(e,e)); c.thumbnail((1400,1400)); c.save("img/"+out,quality=92)
def row(idx,out,box=(60,230,940,900)):
    ims=[trim(S[i]) for i in idx]; x0,y0,x1,y1=box; n=len(ims); gw=(x1-x0)//n
    c=Image.new("RGB",(1000,1000),"white")
    for k,im in enumerate(ims):
        im.thumbnail((gw-20,y1-y0),Image.LANCZOS); c.paste(im,(x0+k*gw+(gw-im.width)//2,y1-im.height))
    c.paste(LOGO,(660,28),LOGO); c.save("img/"+out,quality=92)
def rowd(idx,out):
    ims=[trim(S[i]) for i in idx]; h=900; ims=[im.resize((int(im.width*h/im.height),h)) for im in ims]; W=sum(i.width for i in ims)+60*(len(ims)+1)
    c=Image.new("RGB",(W,h+120),"white"); x=60
    for im in ims: c.paste(im,(x,60)); x+=im.width+60
    c.thumbnail((1400,1400)); c.save("img/"+out,quality=92)
