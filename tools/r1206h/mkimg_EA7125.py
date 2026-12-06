import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206h'); from common import *
m=M('EA7125')
for i,c in [(15,'brown'),(30,'beige')]: m.sq(i,f'o_{c}.jpg'); m.det(i,f'd_{c}.jpg')
for i,c in [(21,'brown'),(36,'beige')]: m.sq(i,f'x_pair_{c}.jpg')
m.sq(45,'x_all.jpg'); m.sq(17,'x_sole.jpg'); m.sq(27,'x_top.jpg'); m.sq(23,'x_back.jpg'); m.sq(29,'x_box.jpg',logo=False)
for i,c in [(3,'all'),(5,'brown'),(7,'beige'),(9,'detail')]: m.life(i,f'x_life_{c}.jpg')
for i,n in [(19,'d_side'),(27,'d_top'),(17,'d_sole'),(23,'d_back'),(21,'d_pair'),(34,'d_side2')]: m.det(i,n+'.jpg')
m.dall(45); print('ok')
