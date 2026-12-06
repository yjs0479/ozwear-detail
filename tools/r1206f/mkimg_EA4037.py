import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206f'); from common import *
m=M('EA4037')
for i,c in [(1,'black'),(8,'wheat'),(15,'cream'),(23,'grey')]: m.sq(i,f'o_{c}.jpg'); m.det(i,f'd_{c}.jpg')
for i,c in [(46,'black'),(62,'wheat'),(76,'cream'),(90,'grey')]: m.sq(i,f'x_pair_{c}.jpg')
m.sq(6,'x_sole.jpg'); m.sq(3,'x_side.jpg'); m.sq(55,'x_inside.jpg',logo=False)
# 4색 모음 (핑크 재고 없어 뺌)
c=Image.new('RGB',(1000,1000),'white')
for k,i in enumerate([1,8,15,23]):
    im=m.trim(i); im.thumbnail((440,380),Image.LANCZOS); x=(k%2)*500; y=170+(k//2)*400; c.paste(im,(x+30+(440-im.width)//2,y+(380-im.height)//2))
c.paste(LOGO,(1000-LOGO.width-40,36),LOGO); c.save(m.O+'x_all.jpg',quality=92)
c2=Image.new('RGB',(1400,1000),'white')
for k,i in enumerate([1,8,15,23]):
    im=m.trim(i); im.thumbnail((640,460),Image.LANCZOS); x=(k%2)*700; y=(k//2)*500; c2.paste(im,(x+30+(640-im.width)//2,y+20+(460-im.height)//2))
c2.save(m.O+'d_all.jpg',quality=92)
for i,c_ in [(14,'all'),(6,'black'),(24,'wheat'),(4,'cream'),(16,'grey'),(12,'detail')]: m.life(i,f'x_life_{c_}.jpg')
for i,n in [(2,'d_side'),(5,'d_top'),(6,'d_sole'),(55,'d_inside'),(48,'d_back'),(46,'d_pair')]: m.det(i,n+'.jpg')
print('ok')
