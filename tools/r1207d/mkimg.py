import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206j'); from common import *
code=sys.argv[1]; m=M(code)
if code=='EA5064':
    for i,c in [(21,'sand'),(2,'chestnut')]: m.sq(i,f'o_{c}.jpg'); m.det(i,f'd_{c}.jpg')
    for i,c in [(27,'sand'),(8,'chestnut')]: m.sq(i,f'x_pair_{c}.jpg')
    m.sq(17,'x_all.jpg'); combo(m,[21,2],'d_all.jpg',dall=True)
    m.sq(23,'x_sole.jpg'); m.sq(33,'x_top.jpg'); m.sq(29,'x_back.jpg'); m.sq(35,'x_box.jpg',logo=False); m.sq(24,'x_inside.jpg')
    for i,c in [(13,'all'),(1,'sand'),(10,'chestnut'),(6,'detail')]: m.life(i,f'x_life_{c}.jpg',t=0.11,b=0.90)
    for i,n in [(25,'d_side'),(33,'d_top'),(23,'d_sole'),(29,'d_back'),(27,'d_pair'),(30,'d_side2')]: m.det(i,n+'.jpg')
if code=='EA7066':
    for i,c in [(46,'chocolate'),(30,'chestnut'),(65,'sand')]: m.sq(i,f'o_{c}.jpg'); m.det(i,f'd_{c}.jpg')
    for i,c in [(48,'chocolate'),(33,'chestnut'),(68,'sand')]: m.sq(i,f'x_pair_{c}.jpg')
    m.sq(57,'x_all.jpg'); m.dall(57,'d_all.jpg')
    m.sq(43,'x_sole.jpg'); m.sq(54,'x_top.jpg'); m.sq(52,'x_back.jpg'); m.sq(55,'x_box.jpg',logo=False)
    for i,c in [(29,'all'),(9,'chocolate'),(17,'sand'),(4,'chestnut'),(37,'detail')]: m.life(i,f'x_life_{c}.jpg',t=0.11,b=0.90)
    for i,n in [(41,'d_side'),(54,'d_top'),(43,'d_sole'),(52,'d_back'),(49,'d_pair'),(47,'d_side2')]: m.det(i,n+'.jpg')
print('ok',code)
