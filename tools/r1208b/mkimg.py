import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206j'); from common import *
code=sys.argv[1]; m=M(code)
if code=='EA4024':
    m.sq(8,'o_khaki.jpg'); m.sq(1,'o_black.jpg'); m.sq(14,'x_all.jpg'); m.sq(7,'x_pair_khaki.jpg'); m.sq(0,'x_pair_black.jpg')
    m.sq(10,'x_zip.jpg'); m.sq(12,'x_top.jpg'); m.sq(13,'x_sole.jpg'); m.sq(43,'x_back.jpg'); m.sq(32,'x_life_1.jpg',box=(40,120,960,960))
    for i,n in [(9,'d_side'),(11,'d_side2'),(12,'d_top'),(13,'d_sole'),(43,'d_back'),(1,'d_black'),(8,'d_khaki'),(7,'d_pair'),(31,'d_pair2')]: m.det(i,n+'.jpg')
    for i,n in [(49,'d_inner'),(38,'d_logo'),(48,'d_zip')]:
        im=Image.open(m.D+code+'_W/'+m.W[i]).convert('RGB'); w,h=im.size; s=min(w,h); im=im.crop(((w-s)//2,(h-s)//2,(w-s)//2+s,(h-s)//2+s)).resize((1000,1000),Image.LANCZOS); im.save(m.O+n+'.jpg',quality=92)
    m.dall(14)
print('ok',code)
