import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206j'); from common import *
code=sys.argv[1]; m=M(code)
m.sq(0,'o_black.jpg'); m.sq(19,'x_all.jpg'); m.sq(9,'x_side.jpg'); m.sq(21,'x_top.jpg'); m.sq(18,'x_back.jpg'); m.sq(22,'x_angle.jpg'); m.sq(20,'x_pair.jpg'); m.sq(11,'x_sole.jpg'); m.sq(24,'x_insole.jpg')
m.life(0,'x_life_1.jpg',t=0.12,b=0.90)
for i,n in [(9,'d_side'),(15,'d_side2'),(21,'d_top'),(11,'d_sole'),(18,'d_back'),(17,'d_pair'),(5,'d_inner'),(24,'d_insole'),(0,'d_black')]: m.det(i,n+'.jpg')
m.dall(16)
print('ok',code)
from PIL import Image
im=Image.open('/home/claude/dl/EA5046N_F/f00.jpg').convert('RGB'); im.crop((60,760,1860,2560)).resize((1000,1000),Image.LANCZOS).save(m.O+'x_life_1.jpg',quality=92)  # NO.코드·@EVERAU·잡지 글자 잘라냄
