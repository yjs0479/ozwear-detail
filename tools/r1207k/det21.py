import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
CODE=sys.argv[1]; W='/home/claude/w'+CODE; I=W+'/img/'; G.OUT=W+'/out'
if CODE=='EA4032':
 P=dict(code=CODE,en='CORA MINI BOOTS',title=['데일리 숏 레인부츠','100% 방수 고무 일체형','통 높이 16cm'],
 mat=['고무 일체형 갑피 · 고무 밑창','분리형 EVA 쿠션 깔창'],chips=['여성 EU 36 – 40','2가지 컬러'],
 tag_eb='RUBBER · RAIN BOOTS',tag_h=['비 오는 날에도','가볍게 신는 숏 레인부츠'],
 tag_p=['발목 위로 쏙 올라오는 16cm 높이,','매트한 고무 소재의 미니 레인부츠예요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · RUBBER',h='물이 스며들지 않는 고무 일체형',p=['겉은 이음매 없이 찍어낸 <b>고무 일체형</b>.','비·눈·물웅덩이에도 발이 젖지 않아요.'],
   cards=[('방수','고무 일체형<br>통 갑피'),('뒤꿈치 고리','손가락 걸어<br>쉽게 착용'),('매트 마감','차분한<br>무광 컬러')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · INSOLE',h='분리되는 EVA 쿠션 깔창',p=['안에는 빼서 말릴 수 있는 <b>EVA 깔창</b>.','안감은 부드러운 원단이에요.'],photos=[I+'d_insole.jpg',I+'d_inner.jpg']),
  dict(pill='MATERIAL 03 · RUBBER SOLE',h='미끄럼 줄인 고무 밑창',p=['바닥은 잔무늬가 있는 <b>고무</b> 밑창.','젖은 길에서도 안정감 있게 걸을 수 있어요.'],photos=[I+'d_sole.jpg',I+'d_back.jpg'])],
 logo_where='옆면<br>EVERAU 삼각 로고',
 dark_h='장마 · 눈 오는 날 · 캠핑<br><em>숏</em> 레인부츠',dark_p=['통 높이 <b>16cm</b>, 통 둘레 <b>33cm</b>.','원피스·청바지·레깅스 어디에나 잘 어울려요.'],
 points=[('100% 방수','고무 일체형.'),('통 높이 16cm','가볍게 신는 숏 기장.'),('EVA 깔창','분리해서 건조.'),('2가지 컬러','화이트 · 블랙.')],
 colors=[('화이트','WHITE',I+'d_white.jpg'),('블랙','BLACK',I+'d_black.jpg')],
 details=[[I+'d_side2.jpg'],[I+'d_pair.jpg',I+'d_top.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Cora Mini Boots (코라 미니 부츠)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','고무'),('안감','원단'),('깔창','EVA (분리형)'),('밑창','고무 (두께 1cm)'),('치수','통 높이 16cm · 통 둘레 33cm (EU37 기준)'),('색상','화이트 / 블랙'),('사이즈','여성 EU 36 ~ 40')],
 size=dict(opts=['x'],note=['x']),
 sz=([36,37,38,39,40],'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','두꺼운 양말을 신는다면 <b>한 사이즈 업</b>을 추천드려요.','발볼이 넓거나 발등이 높아도 <b>한 사이즈 업</b>이 편해요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','화이트는 EU 37~40, 블랙은 EU 36·37만 있어요.','일부 사이즈는 재고에 따라 품절일 수 있어요.']))
 RPL=('<li>고무 특성상 처음에 고무 냄새가 날 수 있어요. 통풍이 잘 되는 그늘에 두면 사라져요.</li>')
