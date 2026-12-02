import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
I='/home/claude/wdk070/img/'; G.OUT='/home/claude/wdk070/out'; CODE='DK070C'
P=dict(code=CODE,en='SUEDE ULTRA MINI',title=['소가죽 스웨이드','어그 울트라 미니','털안감 숏부츠'],
 mat=['소가죽 스웨이드 갑피 · 털 안감','가벼운 트레드 밑창'],chips=['여성 EU 36 – 41','체스트넛 · 블랙'],
 tag_eb='COW SUEDE · FUR LINING · ULTRA MINI',tag_h=['매일 손이 가는','기본 울트라 미니 부츠'],
 tag_p=['결이 고운 소가죽 스웨이드에','안쪽은 보송한 털 안감이에요.'],
 hero=I+'d_pair.jpg',
 materials=[dict(pill='MATERIAL 01 · COW SUEDE',h='부드러운 소가죽 스웨이드',p=['겉은 결이 고운 <b>소가죽 스웨이드</b>.','뒤꿈치에 D&amp;K 로고 라벨이 있어요.'],
   cards=[('소가죽 스웨이드','결이 고운<br>스웨이드 갑피'),('털 안감','맨발로도<br>포근하게'),('울트라 미니','신고 벗기 편한<br>짧은 기장')],photos=[I+'d_suede.jpg']),
  dict(pill='MATERIAL 02 · LINING',h='보송한 털 안감',p=['발목 입구부터 안쪽까지 <b>털 안감</b>이라','한겨울에도 따뜻해요.'],photos=[I+'d_top.jpg']),
  dict(pill='MATERIAL 03 · OUTSOLE',h='트레드 패턴 밑창',p=['바닥 전체 <b>트레드 패턴</b>으로','실내외 모두 편하게 걸어요.'],photos=[I+'d_sole.jpg'])],
 logo_where='뒤꿈치 D&amp;K<br>로고 라벨',
 dark_h='좋은 어그는<br><em>소재</em>가 다릅니다',dark_p=['겉은 <b>소가죽 스웨이드</b>, 속은 <b>보송한 털</b>.','어떤 옷에도 어울리는 기본 울트라 미니.'],
 points=[('소가죽 스웨이드','부드러운 갑피.'),('털 안감','맨발로도 포근.'),('울트라 미니','신고 벗기 편해요.'),('2가지 컬러','체스트넛 · 블랙.')],
 colors=[('체스트넛','CHESTNUT',I+'d_c1.jpg'),('블랙','BLACK',I+'d_c2.jpg')],
 details=[[I+'d_duo.jpg'],[I+'d_bp.jpg'],[I+'d_b2.jpg',I+'d_btop.jpg']],
 info=[('브랜드','UGG D&amp;KSHEEPSKIN®<br>(디케이 어그)'),('모델','Suede Ultra Mini (스웨이드 울트라 미니)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽 스웨이드'),('안감','털 안감'),('색상','체스트넛 · 블랙'),('사이즈','여성 EU 36 ~ 41')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(36,42)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','털 안감이 도톰해서 처음엔 꼭 맞을 수 있어요. 신을수록 발에 맞게 편해져요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','체스트넛 · 블랙 모두 EU 36 ~ 41까지 있어요.']))
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'UGG D&amp;KSHEEPSKIN® · 디케이 어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>D&amp;K SHEEPSKIN®</b>이')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
os.makedirs(G.OUT,exist_ok=True); open(G.OUT+'/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<li>천연 가죽 특성상 제품마다 색감과 결에 약간의 차이가 있을 수 있어요.</li>','<li>스웨이드 특성상 제품마다 색감과 결에 약간의 차이가 있을 수 있어요.</li>')
F=run_big(P,html_path=G.OUT+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
