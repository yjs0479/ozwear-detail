import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
B.MM[45]='300~305'; B.OPT[45]='300-305mm(EU45)'
CODE=sys.argv[1]; W='/home/claude/w'+CODE; I=W+'/img/'; G.OUT=W+'/out'
if CODE=='EA5064':
  P=dict(code=CODE,en='CAPSO',title=['스웨이드 메쉬 토글 스니커즈','소가죽 스웨이드 · 통기 메쉬','3.5cm 고무 러그솔'],
   mat=['소가죽 스웨이드 + 메쉬 갑피 · 패브릭 안감','양가죽 깔창 · 고무 밑창 3.5cm'],chips=['여성 EU 35 – 41','2가지 컬러'],
   tag_eb='COW SUEDE · MESH · TOGGLE SNEAKERS',tag_h=['가볍게 신는 데일리','스웨이드 메쉬 스니커즈'],
   tag_p=['끈을 묶지 않고 토글로 당겨 조절하고,','메쉬로 바람이 잘 통해요.'],
   hero=I+'d_all.jpg',
   materials=[dict(pill='MATERIAL 01 · COW SUEDE + MESH',h='스웨이드 + 통기 메쉬',p=['갑피는 <b>소가죽 스웨이드</b>에 <b>메쉬</b>를 더했어요.','가볍고 바람이 잘 통해요.'],
     cards=[('토글 끈','당겨서<br>간편 조절'),('메쉬','통기성<br>좋아요'),('뒤꿈치 고리','신고 벗기<br>편하게')],photos=[I+'d_side.jpg']),
    dict(pill='MATERIAL 02 · INSOLE',h='부드러운 양가죽 깔창',p=['깔창은 <b>양가죽</b>, 안감은 패브릭.','맨발에 닿는 느낌이 부드러워요.'],photos=[I+'d_top.jpg',I+'d_pair.jpg']),
    dict(pill='MATERIAL 03 · SOLE',h='3.5cm 고무 러그솔',p=['홈이 깊은 <b>고무</b> 밑창, 두께 3.5cm.','키높이 효과에 미끄럼도 줄여줘요.'],photos=[I+'d_sole.jpg',I+'d_back.jpg'])],
   logo_where='깔창<br>EVERAU 로고',
   dark_h='산책부터 여행까지<br><em>스웨이드</em> 스니커즈',dark_p=['겉은 <b>스웨이드 + 메쉬</b>, 밑창은 <b>고무 3.5cm</b>.','청바지·스커트·조거팬츠 어디에나.'],
   points=[('토글 스트링','끈 묶을 필요 없어요.'),('통기 메쉬','가볍고 시원하게.'),('3.5cm 러그솔','키높이 + 미끄럼 방지.'),('2가지 컬러','샌드 · 체스트넛.')],
   colors=[('샌드','SAND',I+'d_sand.jpg'),('체스트넛','CHESTNUT',I+'d_chestnut.jpg')],
   details=[[I+'d_side2.jpg'],[I+'d_pair.jpg',I+'d_back.jpg']],
   info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Capso (캡소)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽 스웨이드 + 메쉬'),('안감','패브릭'),('깔창','양가죽'),('밑창','고무 3.5cm'),('색상','샌드 / 체스트넛'),('사이즈','여성 EU 35 ~ 41')],
   size=dict(opts=['x'],note=['x']),
   sz=([35,36,37,38,39,40,41],'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
       ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','샌드는 EU 35·36·38~41, 체스트넛은 EU 35~39만 있어요.','일부 사이즈·컬러는 재고에 따라 품절일 수 있어요.']))
if CODE=='EA7066':
  P=dict(code=CODE,en='BROOKE',title=['스웨이드 T스트랩 클로그 슈즈','소가죽 스웨이드 · 버클','앞뒤막힘 데일리 슈즈'],
   mat=['소가죽 스웨이드 갑피 · 극세사 안감','스웨이드 깔창 · EVA+고무 밑창 1cm'],chips=['남녀공용 EU 35 – 44','3가지 컬러'],
   tag_eb='COW SUEDE · T-STRAP CLOG SHOES',tag_h=['사계절 데일리','스웨이드 T스트랩 슈즈'],
   tag_p=['발등을 잡아주는 T스트랩 버클,','앞뒤가 막혀 양말과도 잘 어울려요.'],
   hero=I+'d_all.jpg',
   materials=[dict(pill='MATERIAL 01 · COW SUEDE',h='부드러운 소가죽 스웨이드',p=['갑피는 결이 고운 <b>소가죽 스웨이드</b>.','신을수록 발에 맞게 길들여져요.'],
     cards=[('T스트랩','발등<br>안정감'),('버클 조절','발등에<br>맞게'),('앞뒤막힘','양말과<br>매치')],photos=[I+'d_side.jpg']),
    dict(pill='MATERIAL 02 · FOOTBED',h='발 모양 풋베드',p=['깔창은 <b>소가죽 스웨이드</b>, 아치를 받쳐주는 풋베드.','오래 걸어도 편해요.'],photos=[I+'d_top.jpg',I+'d_pair.jpg']),
    dict(pill='MATERIAL 03 · SOLE',h='EVA + 고무 밑창',p=['가벼운 <b>EVA</b>에 <b>고무</b>를 더한 밑창 1cm.','쿠션감 있고 미끄럼을 줄여줘요.'],photos=[I+'d_sole.jpg',I+'d_back.jpg'])],
   logo_where='깔창<br>EVERAU 로고',
   dark_h='출근부터 주말까지<br><em>스웨이드</em> 클로그',dark_p=['겉은 <b>소가죽 스웨이드</b>, 밑창은 <b>EVA+고무</b>.','슬랙스·데님·원피스 어디에나.'],
   points=[('T스트랩 버클','발등 조절.'),('앞뒤막힘','사계절 데일리.'),('남녀공용','EU 35 ~ 44.'),('3가지 컬러','초콜릿 · 체스트넛 · 샌드.')],
   colors=[('초콜릿','CHOCOLATE',I+'d_chocolate.jpg'),('체스트넛','CHESTNUT',I+'d_chestnut.jpg'),('샌드','SAND',I+'d_sand.jpg')],
   details=[[I+'d_side2.jpg'],[I+'d_pair.jpg',I+'d_back.jpg']],
   info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Brooke (브룩)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽 스웨이드'),('안감','극세사 원단'),('깔창','소가죽 스웨이드'),('밑창','EVA+고무 1cm'),('색상','초콜릿 / 체스트넛 / 샌드'),('사이즈','남녀공용 EU 35 ~ 44')],
   size=dict(opts=['x'],note=['x']),
   sz=([35,36,37,38,39,40,41,42,43,44],'남녀공용 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
       ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','컬러마다 있는 사이즈가 달라요 — 옵션에서 확인해 주세요.','일부 사이즈·컬러는 재고에 따라 품절일 수 있어요.']))
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'EVERAU® · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>EVERAU®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>가죽 특성상 물에 젖으면 얼룩이 생길 수 있어요.</li>')
if CODE=='EA9999': B.BOT_HTML=B.BOT_HTML.replace('<div class="t">결 따라 브러싱</div><div class="d">스웨이드 전용 브러시로<br>한 방향으로 쓸어요.</div>','<div class="t">가죽 크림으로 관리</div><div class="d">가죽 전용 크림으로<br>가끔 영양을 주세요.</div>')
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
