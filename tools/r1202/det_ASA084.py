exec(open('/home/claude/ozwear-detail/tools/r1202/det_common_acc.py').read())
CODE='ASA084'; I='/home/claude/wASA084/img/'
P=dict(code=CODE,en='NORI',title=['뽀글이 반달 숄더백','크루아상 모양 가방','매듭 스트랩'],
 mat=['뽀글이 인조 퍼 겉감','극세사 안감 · 지퍼 여밈'],chips=['가방 1개','체스트넛'],
 tag_eb='TEDDY · SHOULDER BAG',tag_h=['어깨에 쏙','반달 모양 가방'],
 tag_p=['뽀글뽀글한 인조 퍼로 감싼','반달 모양 숄더백이에요.'],
 hero=I+'d_front.jpg',
 materials=[dict(pill='MATERIAL 01 · TEDDY',h='뽀글뽀글 퍼 겉감',p=['겉감은 <b>뽀글이 인조 퍼</b>,','칸칸이 나뉜 퀼팅 모양이에요.'],
   cards=[('뽀글이 퍼','포근하고<br>가벼운 느낌'),('매듭 스트랩','양쪽 매듭<br>포인트'),('지퍼 여밈','지퍼로<br>안심 수납')],photos=[I+'d_front.jpg',I+'d_top.jpg']),
  dict(pill='MATERIAL 02 · INSIDE',h='지퍼를 열면',p=['안쪽은 <b>극세사 원단</b> 안감.','폰·지갑·파우치를 넣기 좋아요.'],photos=[I+'d_open.jpg',I+'d_lining.jpg']),
  dict(pill='MATERIAL 03 · LOGO',h='UGG 로고 태그',p=['앞면과 안쪽에','<b>UGG 로고 태그</b>가 달려 있어요.'],photos=[I+'d_inside.jpg',I+'d_zip.jpg'])],
 logo_where='앞면 · 안쪽<br>UGG 로고 태그',
 dark_h='어깨에 메는<br><em>뽀글이</em> 반달백',dark_p=['<b>뽀글이 퍼</b>에 <b>매듭 스트랩</b>.','겨울 코디 포인트로 좋아요.'],
 points=[('뽀글이 퍼','포근한 겉감.'),('반달 모양','어깨에 쏙.'),('지퍼','안심 여밈.'),('선물 포장','더스트백·박스.')],
 colors=[('체스트넛','CHESTNUT',I+'d_front.jpg')],
 details=[[I+'d_lie.jpg'],[I+'d_knot.jpg'],[I+'d_box.jpg']],
 info=[('브랜드','AUSTRALIAN SHEPHERD® UGG<br>(에버어그)'),('모델','Nori (노리)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('소재','겉감: 인조 퍼(극세사 뽀글이) / 안감: 극세사 원단'),('색상','체스트넛'),('구성','가방 1개')],
 size=dict(opts=['x'],note=['x']), sz=None)
make(CODE,P,['어깨에 메는 <b>반달 모양 숄더백</b>이에요.','스트랩은 <b>몸판과 이어진 고정형</b>이에요.','폰·지갑·파우치가 들어가요.'],'공급사에서 cm 크기 표기를 주지 않아 사진을 참고해 주세요.',
 care='<div class="t">가볍게 빗질</div><div class="d">털이 눌리면<br>부드럽게 빗어 주세요.</div>')
