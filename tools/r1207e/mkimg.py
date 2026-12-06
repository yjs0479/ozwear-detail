import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206j'); from common import *
code=sys.argv[1]; m=M(code)
if code=='EA7075':
    for i,c in [(55,'chestnut'),(62,'chocolate'),(70,'sand')]: m.sq(i,f'o_{c}.jpg'); m.det(i,f'd_{c}.jpg')
    for i,c in [(54,'chestnut'),(61,'chocolate'),(69,'sand')]: m.sq(i,f'x_pair_{c}.jpg')
    m.sq(68,'x_all.jpg'); m.dall(68,'d_all.jpg')
    m.sq(60,'x_sole.jpg'); m.sq(59,'x_top.jpg'); m.sq(57,'x_back.jpg'); m.sq(18,'x_box.jpg',logo=False)
    for i,c in [(13,'all'),(9,'chestnut'),(6,'sand'),(20,'chocolate'),(23,'detail')]: m.life(i,f'x_life_{c}.jpg',t=0.11,b=0.90)
    for i,n in [(56,'d_side'),(59,'d_top'),(60,'d_sole'),(57,'d_back'),(54,'d_pair'),(63,'d_side2')]: m.det(i,n+'.jpg')
if code=='EAA043':
    for i,c in [(39,'camel'),(48,'chocolate'),(33,'black')]: m.sq(i,f'o_{c}.jpg'); m.det(i,f'd_{c}.jpg')
    for i,c in [(42,'camel'),(49,'chocolate'),(35,'black')]: m.sq(i,f'x_{c}2.jpg')
    m.sq(52,'x_all.jpg'); m.dall(52,'d_all.jpg')
    for i,c in [(4,'all'),(8,'camel'),(11,'chocolate'),(1,'black'),(5,'all2')]: m.life(i,f'x_life_{c}.jpg',t=0.11,b=0.90)
    for i,n in [(16,'d_knit'),(15,'d_cuff'),(14,'d_pom'),(36,'d_inside')]: m.det(i,n+'.jpg')
print('ok',code)
