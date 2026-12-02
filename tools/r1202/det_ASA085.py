exec(open('/home/claude/ozwear-detail/tools/r1202/det_common_acc.py').read())
CODE='ASA085'; I='/home/claude/wASA085/img/'
P=dict(code=CODE,en='NOMI',title=['퍼 반달 숄더백','길이 조절 스트랩','보들보들 인조 퍼'],
 mat=['부드러운 인조 퍼 겉감','소가죽 스트랩 · 피치스킨 안감'],chips=['가방 1개','브라운'],
 tag_eb='FAUX FUR · SHOULDER BAG',tag_h=['보들보들','퍼 반달 가방'],
 tag_p=['부드러운 인조 퍼 반달백에','소가죽 스트랩을 달았어요.'],
 hero=I+'d_front.jpg',
 materials=[dict(pill='MATERIAL 01 · FAUX FUR',h='보들보들 퍼 겉감',p=['겉감은 <b>부드러운 인조 퍼</b>,','스트랩은 <b>소가죽</b>이에요.'],
   cards=[('인조 퍼','보들보들<br>부드러운 촉감'),('소가죽 스트랩','길이 조절<br>버클'),('지퍼 여밈','지퍼로<br>안심 수납')],photos=[I+'d_front.jpg',I+'d_lie.jpg']),
  dict(pill='MATERIAL 02 · STRAP',h='고리로 거는 스트랩',p=['양쪽 <b>금속 고리</b>로 연결되고,','<b>버클</b>로 길이를 맞춰요.'],photos=[I+'d_clasp.jpg',I+'d_buckle.jpg']),
  dict(pill='MATERIAL 03 · INSIDE',h='지퍼를 열면',p=['안쪽은 <b>피치스킨 원단</b> 안감,','<b>지퍼 안주머니</b>가 있어요.'],photos=[I+'d_open.jpg',I+'d_inside.jpg'])],
 logo_where='안쪽<br>UGG 로고 태그',
 dark_h='어깨에 메는<br><em>퍼</em> 반달백',dark_p=['<b>보들보들 퍼</b>에 <b>소가죽 스트랩</b>.','겨울 코디 포인트로 좋아요.'],
 points=[('인조 퍼','부드러운 겉감.'),('길이 조절','버클 스트랩.'),('안주머니','지퍼 포켓.'),('선물 포장','더스트백·박스.')],
 colors=[('브라운','BROWN',I+'d_front.jpg')],
 details=[[I+'d_strap.jpg'],[I+'d_zip.jpg'],[I+'d_top.jpg'],[I+'d_box.jpg']],
 info=[('브랜드','AUSTRALIAN SHEPHERD® UGG<br>(에버어그)'),('모델','Nomi (노미)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('소재','겉감: 인조 퍼 / 스트랩: 소가죽 / 안감: 피치스킨 원단 / 금속 장식'),('색상','브라운'),('구성','가방 1개')],
 size=dict(opts=['x'],note=['x']), sz=None)
make(CODE,P,['어깨에 메는 <b>반달 모양 숄더백</b>이에요.','<b>버클로 스트랩 길이</b>를 맞출 수 있어요.','폰·지갑·파우치가 들어가요.'],'공급사에서 cm 크기 표기를 주지 않아 사진을 참고해 주세요.',
 care='<div class="t">가볍게 빗질</div><div class="d">털이 눌리면<br>부드럽게 빗어 주세요.</div>')
