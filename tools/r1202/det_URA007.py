exec(open('/home/claude/ozwear-detail/tools/r1202/det_common_acc.py').read())
CODE='URA007'; I='/home/claude/wURA007/img/'
P=dict(code=CODE,en='NAVINE',title=['울 캐시미어 베레모','꽃잎 패턴 니트','겨울 여성 모자'],
 mat=['메리노울 68.9%','캐시미어 31.1%'],chips=['모자 1개','2가지 색'],
 tag_eb='MERINO WOOL · CASHMERE',tag_h=['부드러운 캐시미어','꽃잎 무늬 베레모'],
 tag_p=['메리노울과 캐시미어로 짠','꽃잎 패턴 니트 베레모예요.'],
 hero=I+'d_apricot.jpg',
 materials=[dict(pill='MATERIAL 01 · WOOL + CASHMERE',h='울 캐시미어 니트',p=['<b>메리노울 68.9%</b>에','<b>캐시미어 31.1%</b>를 섞었어요.'],
   cards=[('메리노울','포근하고<br>따뜻하게'),('캐시미어','부드러운<br>촉감'),('꽃잎 패턴','입체적인<br>니트 무늬')],photos=[I+'d_knit_a.jpg',I+'d_knit_b.jpg']),
  dict(pill='MATERIAL 02 · SHAPE',h='쓰기 쉬운 베레모',p=['살짝 기울여 쓰면','<b>자연스러운 베레모 핏</b>이에요.'],photos=[I+'d_side_a.jpg',I+'d_side_b.jpg']),
  dict(pill='MATERIAL 03 · INSIDE',h='안쪽 밴드',p=['안쪽은 <b>골지 밴드</b>라','머리에 편하게 맞아요.'],photos=[I+'d_under_a.jpg'])],
 logo_where='안쪽<br>브랜드 라벨',
 dark_h='겨울 코디에<br><em>캐시미어</em> 베레모',dark_p=['<b>메리노울</b>과 <b>캐시미어</b>.','코트·니트 어디에나 잘 어울려요.'],
 points=[('캐시미어','부드러운 촉감.'),('메리노울','포근한 보온.'),('꽃잎 패턴','입체 니트.'),('선물 포장','브랜드 박스.')],
 colors=[('애프리콧(크림)','APRICOT',I+'d_apricot.jpg'),('브라운(토프)','BROWN',I+'d_brown.jpg')],
 details=[[I+'d_top_a.jpg',I+'d_top_b.jpg'],[I+'d_box.jpg']],
 info=[('브랜드','AUSTRALIAN SHEPHERD® UGG<br>(에버어그) 어반 라인'),('모델','Navine (나빈)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('소재','메리노울 68.9% · 캐시미어 31.1%'),('색상','애프리콧(크림) · 브라운(토프)'),('사이즈','FREE (원사이즈)'),('구성','모자 1개')],
 size=dict(opts=['x'],note=['x']), sz=None)
make(CODE,P,['<b>원사이즈(FREE)</b> 베레모예요.','니트라 <b>신축성</b>이 있어요.','사진의 색은 조명에 따라 조금 다를 수 있어요.'],'공급사에서 cm 둘레 표기를 주지 않아 사진을 참고해 주세요.',
 care='<div class="t">손세탁 · 뉘어 말리기</div><div class="d">미지근한 물에 울 세제로<br>살살 눌러 빨아 주세요.</div>')
