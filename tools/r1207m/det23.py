import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
CODE=sys.argv[1]; W='/home/claude/w'+CODE; I=W+'/img/'; G.OUT=W+'/out'

CREAM='<div class="t">가죽 크림 관리</div><div class="d">가끔 가죽 전용 크림으로<br>얇게 발라 주세요.</div>'
BRUSH='<div class="t">결 따라 브러싱</div><div class="d">스웨이드 전용 브러시로<br>한 방향으로 쓸어요.</div>'
if CODE=='EA5056':
 P=dict(code=CODE,en='SKYLER',title=['여성 스웨이드 벨크로 뮬','소가죽 데일리 슬리퍼','3cm 쿠션 밑창'],
 mat=['소가죽 스웨이드 갑피 · 극세사 안감','스웨이드 깔창 · EVA+고무 밑창'],chips=['여성 EU 35 – 40','3가지 컬러'],
 tag_eb='COW SUEDE · VELCRO MULES',tag_h=['신고 벗기 편한','스웨이드 벨크로 뮬'],
 tag_p=['앞코를 감싸는 소가죽 스웨이드에','벨크로 스트랩으로 핏을 맞추는 뮬이에요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · COW SUEDE',h='부드러운 소가죽 스웨이드',p=['겉은 <b>소가죽 스웨이드(스플릿)</b>.','앞코를 감싸 발이 편안해요.'],
   cards=[('벨크로 스트랩','발등 높이<br>맞춰 조절'),('앞코 감싸는','뮬<br>디자인'),('뒤꿈치 오픈','쉽게<br>신고 벗기')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · INSOLE',h='스웨이드 깔창 + 극세사 안감',p=['발이 닿는 깔창은 <b>소가죽 스웨이드</b>.','안감은 부드러운 <b>극세사</b>예요.'],photos=[I+'d_insole.jpg',I+'d_inner.jpg']),
  dict(pill='MATERIAL 03 · SOLE',h='EVA + 고무 밑창',p=['밑창 <b>1cm</b> + 풋베드 <b>2cm</b>.','가볍고 바닥 홈이 미끄럼을 줄여요.'],photos=[I+'d_sole.jpg',I+'d_back.jpg'])],
 logo_where='깔창<br>EVERAU 로고',
 dark_h='집 앞 · 사무실 · 여행<br><em>스웨이드</em> 뮬',dark_p=['양말과 함께 신어도 예쁜 <b>앞코 감싸는</b> 뮬.','와이드 팬츠·원피스·데님 어디에나 잘 어울려요.'],
 points=[('소가죽 스웨이드','부드러운 갑피.'),('벨크로','발등 핏 조절.'),('스웨이드 깔창','포근한 착용감.'),('3가지 컬러','체스트넛 · 초콜릿 · 샌드.')],
 colors=[('체스트넛','CHESTNUT',I+'d_chestnut.jpg'),('초콜릿','CHOCOLATE',I+'d_chocolate.jpg'),('샌드','SAND',I+'d_sand.jpg')],
 details=[[I+'d_side2.jpg'],[I+'d_pair.jpg',I+'d_top.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Skyler (스카일러)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽 스웨이드(스플릿)'),('안감','극세사(마이크로파이버)'),('깔창','소가죽 스웨이드'),('밑창','EVA + 고무 (밑창 1cm · 풋베드 2cm)'),('색상','체스트넛 / 초콜릿 / 샌드'),('사이즈','여성 EU 35 ~ 40')],
 size=dict(opts=['x'],note=['x']),
 sz=([35,37,38,40],'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','두꺼운 양말을 신는다면 <b>한 사이즈 업</b>을 추천드려요.','벨크로로 발등 높이를 조절할 수 있어요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','체스트넛 EU 35·37·38, 초콜릿 EU 37, 샌드 EU 40만 있어요.','일부 사이즈는 재고에 따라 품절일 수 있어요.']))
 BOT_RPL=[('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','')]
else:
 P=dict(code=CODE,en='BUBBLE',title=['여성 양가죽 퍼프 쪼리 슬리퍼','볼륨 트위스트 플립플랍','3cm 쿠션 밑창'],
 mat=['양가죽 갑피 · 양가죽 안감','PU 깔창 · TPR 밑창'],chips=['여성 EU 35 – 38','4가지 컬러'],
 tag_eb='SHEEP LEATHER · PUFFY THONG SLIDES',tag_h=['폭신하게 부푼','양가죽 퍼프 쪼리'],
 tag_p=['양가죽을 볼륨 있게 꼬아 올린,','발가락 끈 쪼리 슬리퍼예요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · SHEEP LEATHER',h='볼륨 있는 양가죽 트위스트',p=['발등은 부드러운 <b>양가죽</b>을','폭신하게 부풀려 꼬았어요.'],
   cards=[('토 포스트','발가락 끈<br>쪼리 디자인'),('퍼프 볼륨','폭신한<br>발등 밴드'),('슬립온','신고 벗기<br>간편하게')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · FOOTBED',h='매끈한 풋베드',p=['안감은 <b>양가죽</b>, 깔창은 <b>PU</b>.','매끈하고 관리가 쉬워요.'],photos=[I+'d_insole.jpg',I+'d_inner.jpg']),
  dict(pill='MATERIAL 03 · SOLE',h='TPR 밑창 + 풋베드',p=['밑창 <b>1cm</b> + 풋베드 <b>2cm</b>.','가볍고 바닥 홈이 미끄럼을 줄여요.'],photos=[I+'d_sole.jpg',I+'d_back.jpg'])],
 logo_where='풋베드<br>EVERAU 로고',
 dark_h='휴가 · 산책 · 데일리<br><em>퍼프</em> 쪼리',dark_p=['볼륨감 있는 <b>트위스트</b> 디자인.','데님·와이드 팬츠·원피스 어디에나 잘 어울려요.'],
 points=[('양가죽','부드러운 갑피.'),('퍼프 볼륨','폭신한 발등.'),('3cm 쿠션','밑창+풋베드.'),('4가지 컬러','실버 · 옐로우 · 크림 · 블랙.')],
 colors=[('실버','SILVER',I+'d_silver.jpg'),('선샤인 옐로우','SUNSHINE',I+'d_sunshine.jpg'),('크림','CREAM',I+'d_cream.jpg'),('블랙','BLACK',I+'d_black.jpg')],
 details=[[I+'d_side2.jpg'],[I+'d_pair.jpg',I+'d_top.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Bubble (버블)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','양가죽'),('안감','양가죽'),('깔창','폴리우레탄(PU)'),('밑창','TPR (밑창 1cm · 풋베드 2cm)'),('색상','실버 / 선샤인 옐로우 / 크림 / 블랙'),('사이즈','여성 EU 35 ~ 38')],
 size=dict(opts=['x'],note=['x']),
 sz=([35,36,37,38],'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.','쪼리라 양말 없이 신는 기준이에요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','실버·옐로우 EU 35~38, 크림 EU 35~37, 블랙 EU 35만 있어요.','일부 사이즈는 재고에 따라 품절일 수 있어요.']))
 BOT_RPL=[('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>',''),(BRUSH,CREAM)]
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'EVERAU® · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>EVERAU®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
for a,b in BOT_RPL: B.BOT_HTML=B.BOT_HTML.replace(a,b)
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
