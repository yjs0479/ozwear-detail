import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206j'); from common import *
m=M('EA7034')
for i,c in [(6,'white'),(0,'black'),(12,'beige')]: m.sq(i,f'o_{c}.jpg'); m.det(i,f'd_{c}.jpg')
for i,c in [(10,'white'),(4,'black'),(16,'beige')]: m.sq(i,f'x_pair_{c}.jpg')
m.sq(18,'x_all.jpg'); m.sq(11,'x_sole.jpg'); m.sq(47,'x_top.jpg'); m.sq(32,'x_back.jpg'); m.sq(48,'x_box.jpg',logo=False)
for i,c in [(29,'all'),(8,'white'),(18,'black'),(22,'beige'),(36,'detail')]: m.life(i,f'x_life_{c}.jpg')
for i,n in [(7,'d_side'),(47,'d_top'),(11,'d_sole'),(32,'d_back'),(10,'d_pair'),(37,'d_side2')]: m.det(i,n+'.jpg')
m.dall(18); print('ok')
