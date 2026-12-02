exec(open('/home/claude/ozwear-detail/tools/r1202/mkimg_hdr.py').read())
# ASZ019 Sheep Keyrings: brown 0-6, cream 7-13, latte 14-20 (21 그룹사진 = 그레이 포함 → 안 씀)
C={'brown':(0,3,5,4,6,1),'cream':(7,10,12,11,13,8),'latte':(14,17,19,18,20,15)}
for n,(f,s,l,b,bt,f2) in C.items():
    sq(f,'o_'+n+'.jpg'); sq(s,'x_'+n+'2.jpg'); sq(l,'x_lie_'+n+'.jpg'); sq(b,'x_back_'+n+'.jpg'); det(f2,'d_'+n+'.jpg'); det(s,'d_side_'+n+'.jpg')
row([1,8,15],'x_all.jpg'); rowd([1,8,15],'d_all.jpg'); det(5,'d_lie.jpg'); det(13,'d_bottom.jpg'); det(18,'d_back.jpg')
