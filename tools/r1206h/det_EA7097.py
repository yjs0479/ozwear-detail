import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wEA7097'; I=W+'/img/'; G.OUT=W+'/out'; CODE='EA7097'
P=dict(code=CODE,en='LIRRA',title=['스웨이드 발목 스트랩 샌들','소가죽 스웨이드 갑피','1cm 고무 밑창'],
 mat=['소가죽 스웨이드(스플릿) 갑피 · PU 안감','고무 밑창 1cm'],chips=['여성 EU 36 – 41','2가지 컬러'],
 tag_eb='COW SUEDE · ANKLE STRAP SANDALS',tag_h=['부드러운 스웨이드','발목 스트랩 플랫 샌들'],
 tag_p=['넓은 스웨이드 밴드가 발을 편하게 감싸고,','발목 버클 스트랩으로 걸을 때도 단단히 잡아줘요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · COW SUEDE',h='소가죽 스웨이드 갑피',p=['겉은 결이 고운 <b>소가죽 스웨이드</b>.','넓은 밴드가 발등을 부드럽게 감싸요.'],
   cards=[('발목 스트랩','버클로<br>길이 조절'),('스퀘어 토','깔끔한<br>앞코'),('플랫','1cm<br>편안한 높이')],photos=[I+'d_side2.jpg']),
  dict(pill='MATERIAL 02 · BUCKLE',h='발목 버클 스트랩',p=['메탈 버클로 <b>발목 둘레를 조절</b>해요.','걸을 때 뒤꿈치가 벗겨지지 않아요.'],photos=[I+'d_back.jpg',I+'d_pair.jpg']),
  dict(pill='MATERIAL 03 · RUBBER SOLE',h='1cm 고무 밑창',p=['바닥은 홈이 있는 <b>고무</b> 밑창.','가볍고 미끄럼을 줄여 줘요.'],photos=[I+'d_sole.jpg',I+'d_top.jpg'])],
 logo_where='갑피 · 인솔<br>EVERAU 로고',
 dark_h='봄여름 매일 신는<br><em>스웨이드</em> 샌들',dark_p=['겉은 <b>소가죽 스웨이드</b>, 밑창은 <b>1cm 고무</b>.','원피스·데님·린넨 팬츠 어디에나.'],
 points=[('발목 스트랩','버클로 조절.'),('넓은 밴드','발등을 편하게.'),('소가죽 스웨이드','부드러운 촉감.'),('2가지 컬러','샌드 · 체스트넛.')],
 colors=[('샌드','SAND',I+'d_sand.jpg'),('체스트넛','CHESTNUT',I+'d_chestnut.jpg')],
 details=[[I+'d_side.jpg'],[I+'d_pair.jpg',I+'d_back.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Lirra (리라)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽 스웨이드(스플릿)'),('안감','PU'),('밑창','고무 (밑창 높이 약 1cm)'),('색상','샌드 / 체스트넛'),('사이즈','여성 EU 36 ~ 41')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(36,42)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','발목 스트랩은 버클로 조절할 수 있어요.','발볼이 넓다면 <b>한 사이즈 업</b>을 추천드려요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','일부 사이즈는 재고에 따라 품절일 수 있어요.']))
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'EVERAU® · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>EVERAU®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>가죽 특성상 물에 젖으면 얼룩이 생길 수 있어요.</li>')
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
