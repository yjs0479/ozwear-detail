exec(open('/home/claude/ozwear-detail/tools/r1202/mkimg_hdr.py').read())
# URA007 Navine 울 캐시미어 베레모 — small 00~07 Apricot(크림빛), 08~15 Brown(토프빛), 16~19 3색(와인 포함 — 안 씀), 20~23 박스
sq(3,'o_apricot.jpg'); sq(0,'xa_top.jpg'); sq(4,'xa_side.jpg'); sq(1,'xa_under.jpg'); sq(2,'xa_angle.jpg')
sq(10,'o_brown.jpg'); sq(9,'xb_top.jpg'); sq(12,'xb_side.jpg'); sq(8,'xb_under.jpg'); sq(11,'xb_angle.jpg'); sq(21,'x_box.jpg')
for i,n in [(3,'d_apricot'),(10,'d_brown'),(5,'d_knit_a'),(13,'d_knit_b'),(4,'d_side_a'),(12,'d_side_b'),(0,'d_top_a'),(9,'d_top_b'),(1,'d_under_a'),(21,'d_box')]: det(i,n+'.jpg')
