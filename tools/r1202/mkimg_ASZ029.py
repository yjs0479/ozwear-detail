exec(open('/home/claude/ozwear-detail/tools/r1202/mkimg_hdr.py').read())
# ASZ029 EarPods Case: black 0-6, pink 7-13(13 amazon), brown 14-20(14 amazon), taupe 21-26, 27 = 4색 모음
C={'black':(0,6,3,2,4,5),'pink':(13,12,9,8,10,11),'brown':(14,20,17,16,18,19),'taupe':(21,26,23,22,24,25)}
for n,(f,o,s,b,bt,a) in C.items():
    sq(f,'o_'+n+'.jpg'); sq(o,'x_open_'+n+'.jpg'); sq(a,'x_angle_'+n+'.jpg'); sq(bt,'x_bottom_'+n+'.jpg'); det(f,'d_'+n+'.jpg')
sq(27,'x_all.jpg'); det(27,'d_all.jpg'); det(6,'d_open.jpg'); det(26,'d_open2.jpg'); det(3,'d_side.jpg'); det(24,'d_bottom.jpg'); det(19,'d_angle.jpg'); det(1,'d_ring.jpg')