else:
 P=dict(code=CODE,en='KAARLO',title=['남성 소가죽 처카부츠','레이스업 캐주얼 워커','3.6cm 쿠션 밑창'],
 mat=['소가죽 갑피 · 돈피 안감','EVA + 고무 밑창 3.6cm'],chips=['남성 EU 40 – 42','2가지 컬러'],
 tag_eb='COW LEATHER · CHUKKA BOOTS',tag_h=['매일 신기 좋은','남성 가죽 처카부츠'],
 tag_p=['둥근 앞코에 끈으로 묶는,','빈티지한 질감의 소가죽 처카부츠예요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · COW LEATHER',h='빈티지 질감의 소가죽',p=['겉은 <b>천연 소가죽</b>.','자연스러운 결이 살아 있는 매트한 가죽이에요.'],
   cards=[('레이스업','발에 맞게<br>조절'),('둥근 앞코','편안한<br>발가락 공간'),('뒤꿈치 고리','쉽게<br>신고 벗기')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · LINING',h='돈피 + 원단 안감',p=['안감은 <b>돈피(돼지가죽)</b>와 폴리에스터 원단.','발이 닿는 곳이 부드러워요.'],photos=[I+'d_inner.jpg',I+'d_top.jpg']),
  dict(pill='MATERIAL 03 · SOLE',h='가벼운 EVA + 고무 밑창',p=['밑창은 <b>EVA + 고무</b> 3.6cm.','쿠션감 있게 가볍고, 바닥은 미끄럼을 줄였어요.'],photos=[I+'d_sole.jpg',I+'d_back.jpg'])],
 logo_where='깔창<br>EVERAU 로고',
 dark_h='출근 · 주말 · 여행<br><em>데일리</em> 처카부츠',dark_p=['겉은 <b>소가죽</b>, 안은 <b>돈피</b>.','청바지·치노·슬랙스에 두루 잘 어울려요.'],
 points=[('천연 소가죽','빈티지한 결.'),('레이스업','끈으로 핏 조절.'),('3.6cm 밑창','가볍고 쿠션감.'),('2가지 컬러','체스트넛 · 블랙.')],
 colors=[('체스트넛','CHESTNUT',I+'d_chestnut.jpg'),('블랙','BLACK',I+'d_black.jpg')],
 details=[[I+'d_side2.jpg'],[I+'d_pair.jpg',I+'d_top_black.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Kaarlo (카를로)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','천연 소가죽'),('안감','돈피(돼지가죽) + 폴리에스터'),('밑창','EVA + 고무 (두께 3.6cm)'),('색상','체스트넛 / 블랙'),('사이즈','남성 EU 40 ~ 42')],
 size=dict(opts=['x'],note=['x']),
 sz=([40,41,42],'남성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','가죽 부츠는 신을수록 발에 맞게 길들여져요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','체스트넛은 EU 40~42, 블랙은 EU 40·41만 있어요.','일부 사이즈는 재고에 따라 품절일 수 있어요.']))
 RPL=('<li>가죽 특성상 물에 젖으면 얼룩이 생길 수 있어요.</li>')
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'EVERAU® · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>EVERAU®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>',RPL)
if CODE=='EA4032':
    B.BOT_HTML=B.BOT_HTML.replace('<li>방수 제품이 아니므로 비나 눈이 많은 날에는 착용을 피해주세요.</li>','<li>고무 일체형 방수 부츠예요. 발목 위 16cm 이상 깊은 물에서는 물이 들어갈 수 있어요.</li>').replace('<li>천연 가죽 특성상 제품마다 색감과 결에 약간의 차이가 있을 수 있어요.</li>','')
    B.BOT_HTML=B.BOT_HTML.replace('<div class="t">결 따라 브러싱</div><div class="d">스웨이드 전용 브러시로<br>한 방향으로 쓸어요.</div>','<div class="t">물로 헹궈 세척</div><div class="d">흙은 물로 헹구고<br>마른 수건으로 닦아요.</div>')
else:
    B.BOT_HTML=B.BOT_HTML.replace('<div class="t">결 따라 브러싱</div><div class="d">스웨이드 전용 브러시로<br>한 방향으로 쓸어요.</div>','<div class="t">가죽 크림 관리</div><div class="d">가끔 가죽 전용 크림으로<br>얇게 발라 주세요.</div>')
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
