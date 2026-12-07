import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
B.MM[45]='300~305'; B.OPT[45]='300-305mm(EU45)'
CODE=sys.argv[1]; W='/home/claude/w'+CODE; I=W+'/img/'; G.OUT=W+'/out'
SZTXT=['<b>FREE 사이즈</b> 한 가지예요. 여성 발 <b>EU 35~40 (225~250mm)</b>에 맞아요.','스판 5%가 들어가 발에 맞게 늘어나요.','<b>1켤레</b> 구성이에요. 여러 색을 원하시면 색별로 담아 주세요.']
SZPIN='📌 라벨 표기는 EU 35-40 이에요. 250mm보다 크면 꽉 낄 수 있어요.'
if CODE=='EAA022':
  P=dict(code=CODE,en='FLEURA SOCK',title=['파스텔 코튼 덧신 양말','실리콘 뒤꿈치 미끄럼 방지','숨는 페이크삭스'],
   mat=['면 66.5% · 폴리에스터 28.5% · 스판 5%','뒤꿈치 실리콘 그립'],chips=['FREE (225~250mm)','5가지 컬러'],
   tag_eb='COTTON · NO-SHOW SOCK',tag_h=['신발 속에 쏙 숨는','파스텔 덧신 양말'],
   tag_p=['부드러운 코튼 니트에','뒤꿈치 실리콘으로 벗겨짐을 줄였어요.'],
   hero=I+'d_all.jpg',
   materials=[dict(pill='MATERIAL 01 · COTTON',h='부드러운 코튼 니트',p=['<b>면 66.5%</b>에 폴리에스터·<b>스판 5%</b>.','발에 착 감기고 땀을 잘 흡수해요.'],
     cards=[('코튼 니트','부드럽고<br>통기성 좋게'),('실리콘 그립','뒤꿈치<br>벗겨짐 방지'),('스판 5%','발에<br>착 감기게')],photos=[I+'d_knit.jpg',I+'d_toe.jpg']),
    dict(pill='MATERIAL 02 · HEEL GRIP',h='뒤꿈치 실리콘 그립',p=['뒤꿈치 안쪽에 <b>실리콘 띠</b>가 있어','걸을 때 양말이 덜 벗겨져요.'],photos=[I+'d_grip.jpg']),
    dict(pill='MATERIAL 03 · NO-SHOW',h='신발 속에 숨는 덧신',p=['발등을 깊게 파낸 <b>덧신 디자인</b>.','스니커즈·로퍼·플랫에 양말이 안 보여요.'],photos=[I+'d_open.jpg',I+'d_side.jpg'])],
   logo_where='파스텔<br>5가지 컬러',
   dark_h='매일 신는<br><em>파스텔</em> 코튼 덧신',dark_p=['<b>코튼 니트</b>에 <b>뒤꿈치 실리콘</b>.','5가지 파스텔 컬러로 골라요.'],
   points=[('코튼 니트','부드럽고 땀 흡수.'),('실리콘 그립','덜 벗겨져요.'),('덧신 디자인','신발 밖으로 안 보여요.'),('5가지 컬러','핑크 · 라이트블루 · 민트 · 크림 · 그레이.')],
   colors=[('핑크','PINK',I+'d_pink.jpg'),('라이트블루','LIGHT BLUE',I+'d_lightblue.jpg'),('민트','MINT',I+'d_mint.jpg'),('크림','CREAM',I+'d_cream.jpg'),('그레이','GREY',I+'d_grey.jpg')],
   details=[[I+'x_life_all.jpg'],[I+'x_life_mint.jpg']],
   info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Fleura Sock (플루라 삭스)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('소재','면 66.5% · 폴리에스터 28.5% · 스판덱스 5%'),('구성','양말 1켤레'),('색상','핑크 / 라이트블루 / 민트 / 크림 / 그레이'),('사이즈','FREE (EU 35~40 · 225~250mm)')],
   size=dict(opts=['x'],note=['x']), sz=None)
