import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206d'); from common import *
m=M('EA4042')
m.sq(2,'o_black.jpg'); m.sq(18,'o_brown.jpg'); m.sq(9,'x_pair_black.jpg'); m.sq(25,'x_pair_brown.jpg')
m.sq(34,'x_all.jpg'); m.sq(12,'x_back_black.jpg'); m.sq(3,'x_zip_black.jpg'); m.sq(4,'x_sole.jpg'); m.sq(7,'x_inner.jpg'); m.sq(16,'x_top_black.jpg')
m.life(0,'x_life_black.jpg'); m.life(4,'x_life_brown.jpg'); m.life(27,'x_life_all.jpg'); m.life(16,'x_life_brown2.jpg'); m.life(30,'x_life_all2.jpg')
for i,n in [(2,'d_side'),(3,'d_side2'),(16,'d_top'),(4,'d_sole'),(12,'d_back'),(7,'d_inner'),(2,'d_black'),(18,'d_brown'),(9,'d_pair'),(30,'d_top2')]: m.det(i,n+'.jpg')
m.dall(34); print('ok')
