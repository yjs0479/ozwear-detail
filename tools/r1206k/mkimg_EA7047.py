import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206j'); from common import *
m=M('EA7047')
for i,c in [(13,'nude'),(1,'black'),(7,'cream')]: m.sq(i,f'o_{c}.jpg'); m.det(i,f'd_{c}.jpg')
for i,c in [(21,'nude'),(0,'black'),(20,'cream')]: m.sq(i,f'x_pair_{c}.jpg')
m.sq(19,'x_all.jpg'); m.sq(18,'x_sole.jpg'); m.sq(17,'x_top.jpg'); m.sq(43,'x_back.jpg')
for i,c in [(37,'nude'),(12,'cream'),(13,'detail')]: m.life(i,f'x_life_{c}.jpg')
m.sq(32,'x_life_all.jpg'); m.sq(24,'x_life_black.jpg')
for i,n in [(14,'d_side'),(17,'d_top'),(18,'d_sole'),(43,'d_back'),(22,'d_pair'),(15,'d_side2')]: m.det(i,n+'.jpg')
m.dall(19); print('ok')
