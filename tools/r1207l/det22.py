import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
CODE=sys.argv[1]; W='/home/claude/w'+CODE; I=W+'/img/'; G.OUT=W+'/out'

CREAM='<div class="t">가죽 크림 관리</div><div class="d">가끔 가죽 전용 크림으로<br>얇게 발라 주세요.</div>'
BRUSH='<div class="t">결 따라 브러싱</div><div class="d">스웨이드 전용 브러시로<br>한 방향으로 쓸어요.</div>'
if CODE=='EA5061':
 P=dict(code=CODE,en='CALEB',title=['여성 청키 어글리 슈즈','가죽 + 메쉬 러닝화','4.5cm 키높이 밑창'],
 mat=['소가죽 + 메쉬 갑피 · 원단 안감','돈피 깔창 · 4.5cm 쿠션 밑창'],chips=['여성 EU 37 – 40','2가지 컬러'],
 tag_eb='LEATHER · MESH · CHUNKY SNEAKERS',tag_h=['가볍게 키 커지는','데일리 청키 스니커즈'],
 tag_p=['소가죽과 통기성 메쉬를 이어 붙인,','4.5cm 두툼한 밑창의 어글리 슈즈예요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · LEATHER + MESH',h='소가죽과 메쉬를 이어 붙인 갑피',p=['겉은 <b>소가죽(스플릿)</b>과 <b>메쉬 원단</b>.','바람이 잘 통해 오래 신어도 답답하지 않아요.'],
   cards=[('레이스업','끈으로<br>핏 조절'),('뒤꿈치 고리','쉽게<br>신고 벗기'),('라인 포인트','옆면<br>그래픽 라인')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · INSOLE',h='돈피 깔창 + 원단 안감',p=['발이 닿는 깔창은 <b>돈피(돼지가죽)</b>.','안감은 부드러운 원단이에요.'],photos=[I+'d_insole.jpg',I+'d_inner.jpg']),
  dict(pill='MATERIAL 03 · 4.5cm SOLE',h='4.5cm 두툼한 쿠션 밑창',p=['밑창은 가벼운 <b>폴리우레탄(PU)</b> 4.5cm.','자연스럽게 키가 커지고 쿠션감이 좋아요.'],photos=[I+'d_sole.jpg',I+'d_back.jpg'])],
 logo_where='깔창 · 혀<br>EVERAU 로고',
 dark_h='출근 · 여행 · 주말<br><em>청키</em> 스니커즈',dark_p=['밑창 <b>4.5cm</b>로 다리가 길어 보여요.','청바지·조거·원피스 어디에나 잘 어울려요.'],
 points=[('소가죽 + 메쉬','통기성 좋은 갑피.'),('4.5cm 밑창','가볍게 키높이.'),('돈피 깔창','부드러운 착용감.'),('2가지 컬러','화이트 · 블랙.')],
 colors=[('화이트','WHITE',I+'d_white.jpg'),('블랙','BLACK',I+'d_black.jpg')],
 details=[[I+'d_side2.jpg'],[I+'d_pair.jpg',I+'d_top.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Caleb (케일럽)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽(스플릿) + 메쉬 원단'),('안감','원단'),('깔창','돈피(돼지가죽)'),('밑창','폴리우레탄 (두께 4.5cm)'),('색상','화이트 / 블랙'),('사이즈','여성 EU 37 ~ 40')],
 size=dict(opts=['x'],note=['x']),
 sz=([37,38,39,40],'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','두꺼운 양말을 신는다면 <b>한 사이즈 업</b>을 추천드려요.','발볼이 넓거나 발등이 높아도 <b>한 사이즈 업</b>이 편해요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','화이트는 EU 37~40, 블랙은 EU 38~40만 있어요.','일부 사이즈는 재고에 따라 품절일 수 있어요.']))
 BOT_RPL=[('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>메쉬 부분은 물세탁보다 젖은 천으로 가볍게 닦아 주세요.</li>'),(BRUSH,'<div class="t">부드러운 솔로 먼지 털기</div><div class="d">메쉬 틈의 먼지는<br>부드러운 솔로 털어요.</div>')]
else:
 P=dict(code=CODE,en='FIONA',title=['여성 소가죽 플랫폼 슬리퍼','통굽 키높이 슬라이드','4.8cm 가벼운 밑창'],
 mat=['소가죽 갑피 · 인조가죽 안감','4.8cm 폴리우레탄 통굽'],chips=['여성 EU 39 – 41','2가지 컬러'],
 tag_eb='COW LEATHER · PLATFORM SLIDES',tag_h=['가볍게 키 커지는','소가죽 통굽 슬리퍼'],
 tag_p=['넓은 가죽 밴드 하나로 깔끔하게,','4.8cm 통굽의 플랫폼 슬라이드예요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · COW LEATHER',h='매끈한 소가죽 밴드',p=['발등은 <b>소가죽(스플릿)</b> 한 장으로.','군더더기 없이 깔끔한 디자인이에요.'],
   cards=[('오픈토','발가락<br>시원하게'),('넓은 밴드','발등을<br>안정감 있게'),('슬립온','신고 벗기<br>간편하게')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · FOOTBED',h='부드러운 인조가죽 풋베드',p=['발이 닿는 안쪽은 <b>인조가죽(마이크로파이버)</b>.','매끈하고 관리가 쉬워요.'],photos=[I+'d_insole.jpg',I+'d_inner.jpg']),
  dict(pill='MATERIAL 03 · 4.8cm SOLE',h='4.8cm 가벼운 통굽',p=['밑창은 발포 <b>폴리우레탄(PU)</b> 4.8cm.','가볍고 바닥 홈이 미끄럼을 줄여요.'],photos=[I+'d_sole.jpg',I+'d_back.jpg'])],
 logo_where='풋베드<br>EVERAU 로고',
 dark_h='휴가 · 산책 · 데일리<br><em>통굽</em> 슬리퍼',dark_p=['통굽 <b>4.8cm</b>로 다리가 길어 보여요.','원피스·와이드 팬츠·데님 어디에나 잘 어울려요.'],
 points=[('소가죽','매끈한 가죽 밴드.'),('4.8cm 통굽','가볍게 키높이.'),('슬립온','간편하게 신기.'),('2가지 컬러','화이트 · 블랙.')],
 colors=[('화이트','WHITE',I+'d_white.jpg'),('블랙','BLACK',I+'d_black.jpg')],
 details=[[I+'d_side2.jpg'],[I+'d_pair.jpg',I+'d_top.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Fiona (피오나)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽(스플릿)'),('안감 · 풋베드','인조가죽(마이크로파이버)'),('밑창','폴리우레탄 발포 (두께 4.8cm)'),('색상','화이트 / 블랙'),('사이즈','여성 EU 39 ~ 41')],
 size=dict(opts=['x'],note=['x']),
 sz=([39,40,41],'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.','슬리퍼라 양말 없이 신는 기준이에요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','화이트는 EU 39~41, 블랙은 EU 39·40만 있어요.','일부 사이즈는 재고에 따라 품절일 수 있어요.']))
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
