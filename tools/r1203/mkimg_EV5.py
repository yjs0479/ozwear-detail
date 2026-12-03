# 12/03 21:52 등록: URA003·ASZ024·ASZ057·ASA078·URA004 — OMS 드롭박스 White BG, small/NNN.jpg (원래 zip 번호)
import sys, os
os.chdir('/home/claude/w' + sys.argv[1])
exec(open('/home/claude/ozwear-detail/tools/r1202/mkimg_hdr.py').read())
I = lambda n: S.index(f'small/{n:03d}.jpg')
c = sys.argv[1]
if c == 'URA003':
    sq(I(50), 'o_brown.jpg'); sq(I(41), 'x_slouch.jpg'); sq(I(49), 'x_cuff.jpg'); sq(I(52), 'x_reverse.jpg'); sq(I(53), 'x_side.jpg'); sq(I(48), 'x_inside.jpg'); sq(I(26), 'x_box.jpg'); sq(I(22), 'x_cuff2.jpg')
    for i, n in [(50, 'd_brown'), (41, 'd_slouch'), (49, 'd_cuff'), (52, 'd_reverse'), (48, 'd_inside'), (24, 'd_knit'), (26, 'd_box'), (53, 'd_side')]: det(I(i), n + '.jpg')
elif c == 'ASZ024':
    sq(I(26), 'o_chestnut.jpg'); sq(I(19), 'x_front.jpg'); sq(I(11), 'x_side.jpg'); sq(I(29), 'x_sole.jpg'); sq(I(28), 'x_back.jpg'); sq(I(15), 'x_ring.jpg'); sq(I(12), 'x_front2.jpg'); sq(I(1), 'x_pouch.jpg')
    for i, n in [(26, 'd_main'), (19, 'd_front'), (29, 'd_sole'), (28, 'd_back'), (15, 'd_ring'), (1, 'd_pouch'), (11, 'd_side')]: det(I(i), n + '.jpg')
elif c == 'ASZ057':
    sq(I(17), 'o_chocolate.jpg'); sq(I(3), 'x_side.jpg'); sq(I(7), 'x_face.jpg'); sq(I(11), 'x_belly.jpg'); sq(I(6), 'x_back.jpg'); sq(I(19), 'x_angle.jpg'); sq(I(13), 'x_hand.jpg'); sq(I(16), 'x_ring.jpg')
    for i, n in [(17, 'd_main'), (3, 'd_side'), (7, 'd_face'), (11, 'd_belly'), (6, 'd_back'), (13, 'd_hand'), (15, 'd_ring'), (16, 'd_ring2'), (9, 'd_tail')]: det(I(i), n + '.jpg')
elif c == 'ASA078':
    sq(I(14), 'o_black.jpg'); sq(I(16), 'x_front.jpg'); sq(I(4), 'x_angle.jpg'); sq(I(18), 'x_back.jpg'); sq(I(12), 'x_under.jpg'); sq(I(13), 'x_side.jpg'); sq(I(1), 'x_side2.jpg')
    for i, n in [(14, 'd_main'), (16, 'd_front'), (18, 'd_back'), (5, 'd_strap'), (6, 'd_inner'), (12, 'd_under'), (2, 'd_logo'), (10, 'd_buckle')]: det(I(i), n + '.jpg')
elif c == 'URA004':
    sq(I(57), 'o_caramel.jpg'); sq(I(58), 'o_darkgrey.jpg'); sq(I(78), 'xc_cross.jpg'); sq(I(79), 'xc_flat.jpg'); sq(I(77), 'xc_pair.jpg'); sq(I(85), 'xg_cross.jpg'); sq(I(86), 'xg_flat.jpg'); sq(I(84), 'xg_pair.jpg'); sq(I(1), 'x_pack.jpg')
    for i, n in [(57, 'd_caramel'), (58, 'd_darkgrey'), (35, 'd_heel_c'), (36, 'd_stretch_c'), (81, 'd_rib_c'), (41, 'd_heel_g'), (45, 'd_stretch_g'), (43, 'd_rib_g'), (1, 'd_pack')]: det(I(i), n + '.jpg')
print(c, sorted(os.listdir('img')))
