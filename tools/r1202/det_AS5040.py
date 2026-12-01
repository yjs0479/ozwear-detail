import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
I='/home/claude/w5040/img/'; G.OUT='/home/claude/w5040/out'; CODE='AS5040'
P=dict(code=CODE,en='VAREN',title=['빅레이스 스니커즈 뮬','어그 양털 뮬 슬리퍼','스웨이드 울 안감'],
 mat=['소가죽 스웨이드 갑피 · 울 안감','가벼운 EVA 밑창'],chips=['여성 EU 35 – 41','샌드'],
 tag_eb='SUEDE · BIG LACE · MULE',tag_h=['스니커즈처럼 끈을 묶고','뮬처럼 쏙 신는 양털 슈즈'],
 tag_p=['굵은 패턴 레이스와 스웨이드 스니커즈 디자인.','뒤가 트인 뮬이라 신고 벗기 편해요.'],
 hero=I+'d_pair.jpg',
 materials=[dict(pill='MATERIAL 01 · SUEDE',h='스웨이드 스니커즈 디자인',p=['겉은 <b>소가죽 스웨이드</b>에 메쉬 포인트.','굵은 패턴 레이스가 스니커즈 느낌을 살려요.'],
   cards=[('빅 레이스','굵은 패턴<br>신발끈 포인트'),('뮬 디자인','뒤가 트여<br>쏙 신어요'),('양털 칼라','입구를 감싸는<br>폭신한 털')],photos=[I+'d_life1.jpg']),
  dict(pill='MATERIAL 02 · WOOL LINING',h='포근한 울 안감',p=['안쪽은 <b>울(양털) 안감</b>.','맨발로 신어도 따뜻하고 포근해요.'],photos=[I+'d_life5.jpg']),
  dict(pill='MATERIAL 03 · EVA SOLE',h='가벼운 EVA 밑창',p=['폭신한 <b>EVA 폼 밑창</b>이라','실내외 모두 가볍게 신어요.'],photos=[I+'d_c1.jpg'])],
 logo_where='안쪽 UGG<br>로고 라벨',
 dark_h='좋은 어그는<br><em>소재</em>가 다릅니다',dark_p=['겉은 <b>소가죽 스웨이드</b>, 속은 <b>울 안감</b>.','발이 닿는 곳에 따뜻한 소재를 썼어요.'],
 points=[('빅 레이스','스니커즈 같은 포인트.'),('뮬 디자인','뒤가 트여 편하게.'),('울 안감','속은 따뜻하고 포근하게.'),('샌드','어디에나 어울리는 컬러.')],
 colors=[('샌드','SAND',I+'d_c2.jpg')],
 details=[[I+'d_life2.jpg'],[I+'d_life6.jpg',I+'d_life4.jpg'],[I+'d_back.jpg',I+'d_top.jpg'],[I+'d_c3.jpg']],
 info=[('브랜드','AUSTRALIAN SHEPHERD® UGG<br>(에버어그)'),('모델','Varen (바렌)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽 스웨이드'),('안감','울'),('밑창','EVA'),('색상','샌드'),('사이즈','여성 EU 35 ~ 41')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(35,42)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','울 안감이 도톰해서 처음엔 꼭 맞을 수 있어요. 신을수록 발에 맞게 편해져요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','샌드 EU 35 ~ 41까지 있어요.']))
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'AUSTRALIAN SHEPHERD® UGG · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>AUSTRALIAN SHEPHERD®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
open('full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>울 안감 특성상 초기에 털 빠짐이 있을 수 있어요.</li>')
F=run_big(P,html_path=os.path.abspath('full.html')); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
