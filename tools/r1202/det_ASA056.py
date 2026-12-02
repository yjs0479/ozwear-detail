exec(open('/home/claude/ozwear-detail/tools/r1202/det_common_acc.py').read())
CODE='ASA056'; I='/home/claude/wASA056/img/'
P=dict(code=CODE,en='RETRO SOCKS',title=['코튼 니트 롱 양말','무릎 아래 니삭스','슬라우치 겨울 양말'],
 mat=['면 95% · 폴리에스터 4%','스판덱스 1%'],chips=['양말 1켤레','2가지 색'],
 tag_eb='COTTON KNIT · KNEE SOCKS',tag_h=['부드러운 코튼','도톰한 니트 양말'],
 tag_p=['면 95%로 짠 도톰한 니트 롱 양말.','길게 올리거나 내려서 신어요.'],
 hero=I+'d_both.jpg',
 materials=[dict(pill='MATERIAL 01 · COTTON',h='면 95% 니트',p=['<b>면 95%</b>에','<b>스판덱스</b>가 들어 신축성이 있어요.'],
   cards=[('코튼','부드러운<br>촉감'),('스판','늘어나는<br>신축성'),('롱 기장','무릎 아래<br>길이')],photos=[I+'d_toe.jpg',I+'d_rib.jpg']),
  dict(pill='STYLE · SLOUCH',h='내려 신으면 슬라우치',p=['발목에 주름지게 내려 신으면','<b>슬라우치 스타일</b>이에요.'],photos=[I+'d_slouch.jpg',I+'d_slouch_b.jpg']),
  dict(pill='LOGO · LABEL',h='UGG 로고 라벨',p=['양말 윗단에','<b>UGG 로고 라벨</b>이 달려 있어요.'],photos=[I+'d_fold.jpg',I+'d_fold_b.jpg'])],
 logo_where='윗단<br>UGG 로고 라벨',
 dark_h='부츠 안에도<br><em>코튼</em> 롱 양말',dark_p=['<b>면 95%</b> 도톰한 니트.','어그 부츠와 잘 어울려요.'],
 points=[('코튼 95%','부드러운 촉감.'),('롱 기장','무릎 아래까지.'),('슬라우치','내려 신어도 예뻐요.'),('2가지 색','크림 · 브라운.')],
 colors=[('크림','CREAM',I+'d_cream.jpg'),('브라운','BROWN',I+'d_brown.jpg')],
 details=[[I+'d_both2.jpg']],
 info=[('브랜드','AUSTRALIAN SHEPHERD® UGG<br>(에버어그)'),('모델','Retro Socks (레트로 삭스)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('소재','면 95% · 폴리에스터 4% · 스판덱스 1%'),('색상','크림 · 브라운'),('사이즈','FREE (원사이즈)'),('구성','양말 1켤레')],
 size=dict(opts=['x'],note=['x']), sz=None)
make(CODE,P,['<b>원사이즈(FREE)</b> 롱 양말이에요.','니트라 <b>신축성</b>이 있어요.','길이는 사진을 참고해 주세요.'],'공급사에서 cm 길이 표기를 주지 않아 사진을 참고해 주세요.',
 care='<div class="t">찬물 세탁</div><div class="d">뒤집어서 찬물에<br>세탁망에 넣어 빨아 주세요.</div>')
