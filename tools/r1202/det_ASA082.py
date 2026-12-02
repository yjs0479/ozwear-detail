exec(open('/home/claude/ozwear-detail/tools/r1202/det_common_acc.py').read())
CODE='ASA082'; I='/home/claude/wASA082/img/'
P=dict(code=CODE,en='ORVEN',title=['쉽스킨 반달 숄더백','양가죽 크루아상백','소가죽 스트랩'],
 mat=['쉽스킨(양가죽) 겉감','소가죽 스트랩 · 극세사 안감'],chips=['가방 1개','초콜릿'],
 tag_eb='SHEEPSKIN · SHOULDER BAG',tag_h=['부드러운 양가죽','반달 모양 가방'],
 tag_p=['결이 살아 있는 쉽스킨으로 만든','반달 모양 숄더백이에요.'],
 hero=I+'d_front.jpg',
 materials=[dict(pill='MATERIAL 01 · SHEEPSKIN',h='쉽스킨 겉감',p=['겉감은 <b>쉽스킨(양가죽)</b>,','은은한 무늬가 있는 스웨이드 느낌이에요.'],
   cards=[('양가죽','부드럽고<br>가벼운 느낌'),('소가죽 스트랩','길이 조절<br>탈부착'),('지퍼 여밈','지퍼로<br>안심 수납')],photos=[I+'d_front.jpg',I+'d_logo.jpg']),
  dict(pill='MATERIAL 02 · INSIDE',h='지퍼를 열면',p=['안쪽은 <b>극세사 원단</b> 안감,','<b>지퍼 안주머니</b>가 있어요.'],photos=[I+'d_open.jpg',I+'d_pocket.jpg']),
  dict(pill='MATERIAL 03 · STRAP',h='소가죽 스트랩',p=['스트랩은 <b>소가죽</b>이고','<b>길이 조절 · 탈부착</b>이 돼요.'],photos=[I+'d_strap.jpg',I+'d_strap2.jpg'])],
 logo_where='앞면 · 안쪽<br>UGG 로고',
 dark_h='어깨에 메는<br><em>양가죽</em> 반달백',dark_p=['<b>쉽스킨 겉감</b>에 <b>소가죽 스트랩</b>.','데일리로 들기 좋아요.'],
 points=[('쉽스킨','부드러운 양가죽.'),('반달 모양','어깨에 쏙.'),('소가죽 스트랩','길이 조절.'),('선물 포장','더스트백·박스.')],
 colors=[('초콜릿','CHOCOLATE',I+'d_front.jpg')],
 details=[[I+'d_hang.jpg'],[I+'d_side.jpg'],[I+'d_box.jpg']],
 info=[('브랜드','AUSTRALIAN SHEPHERD® UGG<br>(에버어그)'),('모델','Orven (오르벤)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('소재','겉감: 쉽스킨(양가죽) / 안감: 극세사 원단 / 스트랩: 소가죽'),('색상','초콜릿'),('구성','가방 1개 · 스트랩 1개')],
 size=dict(opts=['x'],note=['x']), sz=None)
make(CODE,P,['어깨에 메는 <b>반달 모양 숄더백</b>이에요.','스트랩은 <b>길이 조절 · 탈부착</b>이 돼요.','폰·지갑·파우치가 들어가요.'],'공급사에서 cm 크기 표기를 주지 않아 사진을 참고해 주세요.',
 care='<div class="t">가볍게 털기</div><div class="d">먼지는 부드러운 솔로<br>가볍게 털어 주세요.</div>')
