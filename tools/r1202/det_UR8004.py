exec(open('/home/claude/ozwear-detail/tools/r1202/det_common_acc.py').read())
CODE='UR8004'; I='/home/claude/wUR8004/img/'
P=dict(code=CODE,en='URBAN CASHMERE SHAWL',title=['캐시미어 숄','멀티 스타일 니트 숄','단추로 4가지 연출'],
 mat=['캐시미어 니트','진주 단추 · 가죽 로고 패치'],chips=['숄 1개','2가지 색'],
 tag_eb='CASHMERE · MULTI-WAY SHAWL',tag_h=['하나로 여러 가지','캐시미어 숄'],
 tag_p=['단추를 채우는 방법에 따라','숄·가디건·케이프·머플러로 써요.'],
 hero=I+'d_both.jpg',
 materials=[dict(pill='STYLE 01 · CARDIGAN',h='가디건처럼',p=['어깨에 걸치고 단추를 채우면','<b>가디건 스타일</b>이에요.'],
   cards=[('캐시미어','부드러운<br>촉감'),('진주 단추','여러 가지<br>연출'),('가벼운 니트','가방에<br>쏙')],photos=[I+'d_cardi.jpg',I+'d_halter.jpg']),
  dict(pill='STYLE 02 · CAPE',h='케이프처럼',p=['목에 감고 단추를 채우면','<b>케이프 스타일</b>이에요.'],photos=[I+'d_cape.jpg',I+'d_cape_g.jpg']),
  dict(pill='STYLE 03 · SCARF',h='머플러처럼',p=['길게 둘러','<b>머플러</b>로도 써요.'],photos=[I+'d_scarf.jpg',I+'d_scarf_g.jpg'])],
 logo_where='앞면<br>UGG 가죽 패치',
 dark_h='하나로 여러 가지<br><em>캐시미어</em> 숄',dark_p=['<b>캐시미어 니트</b>에 <b>진주 단추</b>.','계절 사이 겉옷으로 좋아요.'],
 points=[('캐시미어','부드러운 니트.'),('4가지 연출','단추로 변신.'),('넉넉한 크기','171 × 73cm.'),('가벼움','가방에 쏙.')],
 colors=[('카멜','CAMEL',I+'d_camel.jpg'),('라이트그레이','LIGHT GREY',I+'d_grey.jpg')],
 details=[[I+'d_back.jpg'],[I+'d_both.jpg']],
 info=[('브랜드','AUSTRALIAN SHEPHERD® UGG<br>(에버어그) 어반 라인'),('모델','Urban Cashmere Shawl'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('소재','캐시미어 니트 (공급사 혼용률 표기 없음)'),('크기','길이 171cm · 폭 73cm'),('색상','카멜 · 라이트그레이'),('구성','숄 1개')],
 size=dict(opts=['x'],note=['x']), sz=None)
make(CODE,P,['크기 <b>길이 171cm · 폭 73cm</b>예요.','<b>원사이즈(FREE)</b>로 누구나 둘러요.','단추로 <b>가디건·케이프·머플러</b> 연출이 돼요.'],'펼쳐서 잰 공급사 표기예요. 니트라 1~2cm 차이가 날 수 있어요.',
 care='<div class="t">손세탁 · 뉘어 말리기</div><div class="d">미지근한 물에 울 세제로<br>살살 눌러 빨아 주세요.</div>')
