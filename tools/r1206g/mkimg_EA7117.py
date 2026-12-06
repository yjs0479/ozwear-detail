import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206g'); from common import *
m=M('EA7117')
for i,c in [(3,'chestnut'),(9,'chocolate'),(15,'sand')]: m.sq(i,f'o_{c}.jpg'); m.det(i,f'd_{c}.jpg')
for i,c in [(0,'chestnut'),(1,'chocolate'),(21,'sand')]: m.sq(i,f'x_pair_{c}.jpg')
m.sq(69,'x_all.jpg'); m.sq(7,'x_sole.jpg'); m.sq(6,'x_top.jpg'); m.sq(50,'x_strap.jpg'); m.sq(35,'x_box.jpg',logo=False); m.sq(30,'x_front.jpg')
for i,n in [(2,'d_side'),(6,'d_top'),(7,'d_sole'),(50,'d_strap'),(30,'d_front'),(18,'d_top2'),(12,'d_top3')]: m.det(i,n+'.jpg')
m.dall(67); print('ok')
