import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wEA2044'; I=W+'/img/'; G.OUT=W+'/out'; CODE='EA2044'
P=dict(code=CODE,en='SIERRA',title=['스트랩 스웨이드 클로그','뒤축 없는 뮬 슬리퍼','실내외 겸용'],
 mat=['소가죽 스웨이드 갑피 · 패브릭 안감','패브릭 인솔 · EVA 밑창'],chips=['여성 EU 35 – 41','2가지 컬러'],
 tag_eb='SUEDE · STRAP CLOG',tag_h=['쏙 신고 나가는','스트랩 클로그'],
 tag_p=['앞코를 감싸는 스웨이드 클로그에','앞뒤로 넘기는 스트랩을 달았어요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · COW SUEDE',h='부드러운 소가죽 스웨이드',p=['겉은 <b>소가죽 스웨이드</b>.','매트하고 부드러운 질감이에요.'],
   cards=[('클로그','앞코를<br>감싸는 모양'),('2WAY 스트랩','뒤로 넘기면<br>슬링백'),('스냅 단추','스트랩<br>고정')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · STRAP',h='앞뒤로 넘기는 스트랩',p=['스트랩을 <b>앞으로</b> 두면 뮬,','<b>뒤꿈치로</b> 넘기면 슬링백처럼 신어요.'],photos=[I+'d_strap.jpg',I+'d_top.jpg']),
  dict(pill='MATERIAL 03 · EVA SOLE',h='가벼운 EVA 밑창',p=['바닥은 홈이 깊게 파인 <b>EVA</b> 밑창.','가볍고 실내외 모두 편하게 신어요.'],photos=[I+'d_sole.jpg',I+'d_sole2.jpg'])],
 logo_where='옆면<br>EVERAU 로고',
 dark_h='매일 신는<br><em>스웨이드</em> 클로그',dark_p=['겉은 <b>소가죽 스웨이드</b>, 스트랩으로 <b>2가지 방법</b>.','집 앞부터 카페까지 가볍게.'],
 points=[('클로그','앞코를 감싸는 모양.'),('2WAY 스트랩','뮬 · 슬링백.'),('소가죽 스웨이드','부드러운 질감.'),('2가지 컬러','체스트넛 · 블랙.')],
 colors=[('체스트넛','CHESTNUT',I+'d_chestnut.jpg'),('블랙','BLACK',I+'d_black.jpg')],
 details=[[I+'d_side2.jpg'],[I+'d_pair.jpg',I+'d_back.jpg'],[I+'d_box.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Sierra (시에라)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽 스웨이드'),('안감 · 인솔','패브릭'),('밑창','EVA'),('색상','체스트넛 / 블랙'),('사이즈','여성 EU 35 ~ 41')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(35,42)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','뒤가 트인 클로그라 발 길이 기준으로 고르시면 돼요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','일부 사이즈는 재고에 따라 품절일 수 있어요.']))
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'EVERAU® · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>EVERAU®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>스웨이드 특성상 물에 젖으면 얼룩이 생길 수 있어요.</li>')
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
