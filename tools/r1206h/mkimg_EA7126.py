import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206h'); from common import *
m=M('EA7126')
for i,c in [(31,'black'),(15,'beige')]: m.sq(i,f'o_{c}.jpg'); m.det(i,f'd_{c}.jpg')
for i,c in [(37,'black'),(21,'beige')]: m.sq(i,f'x_pair_{c}.jpg')
m.sq(47,'x_all.jpg'); m.sq(33,'x_sole.jpg'); m.sq(42,'x_top.jpg'); m.sq(39,'x_back.jpg'); m.sq(44,'x_box.jpg',logo=False)
for i,c in [(3,'all'),(6,'black'),(9,'beige'),(5,'detail')]: m.life(i,f'x_life_{c}.jpg')
for i,n in [(35,'d_side'),(42,'d_top'),(33,'d_sole'),(39,'d_back'),(37,'d_pair'),(40,'d_side2')]: m.det(i,n+'.jpg')
m.dall(47); print('ok')
