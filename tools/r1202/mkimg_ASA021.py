exec(open('/home/claude/ozwear-detail/tools/r1202/mkimg_hdr.py').read())
# ASA021 Knit Socks(레그워머) 베이지 — OMS 드롭박스 White BG small 원래 번호 기준
I=lambda n: S.index(f'small/{n:02d}.jpg')
sq(I(20),'o_beige.jpg'); sq(I(21),'x_boots.jpg'); sq(I(13),'x_boots2.jpg'); sq(I(5),'x_flat.jpg'); sq(I(3),'x_angle.jpg'); sq(I(4),'x_fold.jpg'); sq(I(24),'x_roll.jpg'); sq(I(15),'x_inside.jpg')
for i,n in [(20,'d_front'),(21,'d_boots'),(13,'d_boots2'),(0,'d_cuff'),(1,'d_stretch'),(2,'d_inside'),(7,'d_cable'),(16,'d_pair'),(24,'d_roll'),(15,'d_top')]: det(I(i),n+'.jpg')
