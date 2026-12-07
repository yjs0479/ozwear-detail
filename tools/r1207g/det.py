import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
B.MM[45]='300~305'; B.OPT[45]='300-305mm(EU45)'
CODE=sys.argv[1]; W='/home/claude/w'+CODE; I=W+'/img/'; G.OUT=W+'/out'
SZTXT=['<b>FREE 사이즈</b> 한 가지예요. 여성 발 <b>EU 35~40 (225~250mm)</b>에 맞아요.','스판 5%가 들어가 발에 맞게 늘어나요.','<b>1켤레</b> 구성이에요. 여러 색을 원하시면 색별로 담아 주세요.']
SZPIN='📌 라벨 표기는 EU 35-40 이에요. 250mm보다 크면 꽉 낄 수 있어요.'
if CODE=='EAA027':
  P=dict(code=CODE,en='BREEA SOCK',title=['코튼 덧신 양말','실리콘 뒤꿈치 미끄럼 방지','신발 속에 숨는 페이크삭스'],
   mat=['면 66.5% · 폴리에스터 28.5% · 스판 5%','뒤꿈치 실리콘 그립'],chips=['FREE (225~250mm)','베이지'],
   tag_eb='COTTON · NO-SHOW SOCK',tag_h=['플랫·로퍼 속에 쏙','베이지 코튼 덧신'],
   tag_p=['부드러운 코튼 니트에','뒤꿈치 실리콘으로 벗겨짐을 줄였어요.'],
   hero=I+'d_all.jpg',
   materials=[dict(pill='MATERIAL 01 · COTTON',h='부드러운 코튼 니트',p=['<b>면 66.5%</b>에 폴리에스터·<b>스판 5%</b>.','발에 착 감기고 땀을 잘 흡수해요.'],
     cards=[('코튼 니트','부드럽고<br>통기성 좋게'),('실리콘 그립','뒤꿈치<br>벗겨짐 방지'),('스판 5%','발에<br>착 감기게')],photos=[I+'d_knit.jpg',I+'d_toe.jpg']),
    dict(pill='MATERIAL 02 · HEEL GRIP',h='뒤꿈치 실리콘 그립',p=['뒤꿈치 안쪽에 <b>실리콘 띠</b>가 있어','걸을 때 양말이 덜 벗겨져요.'],photos=[I+'d_grip.jpg']),
    dict(pill='MATERIAL 03 · NO-SHOW',h='신발 속에 숨는 덧신',p=['발등을 깊게 파낸 <b>덧신 디자인</b>.','플랫·로퍼·스니커즈에 양말이 안 보여요.'],photos=[I+'d_open.jpg',I+'d_side.jpg'])],
   logo_where='은은한<br>베이지',
   dark_h='매일 신는<br><em>베이지</em> 코튼 덧신',dark_p=['<b>코튼 니트</b>에 <b>뒤꿈치 실리콘</b>.','어떤 신발에도 튀지 않는 베이지.'],
   points=[('코튼 니트','부드럽고 땀 흡수.'),('실리콘 그립','덜 벗겨져요.'),('덧신 디자인','신발 밖으로 안 보여요.'),('베이지','맨발처럼 자연스러운 색.')],
   colors=[('베이지','BEIGE',I+'d_beige.jpg')],
   details=[[I+'x_life_beige.jpg'],[I+'d_side.jpg']],
   info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Breea Sock (브리아 삭스)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('소재','면 66.5% · 폴리에스터 28.5% · 스판덱스 5%'),('구성','양말 1켤레'),('색상','베이지'),('사이즈','FREE (EU 35~40 · 225~250mm)')],
   size=dict(opts=['x'],note=['x']), sz=None)
