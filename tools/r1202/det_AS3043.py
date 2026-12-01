import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
I='/home/claude/w3043/img/'; G.OUT='/home/claude/w3043/out'; CODE='AS3043'
P=dict(code=CODE,en='NATALIA',title=['레이스업 덕부츠','퍼 카라 방한부츠','플랫폼 2.75cm'],
 mat=['레더 파이버 갑피 · 고무 느낌 앞코 쉘','포근한 퍼 카라 · TPR 밑창'],chips=['여성 EU 37 – 40','체스트넛'],
 tag_eb='LACE-UP · DUCK BOOT',tag_h=['눈 오는 날에도','든든한 레이스업 부츠'],
 tag_p=['발등을 감싸는 앞코 쉘과 깊은 홈 밑창.','발목은 폭신한 퍼 카라로 따뜻하게 감쌌어요.'],
 hero=I+'d_life0.jpg',
 materials=[dict(pill='POINT 01 · FUR COLLAR',h='폭신한 퍼 카라',p=['발목을 감싸는 <b>퍼 카라</b>.','접어 신어도, 세워 신어도 예뻐요.'],
   cards=[('퍼 카라','발목까지<br>포근하게'),('레이스업','발에 맞게<br>조여 신어요'),('플랫폼 2.75cm','키높이<br>깊은 홈 밑창')],photos=[I+'d_collar.jpg']),
  dict(pill='POINT 02 · DUCK TOE',h='덕부츠 앞코 쉘',p=['발등 앞쪽은 <b>매끈한 쉘</b>로 감싸','눈길 · 진흙길에도 관리가 쉬워요.'],photos=[I+'d_toe.jpg',I+'d_lace.jpg']),
  dict(pill='POINT 03 · LINING',h='따뜻한 안감',p=['안쪽은 <b>보송한 섬유 안감</b>.','겨울 외출에도 발이 포근해요.'],photos=[I+'d_lining.jpg'])],
 logo_where='카라 옆<br>로고 탭',
 dark_h='겨울 외출엔<br><em>덕부츠</em>',dark_p=['앞은 <b>쉘</b>, 발목은 <b>퍼 카라</b>.','눈 오는 날 가장 먼저 꺼내 신는 부츠.'],
 points=[('퍼 카라','발목까지 포근하게.'),('레이스업','발에 맞게 조여 신어요.'),('플랫폼 2.75cm','깊은 홈 밑창.'),('체스트넛','블랙 쉘과 투톤.')],
 colors=[('체스트넛','CHESTNUT',I+'d_c1.jpg')],
 details=[[I+'d_life3.jpg'],[I+'d_pair.jpg',I+'d_pair2.jpg'],[I+'d_back.jpg',I+'d_top.jpg'],[I+'d_heel.jpg']],
 info=[('브랜드','AUSTRALIAN SHEPHERD® UGG<br>(에버어그)'),('모델','Natalia (나탈리아)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','레더 파이버(소가죽 섬유)'),('안감 · 인솔','합성 섬유'),('밑창','TPR'),('굽 높이','플랫폼 2.75cm'),('색상','체스트넛'),('사이즈','여성 EU 37 ~ 40')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(37,41)),'여성 사이즈 가이드',['공급사 안내: <b>크게 나오는 편</b>이에요.','사이즈 사이에 있다면 <b>작은 쪽</b>을 골라 주세요.','두꺼운 양말을 신는다면 평소 사이즈 그대로도 좋아요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','체스트넛 EU 37 ~ 40까지 있어요.']))
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'AUSTRALIAN SHEPHERD® UGG · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>AUSTRALIAN SHEPHERD®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
os.makedirs('/home/claude/w3043',exist_ok=True); open('/home/claude/w3043/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>퍼 소재 특성상 초기에 털 빠짐이 있을 수 있어요.</li>')
F=run_big(P,html_path='/home/claude/w3043/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
