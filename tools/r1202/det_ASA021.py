exec(open('/home/claude/ozwear-detail/tools/r1202/det_common_acc.py').read())
CODE='ASA021'; I='/home/claude/wASA021/img/'
P=dict(code=CODE,en='KNIT SOCKS',title=['꽈배기 니트 레그워머','부츠 위로 쌓아 신는','롱 니트 워머'],
 mat=['폴리에스터 니트','스트라이프 밴드 · UGG 라벨'],chips=['1켤레','베이지'],
 tag_eb='CABLE KNIT · LEG WARMER',tag_h=['부츠 위로 쌓아','따뜻하게'],
 tag_p=['꽈배기 무늬 롱 니트 워머.','어그 부츠 위로 주름지게 신어요.'],
 hero=I+'d_boots.jpg',
 materials=[dict(pill='MATERIAL · CABLE KNIT',h='꽈배기 니트',p=['겉은 <b>꽈배기 무늬 니트</b>,','윗단은 <b>스트라이프 밴드</b>예요.'],
   cards=[('꽈배기','입체적인<br>니트 무늬'),('스트라이프','윗단<br>포인트'),('롱 기장','무릎 위까지<br>쌓아 신기')],photos=[I+'d_cable.jpg',I+'d_cuff.jpg']),
  dict(pill='STYLE · WITH BOOTS',h='부츠와 함께',p=['부츠 위로 내려 쌓으면','<b>슬라우치 레그워머</b> 스타일.'],photos=[I+'d_boots2.jpg',I+'d_top.jpg']),
  dict(pill='DETAIL · STRETCH',h='늘어나는 밴드',p=['윗단 밴드가','<b>늘어나</b> 편하게 신어요.'],photos=[I+'d_stretch.jpg',I+'d_inside.jpg'])],
 logo_where='윗단<br>UGG 라벨',
 dark_h='어그 부츠 위에<br><em>니트</em> 레그워머',dark_p=['<b>꽈배기 니트</b>에 <b>스트라이프 밴드</b>.','겨울 코디 포인트로 좋아요.'],
 points=[('꽈배기 니트','입체 무늬.'),('스트라이프','윗단 포인트.'),('롱 기장','쌓아 신기.'),('부츠 코디','어그와 찰떡.')],
 colors=[('베이지','BEIGE',I+'d_front.jpg')],
 details=[[I+'d_pair.jpg'],[I+'d_roll.jpg']],
 info=[('브랜드','AUSTRALIAN SHEPHERD® UGG<br>(에버어그)'),('모델','Knit Socks (니트 삭스)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('소재','폴리에스터'),('색상','베이지'),('사이즈','FREE (원사이즈)'),('구성','레그워머 1켤레 (부츠 미포함)')],
 size=dict(opts=['x'],note=['x']), sz=None)
make(CODE,P,['<b>원사이즈(FREE)</b> 레그워머예요.','발이 없는 <b>워머</b> 형태예요.','사진 속 부츠는 포함되지 않아요.'],'공급사에서 cm 길이 표기를 주지 않아 사진을 참고해 주세요.',
 care='<div class="t">손세탁 · 뉘어 말리기</div><div class="d">미지근한 물에<br>살살 눌러 빨아 주세요.</div>')
