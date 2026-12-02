exec(open('/home/claude/ozwear-detail/tools/r1202/det_common_acc.py').read())
CODE='ASA041'; I='/home/claude/wASA041/img/'
P=dict(code=CODE,en='WOOLY',title=['양털 손목 파우치','미니 클러치','뽀글이 쉽스킨'],
 mat=['양털 일체 쉽스킨 겉감','소가죽 스트랩 · 극세사 안감'],chips=['파우치 1개','크림'],
 tag_eb='SHEEPSKIN · WRISTLET',tag_h=['손목에 걸고','가볍게 들어요'],
 tag_p=['뽀글뽀글한 양털 파우치에','소가죽 손목 스트랩을 달았어요.'],
 hero=I+'d_front.jpg',
 materials=[dict(pill='MATERIAL 01 · SHEEPSKIN',h='뽀글뽀글 양털 겉감',p=['겉감은 <b>양털 일체 쉽스킨</b>,','스트랩은 <b>소가죽</b>이에요.'],
   cards=[('양털 겉감','포근하고<br>따뜻한 느낌'),('손목 스트랩','소가죽<br>스트랩'),('지퍼 여밈','골드 지퍼<br>안심 수납')],photos=[I+'d_front.jpg',I+'d_close.jpg']),
  dict(pill='MATERIAL 02 · INSIDE',h='지퍼를 열면',p=['안쪽은 <b>극세사 원단</b> 안감.','폰·카드·립 제품을 넣기 좋아요.'],photos=[I+'d_open.jpg',I+'d_top.jpg']),
  dict(pill='MATERIAL 03 · LOGO',h='UGG 자수 가죽 태그',p=['지퍼 끝 <b>가죽 태그</b>에','UGG 로고 자수가 들어가요.'],photos=[I+'d_tag.jpg'])],
 logo_where='가죽 태그<br>UGG 로고',
 dark_h='손목에 거는<br><em>양털</em> 파우치',dark_p=['<b>뽀글이 양털</b>에 <b>소가죽 스트랩</b>.','선물용으로도 좋아요.'],
 points=[('양털','포근한 뽀글이 겉감.'),('손목 스트랩','가볍게 걸어요.'),('지퍼','골드 지퍼 여밈.'),('선물 포장','더스트백·박스.')],
 colors=[('크림','CREAM',I+'d_front.jpg')],
 details=[[I+'d_hand.jpg'],[I+'d_wrist.jpg'],[I+'d_box.jpg']],
 info=[('브랜드','AUSTRALIAN SHEPHERD® UGG<br>(에버어그)'),('모델','Wooly (울리)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('소재','겉감: 양털 일체 쉽스킨 / 스트랩: 소가죽(스플릿) / 안감: 극세사 원단 / 금속 장식'),('색상','크림'),('구성','파우치 1개')],
 size=dict(opts=['x'],note=['x']), sz=None)
make(CODE,P,['손에 쥐는 <b>미니 파우치</b> 크기예요 (손에 든 사진 참고).','<b>손목 스트랩</b>이 달려 있어요.','천연 양털이라 털 모양·색이 조금씩 달라요.'],'공급사에서 cm 크기 표기를 주지 않아 사진을 참고해 주세요.',
 care='<div class="t">가볍게 빗질</div><div class="d">털이 눌리면<br>부드럽게 빗어 주세요.</div>')