if CODE=='EAA026':
  P=dict(code=CODE,en='ROGUE SOCK',title=['남성 코튼 덧신 양말','실리콘 뒤꿈치 미끄럼 방지','신발 속에 숨는 페이크삭스'],
   mat=['면 66.5% · 폴리에스터 28.5% · 스판 5%','뒤꿈치 실리콘 그립 3줄'],chips=['FREE (250~280mm)','네이비 · 다크그레이'],
   tag_eb='COTTON · NO-SHOW SOCK',tag_h=['로퍼·스니커즈 속에 쏙','남성 코튼 덧신'],
   tag_p=['부드러운 코튼 니트에','뒤꿈치 실리콘 3줄로 벗겨짐을 줄였어요.'],
   hero=I+'d_all.jpg',
   materials=[dict(pill='MATERIAL 01 · COTTON',h='부드러운 코튼 니트',p=['<b>면 66.5%</b>에 폴리에스터·<b>스판 5%</b>.','발에 착 감기고 땀을 잘 흡수해요.'],
     cards=[('코튼 니트','부드럽고<br>통기성 좋게'),('실리콘 3줄','뒤꿈치<br>벗겨짐 방지'),('스판 5%','발에<br>착 감기게')],photos=[I+'d_knit.jpg',I+'d_toe.jpg']),
    dict(pill='MATERIAL 02 · HEEL GRIP',h='뒤꿈치 실리콘 그립',p=['뒤꿈치 안쪽에 <b>실리콘 띠 3줄</b>이 있어','걸을 때 양말이 덜 벗겨져요.'],photos=[I+'d_grip.jpg']),
    dict(pill='MATERIAL 03 · NO-SHOW',h='신발 속에 숨는 덧신',p=['발등을 깊게 파낸 <b>덧신 디자인</b>.','로퍼·스니커즈·보트슈즈에 양말이 안 보여요.'],photos=[I+'d_open.jpg',I+'d_side.jpg'])],
   logo_where='네이비<br>다크그레이',
   dark_h='매일 신는<br><em>남성</em> 코튼 덧신',dark_p=['<b>코튼 니트</b>에 <b>뒤꿈치 실리콘</b>.','무난한 네이비 · 다크그레이.'],
   points=[('코튼 니트','부드럽고 땀 흡수.'),('실리콘 3줄','덜 벗겨져요.'),('덧신 디자인','신발 밖으로 안 보여요.'),('2가지 컬러','네이비 · 다크그레이.')],
   colors=[('네이비','DARK BLUE',I+'d_darkblue.jpg'),('다크그레이','DARK GREY',I+'d_darkgrey.jpg')],
   details=[[I+'x_life_all.jpg'],[I+'x_life_blue.jpg']],
   info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Rogue Sock (로그 삭스)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('소재','면 66.5% · 폴리에스터 28.5% · 스판덱스 5%'),('구성','양말 1켤레'),('색상','네이비 / 다크그레이'),('사이즈','FREE (EU 40~44 · 250~280mm)')],
   size=dict(opts=['x'],note=['x']), sz=None)
  SZTXT=['<b>FREE 사이즈</b> 한 가지예요. 발 <b>EU 40~44 (250~280mm)</b>에 맞아요.','스판 5%가 들어가 발에 맞게 늘어나요.','<b>1켤레</b> 구성이에요. 두 색 모두 원하시면 색별로 담아 주세요.']
  SZPIN='📌 라벨 표기는 EU 40-44 예요. 250mm보다 작으면 헐렁할 수 있어요.'
