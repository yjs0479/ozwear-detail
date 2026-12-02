exec(open('/home/claude/ozwear-detail/tools/r1202/det_common_acc.py').read())
CODE='ASZ019'; I='/home/claude/wASZ019/img/'
P=dict(code=CODE,en='SHEEP KEYRING',title=['양털 양 인형 키링','가방 참 · 백참','폭신한 쉽스킨'],
 mat=['쉽스킨(양털 일체) 몸통','극세사 원단 얼굴·다리'],chips=['키링 1개','3가지 컬러'],
 tag_eb='SHEEPSKIN · BAG CHARM',tag_h=['가방에 달면','포근한 양 한 마리'],
 tag_p=['양털로 만든 몸통에','길쭉한 다리가 귀여운 양 키링이에요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · SHEEPSKIN',h='폭신한 양털 몸통',p=['몸통은 <b>쉽스킨(양털 일체)</b>,','얼굴·다리는 <b>극세사 원단</b>이에요.'],
   cards=[('양털 몸통','폭신하고<br>보들보들'),('골드 링','가방·열쇠에<br>바로 연결'),('UGG 라벨','라벨 스트랩<br>포인트')],photos=[I+'d_brown.jpg',I+'d_cream.jpg']),
  dict(pill='MATERIAL 02 · SIDE',h='옆모습도 귀여운',p=['동글동글한 몸에 <b>꼬리</b>까지.','어느 쪽에서 봐도 귀여워요.'],photos=[I+'d_side_latte.jpg',I+'d_back.jpg']),
  dict(pill='MATERIAL 03 · DETAIL',h='흔들리는 긴 다리',p=['가방에 달면 <b>긴 다리</b>가','달랑달랑 흔들려요.'],photos=[I+'d_lie.jpg'])],
 logo_where='라벨 스트랩<br>UGG 로고',
 dark_h='가방에 다는<br><em>양털</em> 양 키링',dark_p=['<b>폭신한 양털</b>에 <b>골드 링</b>.','선물용으로도 좋아요.'],
 points=[('양털','폭신하고 부드러워요.'),('골드 링','가방·열쇠에 연결.'),('양 인형','호주 감성 포인트.'),('3가지 컬러','브라운 · 크림 · 라떼.')],
 colors=[('브라운','BROWN',I+'d_brown.jpg'),('크림','CREAM',I+'d_cream.jpg'),('라떼','LATTE',I+'d_latte.jpg')],
 details=[[I+'d_side_brown.jpg'],[I+'d_bottom.jpg']],
 info=[('브랜드','AUSTRALIAN SHEPHERD® UGG<br>(에버어그)'),('모델','Sheep Keyring (양 키링)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('소재','몸통: 쉽스킨(양털 일체) / 얼굴·다리: 극세사 원단'),('색상','브라운 / 크림 / 라떼'),('크기','약 31 × 8cm (링 포함, 손으로 잰 값)'),('구성','키링 1개')],
 size=dict(opts=['x'],note=['x']), sz=None)
make(CODE,P,['링 포함 길이 <b>약 31cm</b>, 몸통 폭 <b>약 8cm</b>예요.','<b>키링 1개</b> 구성이에요.','천연 양털이라 털 모양·색이 조금씩 달라요.'],'공급사가 손으로 잰 크기라 1~2cm 차이가 있을 수 있어요.',
 care='<div class="t">가볍게 빗질</div><div class="d">털이 눌리면<br>부드럽게 빗어 주세요.</div>')
