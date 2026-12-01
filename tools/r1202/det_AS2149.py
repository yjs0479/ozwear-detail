import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
I='/home/claude/w2149/img/'; G.OUT='/home/claude/w2149/out'; CODE='AS2149'
P=dict(code=CODE,en='NOREN',title=['양털 칼라 버클','어그 모카신 로퍼','스웨이드 플랫폼'],
 mat=['소가죽 스웨이드 갑피 · 양털 칼라 · 울 안감','도톰한 EVA 플랫폼 밑창'],chips=['여성 EU 35 – 41','체스트넛'],
 tag_eb='SUEDE · SHEARLING COLLAR · BUCKLE',tag_h=['폭신한 양털 칼라에','버클 스트랩 포인트 모카신'],
 tag_p=['입구를 감싸는 풍성한 양털 칼라와 골드 버클 스트랩.','스티치 포인트 모카신을 도톰한 밑창 위에 올렸어요.'],
 hero=I+'d_pair.jpg',
 materials=[dict(pill='MATERIAL 01 · SUEDE',h='부드러운 스웨이드',p=['겉은 <b>소가죽 스웨이드</b>.','앞코의 화이트 스티치가 모카신 느낌을 살려요.'],
   cards=[('양털 칼라','발목을 감싸는<br>풍성한 양털'),('버클 스트랩','골드 버클로<br>포인트'),('스티치','앞코 화이트<br>스티치 장식')],photos=[I+'d_life1.jpg']),
  dict(pill='MATERIAL 02 · WOOL LINING',h='따뜻한 울 안감',p=['안쪽은 <b>울(양털) 안감</b>이라','맨발로 신어도 포근해요.'],photos=[I+'d_life4.jpg']),
  dict(pill='MATERIAL 03 · EVA PLATFORM',h='도톰한 EVA 밑창',p=['가볍고 쿠션감 있는 <b>EVA 플랫폼 밑창</b>.','실내외 모두 편하게 신어요.'],photos=[I+'d_c1.jpg'])],
 logo_where='뒤꿈치 UGG<br>로고 라벨',
 dark_h='좋은 어그는<br><em>소재</em>가 다릅니다',dark_p=['겉은 <b>소가죽 스웨이드</b>, 속은 <b>울 안감</b>.','입구엔 풍성한 양털 칼라를 둘렀어요.'],
 points=[('양털 칼라','발목까지 포근하게.'),('버클 스트랩','골드 버클 포인트.'),('플랫폼 밑창','가볍고 도톰한 EVA.'),('체스트넛','가장 많이 찾는 컬러.')],
 colors=[('체스트넛','CHESTNUT',I+'d_c2.jpg')],
 details=[[I+'d_life9.jpg'],[I+'d_life2.jpg',I+'d_life12.jpg'],[I+'d_back.jpg',I+'d_top.jpg'],[I+'d_c3.jpg']],
 info=[('브랜드','AUSTRALIAN SHEPHERD® UGG<br>(에버어그)'),('모델','Noren (노렌)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽 스웨이드'),('안감','울'),('밑창','EVA'),('색상','체스트넛'),('사이즈','여성 EU 35 ~ 41')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(35,42)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','울 안감이 도톰해서 처음엔 꼭 맞을 수 있어요. 신을수록 발에 맞게 편해져요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','체스트넛 EU 35 ~ 41까지 있어요.']))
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
