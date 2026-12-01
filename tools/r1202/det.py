import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import gen_ozw as G
from PIL import Image
I='/home/claude/w3057/img/'
G.OUT='/home/claude/w3057/out'
P=dict(code='AS3057',en='COATED ULTRA MINI',title=['코팅 방수 울트라 미니','클리어 레인 어그부츠','양털 안감 숏부츠'],
 mat=['투명 코팅 겉면 · 양털(시어링) 안감','가벼운 고무 밑창'],chips=['여성 EU 36 – 41','2가지 컬러'],
 tag_eb='CLEAR COATED · ULTRA MINI',tag_h=['비 오는 날에도 신는','투명 코팅 울트라 미니'],
 tag_p=['양털 부츠 겉면을 투명하게 코팅해 물기와 얼룩에 강해요.','속은 포근한 양털, 겉은 반짝이는 클리어 룩.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · CLEAR COATING',h='투명 코팅 겉면',p=['양털 결이 그대로 비치는 <b>투명 코팅</b>.','눈 · 비 · 진흙 얼룩을 물티슈로 쓱 닦아요.'],
   cards=[('물기에 강함','코팅 겉면이<br>물기를<br>막아줘요'),('쉬운 관리','얼룩은<br>젖은 천으로<br>닦아내요'),('클리어 룩','양털 결이<br>비치는<br>독특한 디자인')],photos=[I+'d_iv4.jpg']),
  dict(pill='MATERIAL 02 · SHEARLING',h='포근한 양털 안감',p=['발이 닿는 안쪽은 <b>양털(시어링)</b>.','겨울에도 따뜻하고 보송하게 신어요.'],photos=[I+'d_ivtop.jpg',I+'d_natop.jpg']),
  dict(pill='MATERIAL 03 · LOGO BAND',h='UGG 로고 밴드 & 풀탭',p=['옆면 <b>UGG Australian Shepherd</b> 로고 밴드와','뒤꿈치 풀탭으로 신고 벗기 편해요.'],photos=[I+'d_iv3.jpg',I+'d_na2.jpg'])],
 logo_where='옆면 로고 밴드와<br>뒤꿈치 로고 라벨',
 dark_h='비 오는 날에도<br><em>어그</em>를 신으세요',dark_p=['겉은 <b>투명 코팅</b>, 속은 <b>양털</b>.','젖을까 걱정하던 양털 부츠를 날씨 상관없이.'],
 points=[('코팅 방수 겉면','눈 · 비 오는 날에도 편하게.'),('양털 안감','속은 따뜻하고 보송하게.'),('울트라 미니 기장','발목 아래 짧아 어디에나.'),('2가지 컬러','아이보리 · 내추럴(블랙 밑창).')],
 colors=[('아이보리','IVORY',I+'d_iv1.jpg'),('내추럴','NATURAL',I+'d_na1.jpg')],
 details=[[I+'d_all2.jpg'],[I+'d_iv2.jpg',I+'d_na3.jpg'],[I+'d_na4.jpg']],
 info=[('브랜드','AUSTRALIAN SHEPHERD® UGG<br>(에버어그)'),('모델','Coated Ultra Mini<br>(코티드 울트라 미니)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('겉면','투명 코팅'),('안감','양털 (시어링)'),('밑창','고무'),('색상','아이보리 / 내추럴'),('사이즈','여성 EU 36 ~ 41<br>(EU 35 없음)')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(36,42)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','양털 안감이 도톰해서 처음엔 꼭 맞을 수 있어요. 신을수록 발에 맞게 편해져요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','이 제품은 <b>EU 36(230mm)부터</b> 있어요.']))
h=G.build(P)
h=h.replace('OZWEAR® UGG · AS3057','AUSTRALIAN SHEPHERD® UGG · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>AUSTRALIAN SHEPHERD®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
open('/home/claude/w3057/full.html','w').write(h)
import build as B
B.BOT_HTML=B.BOT_HTML.replace('<div class="t">결 따라 브러싱</div><div class="d">스웨이드 전용 브러시로<br>한 방향으로 쓸어요.</div>','<div class="t">코팅 면 닦기</div><div class="d">얼룩은 젖은 천으로<br>가볍게 닦아내요.</div>').replace('<li>방수 제품이 아니므로 비나 눈이 많은 날에는 착용을 피해주세요.</li>','<li>신발 입구로 물이 들어가지 않게 주의해주세요.</li>').replace('<li>천연 가죽 특성상 제품마다 색감과 결에 약간의 차이가 있을 수 있어요.</li>','<li>코팅 특성상 접히는 부분에 주름이 생길 수 있어요.</li>')
F=run_big(P,html_path='/home/claude/w3057/full.html'); print('CP',F.size)
od=G.OUT+'/AS3057'
parts=G.render(h,860,od+'/ND')
D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
