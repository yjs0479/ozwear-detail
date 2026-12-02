exec(open('/home/claude/ozwear-detail/tools/r1202/mkimg_hdr.py').read())
# ASA056 Retro Socks — OMS 드롭박스 White BG small 번호(원래 번호) 기준
I=lambda n: S.index(f'small/{n:02d}.jpg')
sq(I(42),'o_cream.jpg'); sq(I(31),'x_both.jpg'); sq(I(19),'xc_pair.jpg'); sq(I(18),'xc_v.jpg'); sq(I(46),'xc_fold.jpg'); sq(I(48),'xc_roll.jpg'); sq(I(17),'xc_slouch.jpg')
sq(I(36),'o_brown.jpg'); sq(I(2),'xb_v.jpg'); sq(I(0),'xb_pair.jpg'); sq(I(39),'xb_fold.jpg'); sq(I(41),'xb_roll.jpg'); sq(I(10),'xb_slouch.jpg')
for i,n in [(42,'d_cream'),(36,'d_brown'),(31,'d_both'),(32,'d_both2'),(9,'d_toe'),(26,'d_rib'),(17,'d_slouch'),(10,'d_slouch_b'),(46,'d_fold'),(39,'d_fold_b')]: det(I(i),n+'.jpg')