if CODE=='EAA031':
  P=dict(code=CODE,en='FLUFFY BUCKET HAT',title=['퍼 버킷햇','스웨이드 느낌 패브릭','포근한 겨울 벙거지 모자'],
   mat=['스웨이드 느낌 패브릭 겉감','인조 래빗 퍼 안감 · 챙'],chips=['머리둘레 58cm','체스트넛'],
   tag_eb='FAUX FUR · BUCKET HAT',tag_h=['얼굴을 감싸는','포근한 퍼 버킷햇'],
   tag_p=['스웨이드 느낌 겉감에','풍성한 퍼 챙과 안감을 더했어요.'],
   hero=I+'d_all.jpg',
   materials=[dict(pill='MATERIAL 01 · FAUX FUR',h='풍성한 퍼 챙',p=['챙과 안쪽에 <b>인조 래빗 퍼</b>를 둘러','얼굴 둘레가 포근해요.'],
     cards=[('퍼 챙','얼굴을<br>포근하게'),('퍼 안감','머리를<br>따뜻하게'),('퀼팅 라인','도톰한<br>입체감')],photos=[I+'d_fur.jpg',I+'d_inside.jpg']),
    dict(pill='MATERIAL 02 · SUEDE-LIKE',h='스웨이드 느낌 겉감',p=['결이 고운 <b>스웨이드 느낌 패브릭</b>에','가로 <b>퀼팅 라인</b>으로 입체감을 줬어요.'],photos=[I+'d_side.jpg']),
    dict(pill='MATERIAL 03 · SOFT',h='부드럽게 접히는 모자',p=['가볍고 부드러워 <b>접어서</b>','가방에 넣고 다니기 좋아요.'],photos=[I+'d_back.jpg'])],
   logo_where='따뜻한<br>체스트넛',
   dark_h='겨울 외출엔<br><em>퍼</em> 버킷햇',dark_p=['<b>스웨이드 느낌 겉감</b>에 <b>퍼 챙</b>.','코트·패딩 어디에나 잘 어울려요.'],
   points=[('퍼 챙','얼굴을 포근하게.'),('퍼 안감','머리를 따뜻하게.'),('부드러운 소재','가볍게 접혀요.'),('체스트넛','따뜻한 브라운 컬러.')],
   colors=[('체스트넛','CHESTNUT',I+'d_chestnut.jpg')],
   details=[[I+'x_life_chestnut.jpg'],[I+'d_inside.jpg']],
   info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Fluffy Warm Bucket Hat'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('소재','겉감 패브릭(스웨이드 느낌) · 안감·챙 인조 래빗 퍼'),('색상','체스트넛'),('사이즈','FREE (머리둘레 약 58cm · 높이 약 22cm)')],
   size=dict(opts=['x'],note=['x']), sz=None)
  SZTXT=['<b>FREE 사이즈</b> 한 가지예요. <b>머리둘레 약 58cm</b>예요.','모자 높이는 <b>약 22cm</b>예요.','성인 기준이에요. 측정 방법에 따라 1~2cm 차이가 있을 수 있어요.']
  SZPIN='📌 머리둘레 58cm보다 크면 꽉 낄 수 있어요.'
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
if CODE=='EAA031':
  B.BOT_HTML=B.BOT_HTML.replace('<div class="t">결 따라 브러싱</div><div class="d">스웨이드 전용 브러시로<br>한 방향으로 쓸어요.</div>','<div class="t">부분 손세탁</div><div class="d">찬물·중성세제로<br>눌러 닦고 그늘 건조.</div>').replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>인조 퍼 특성상 초기에 잔털이 빠질 수 있어요.</li>').replace('<li>천연 가죽 특성상 제품마다 색감과 결에 약간의 차이가 있을 수 있어요.</li>','<li>촬영 조명·모니터에 따라 실제 색감과 약간 차이가 있을 수 있어요.</li>')
elif False:
  B.BOT_HTML=B.BOT_HTML.replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>가죽 특성상 물에 젖으면 얼룩이 생길 수 있어요.</li>')
else:
  B.BOT_HTML=B.BOT_HTML.replace('<div class="t">결 따라 브러싱</div><div class="d">스웨이드 전용 브러시로<br>한 방향으로 쓸어요.</div>','<div class="t">뒤집어 세탁망</div><div class="d">찬물 세탁 · 건조기는<br>피해 주세요.</div>').replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>실리콘 그립이 상하지 않게 고온 건조·다림질은 피해 주세요.</li>').replace('<li>천연 가죽 특성상 제품마다 색감과 결에 약간의 차이가 있을 수 있어요.</li>','<li>촬영 조명·모니터에 따라 실제 색감과 약간 차이가 있을 수 있어요.</li>')
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
