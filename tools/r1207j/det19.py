import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
CODE=sys.argv[1]; W='/home/claude/w'+CODE; I=W+'/img/'; G.OUT=W+'/out'
if CODE=='EA7038':
 P=dict(code=CODE,en='ELOISE',title=['양가죽 트위스트 슬라이드','폭신한 패딩 스트랩','3.3cm 쿠션 통굽'],
 mat=['천연 양가죽 갑피 · 양가죽 안감','EVA + 고무 밑창 3.3cm'],chips=['여성 EU 36 – 40','2가지 컬러'],
 tag_eb='SHEEP LEATHER · PADDED SLIDES',tag_h=['말랑한 패딩 스트랩','양가죽 슬라이드'],
 tag_p=['두 줄 스트랩을 부드럽게 꼬아 만든,','통통한 양가죽 슬라이드예요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · SHEEP LEATHER',h='부드러운 천연 양가죽',p=['겉은 <b>천연 양가죽</b>.','솜을 넣어 말랑하게 부푼 패딩 스트랩이에요.'],
   cards=[('트위스트','두 줄 스트랩<br>꼬임 디자인'),('패딩','발등에<br>폭신하게'),('양가죽 안감','맨발에도<br>부드럽게')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · LINING',h='발이 닿는 곳도 양가죽',p=['안감·발바닥 면도 <b>양가죽</b>.','맨발로 신어도 부드럽게 닿아요.'],photos=[I+'d_top.jpg',I+'d_inner.jpg']),
  dict(pill='MATERIAL 03 · SOLE',h='가벼운 EVA + 고무 밑창',p=['밑창은 <b>EVA + 고무</b>.','3.3cm 통굽이라 가볍고 키높이 효과도 있어요.'],photos=[I+'d_sole.jpg',I+'d_back.jpg'])],
 logo_where='발바닥<br>EVERAU 로고',
 dark_h='봄 여름 가을 데일리<br><em>양가죽</em> 슬라이드',dark_p=['겉도 안도 <b>천연 양가죽</b>.','청바지·슬랙스·원피스 어디에나 잘 어울려요.'],
 points=[('트위스트 스트랩','입체감 있는 디자인.'),('패딩 양가죽','말랑하고 부드러워요.'),('3.3cm 통굽','가볍게 키높이.'),('2가지 컬러','엄버 · 블랙.')],
 colors=[('엄버','UMBER',I+'d_umber.jpg'),('블랙','BLACK',I+'d_black.jpg')],
 details=[[I+'d_side2.jpg'],[I+'d_pair.jpg',I+'d_top2.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Eloise (엘로이즈)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','천연 양가죽'),('안감','양가죽'),('밑창','EVA + 고무 (굽 높이 3.3cm)'),('색상','엄버 / 블랙'),('사이즈','여성 EU 36 ~ 40')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(36,41)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','오픈토 슬라이드라 발가락 쪽이 편안해요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','엄버는 EU 36~40, 블랙은 EU 37·40만 있어요.','일부 사이즈는 재고에 따라 품절일 수 있어요.']))
 RPL=('<li>가죽 특성상 물에 젖으면 얼룩이 생길 수 있어요.</li>')
else:
 P=dict(code=CODE,en='LACE UP SCHOOL SHOES II',title=['소가죽 레이스업 옥스포드','블랙 클래식 단화','3.1cm 고무 밑창'],
 mat=['소가죽 갑피 · 돈피 안감','고무 밑창 3.1cm'],chips=['남녀공용 EU 35 – 44','블랙'],
 tag_eb='COW LEATHER · LACE-UP OXFORD',tag_h=['매일 신는','블랙 가죽 옥스포드'],
 tag_p=['둥근 앞코에 끈으로 묶는,','단정한 블랙 소가죽 옥스포드화예요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · COW LEATHER',h='광택 있는 소가죽 갑피',p=['겉은 <b>소가죽(스플릿 레더)</b>.','닦아서 관리하기 쉬운 매끈한 블랙이에요.'],
   cards=[('레이스업','발에 맞게<br>조절'),('둥근 앞코','편안한<br>발가락 공간'),('블랙','교복 · 정장<br>어디든')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · LINING · INSOLE',h='돈피 안감 · 쿠션 깔창',p=['안감은 <b>돈피(돼지가죽)</b>.','분리되는 쿠션 깔창이 들어 있어요.'],photos=[I+'d_inner.jpg',I+'d_insole.jpg']),
  dict(pill='MATERIAL 03 · RUBBER SOLE',h='미끄럼 줄인 고무 밑창',p=['바닥은 무늬가 있는 <b>고무</b> 밑창.','3.1cm 두께로 오래 걸어도 편안해요.'],photos=[I+'d_sole.jpg',I+'d_back.jpg'])],
 logo_where='깔창<br>EVERAU 로고',
 dark_h='학교 · 출근 · 데일리<br><em>블랙</em> 옥스포드',dark_p=['겉은 <b>소가죽</b>, 안은 <b>돈피</b>.','교복·정장·슬랙스에 단정하게 어울려요.'],
 points=[('레이스업','끈으로 핏 조절.'),('쿠션 깔창','분리형 깔창.'),('3.1cm 고무창','미끄럼 방지.'),('남녀공용','EU 35 ~ 44.')],
 colors=[('블랙','BLACK',I+'d_black.jpg')],
 details=[[I+'d_side2.jpg'],[I+'d_pair.jpg',I+'d_top.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Lace Up School Shoes II (레이스업 스쿨슈즈 II)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽 (스플릿 레더)'),('안감','돈피(돼지가죽)'),('밑창','고무 (두께 3.1cm)'),('색상','블랙'),('사이즈','남녀공용 EU 35 ~ 44')],
 size=dict(opts=['x'],note=['x']),
 sz=([35,36,38,39,40,41,42,43,44],'남녀공용 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','가죽 구두는 신을수록 발에 맞게 길들여져요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','EU 37은 현재 품절이에요.','일부 사이즈는 재고에 따라 품절일 수 있어요.']))
 RPL=('<li>가죽 특성상 물에 젖으면 얼룩이 생길 수 있어요.</li>')
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'EVERAU® · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>EVERAU®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>',RPL)
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