if CODE=='EAA025':
  P=dict(code=CODE,en='MISTONE SOCK',title=['도톰한 코튼 골지 크루삭스','도톰한 중목 양말','블랙 · 화이트 데일리 양말'],
   mat=['면 80% · 폴리에스터 16.5% · 스판 3.5%','골지 니트 · EVERAU 로고'],chips=['FREE (225~250mm)','블랙 · 화이트'],
   tag_eb='COTTON · CREW SOCK',tag_h=['운동화에도 어그에도','데일리 크루삭스'],
   tag_p=['면 80% 도톰한 골지 니트에','발목에 EVERAU 로고가 짜여 있어요.'],
   hero=I+'d_all.jpg',
   materials=[dict(pill='MATERIAL 01 · COTTON 80%',h='면 80% 도톰한 니트',p=['<b>면 80%</b>에 폴리에스터·<b>스판 3.5%</b>.','부드럽고 땀을 잘 흡수해요.'],
     cards=[('면 80%','부드럽고<br>땀 흡수'),('골지 발목','흘러내림<br>줄이게'),('스판 3.5%','발에<br>편하게')],photos=[I+'d_knit.jpg',I+'d_toe.jpg']),
    dict(pill='MATERIAL 02 · RIB CUFF',h='골지 발목 · 브랜드 로고',p=['발목은 <b>골지 짜임</b>으로 잡아 주고','발목에 <b>EVERAU 로고</b>가 짜여 있어요.'],photos=[I+'d_cuff.jpg']),
    dict(pill='MATERIAL 03 · STRETCH',h='잘 늘어나는 신축성',p=['스판이 들어가 <b>신고 벗기 편하고</b>','발목을 조이지 않아요.'],photos=[I+'d_open.jpg',I+'d_side.jpg'])],
   logo_where='블랙<br>화이트',
   dark_h='매일 신는<br><em>코튼</em> 크루삭스',dark_p=['<b>면 80%</b> 도톰한 <b>골지 니트</b>.','블랙 · 화이트 기본 컬러.'],
   points=[('면 80%','부드럽고 땀 흡수.'),('EVERAU 로고','발목에 짜인 로고.'),('골지 발목','덜 흘러내려요.'),('2가지 컬러','블랙 · 화이트.')],
   colors=[('블랙','BLACK',I+'d_black.jpg'),('화이트','WHITE',I+'d_white.jpg')],
   details=[[I+'x_life_all.jpg'],[I+'x_life_all2.jpg']],
   info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Mistone Sock (미스톤 삭스)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('소재','면 80% · 폴리에스터 16.5% · 스판덱스 3.5%'),('구성','양말 1켤레'),('색상','블랙 / 화이트'),('사이즈','FREE (EU 35~40 · 225~250mm)')],
   size=dict(opts=['x'],note=['x']), sz=None)
  SZTXT=['<b>FREE 사이즈</b> 한 가지예요. 여성 발 <b>EU 35~40 (225~250mm)</b>에 맞아요.','스판이 들어가 발에 맞게 늘어나요.','<b>1켤레</b> 구성이에요. 두 색 모두 원하시면 색별로 담아 주세요.']
  SZPIN='📌 라벨 표기는 EU 35-40 이에요. 250mm보다 크면 꽉 낄 수 있어요.'
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'EVERAU® · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>EVERAU®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k)
if P['sz']: h=h[:i]+size_html(*P['sz'])+'</body></html>'
else:
  SZ=('<div class="sec white"><div class="eb">SIZE GUIDE</div><h2>사이즈 안내</h2>'
   +''.join(f'<div class="chk"><i>✓</i><span>{c}</span></div>' for c in SZTXT)
   +'<div class="pin">'+SZPIN+'</div></div>')
  h=h[:i]+SZ+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
if False:
  B.BOT_HTML=B.BOT_HTML.replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>가죽 특성상 물에 젖으면 얼룩이 생길 수 있어요.</li>')
else:
  B.BOT_HTML=B.BOT_HTML.replace('<div class="t">결 따라 브러싱</div><div class="d">스웨이드 전용 브러시로<br>한 방향으로 쓸어요.</div>','<div class="t">뒤집어 세탁망</div><div class="d">찬물 세탁 · 건조기는<br>피해 주세요.</div>').replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>',('<li>실리콘 그립이 상하지 않게 고온 건조·다림질은 피해 주세요.</li>' if CODE!='EAA025' else '<li>고온 건조기는 줄어들 수 있어 피해 주세요.</li>')).replace('<li>천연 가죽 특성상 제품마다 색감과 결에 약간의 차이가 있을 수 있어요.</li>','<li>촬영 조명·모니터에 따라 실제 색감과 약간 차이가 있을 수 있어요.</li>')
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
