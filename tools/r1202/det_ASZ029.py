exec(open('/home/claude/ozwear-detail/tools/r1202/det_common_acc.py').read())
CODE='ASZ029'; I='/home/claude/wASZ029/img/'
P=dict(code=CODE,en='EARPODS CASE',title=['미니백 이어폰 케이스','키링 · 가방 참','에어팟 수납'],
 mat=['PVC 가죽 질감 소재','실버 링 · 골드 잠금장식'],chips=['케이스 1개','4가지 컬러'],
 tag_eb='MINI BAG · CASE',tag_h=['미니 핸드백 모양','이어폰 케이스'],
 tag_p=['작은 핸드백 모양 케이스에','이어폰을 넣고 가방에 달아요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · PVC',h='가죽 질감 PVC',p=['겉감은 <b>가죽 질감 PVC</b>예요.','물기에 강하고 관리가 쉬워요.'],
   cards=[('미니백 모양','손잡이까지<br>그대로'),('잠금 장식','골드 턴락<br>포인트'),('실버 링','가방·열쇠에<br>바로 연결')],photos=[I+'d_black.jpg',I+'d_pink.jpg']),
  dict(pill='MATERIAL 02 · OPEN',h='뚜껑을 열면 수납',p=['뚜껑을 열고 <b>이어폰 케이스</b>를','쏙 넣어 다녀요.'],photos=[I+'d_open.jpg',I+'d_open2.jpg']),
  dict(pill='MATERIAL 03 · DETAIL',h='옆·바닥까지 꼼꼼하게',p=['바닥 <b>금속 징</b>과','옆면 스티치까지 미니백 그대로예요.'],photos=[I+'d_bottom.jpg'])],
 logo_where='메탈 태그<br>UGG 로고',
 dark_h='가방에 다는<br><em>미니백</em> 케이스',dark_p=['<b>이어폰 수납</b>과 <b>가방 꾸미기</b>를 한 번에.','선물용으로도 좋아요.'],
 points=[('미니백','핸드백 모양 그대로.'),('수납','이어폰 케이스 보관.'),('링','가방·열쇠에 연결.'),('4가지 컬러','블랙·핑크·브라운·토프.')],
 colors=[('블랙','BLACK',I+'d_black.jpg'),('핑크','PINK',I+'d_pink.jpg'),('브라운','BROWN',I+'d_brown.jpg'),('토프','TAUPE',I+'d_taupe.jpg')],
 details=[[I+'d_side.jpg'],[I+'d_angle.jpg']],
 info=[('브랜드','AUSTRALIAN SHEPHERD® UGG<br>(에버어그)'),('모델','EarPods Case (이어폰 케이스)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('소재','PVC'),('색상','블랙 / 핑크 / 브라운 / 토프'),('구성','케이스 키링 1개 (이어폰 미포함)')],
 size=dict(opts=['x'],note=['x']), sz=None)
make(CODE,P,['<b>미니 사이즈</b> 이어폰 케이스예요.','<b>케이스 키링 1개</b> 구성이에요. 이어폰은 들어 있지 않아요.','기종에 따라 맞지 않을 수 있어요.'],'공급사에서 cm 크기와 맞는 기종을 따로 표기하지 않았어요.',
 care='<div class="t">부드럽게 닦기</div><div class="d">마른 천이나<br>살짝 젖은 천으로 닦아요.</div>')
