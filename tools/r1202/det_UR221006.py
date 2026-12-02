import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wUR221006'; I=W+'/img/'; G.OUT=W+'/out'; CODE='UR221006'
P=dict(code=CODE,en='URBAN MARTIN',title=['어반 마틴','양털 커프 워커부츠','레이스업 앵클부츠'],
 mat=['소가죽 · 누벅 갑피 · 컬리울 안감','양가죽 깔창 · TPR/EVA 밑창'],chips=['EU 35 – 41','4가지 컬러'],
 tag_eb='LEATHER · CURLY WOOL',tag_h=['접어서, 펴서','두 가지로 신는 워커부츠'],
 tag_p=['양털 커프를 접으면 앵클, 펴면 발목까지 따뜻하게.','끈으로 조여 발에 꼭 맞게 신어요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · LEATHER',h='소가죽 · 누벅 갑피',p=['그레이·블랙은 <b>소가죽</b>,','그린·블루는 <b>엠보 누벅 가죽</b>이에요.'],
   cards=[('양털 커프','접어도 펴도<br>따뜻하게'),('레이스업','끈으로<br>꼭 맞게'),('트랙 밑창','두툼한<br>워커 밑창')],photos=[I+'d_grey.jpg']),
  dict(pill='MATERIAL 02 · CURLY WOOL',h='포근한 컬리울 안감',p=['안쪽은 곱슬곱슬한 <b>컬리울(양모)</b>,','깔창은 <b>양가죽</b>이라 따뜻해요.'],photos=[I+'d_inner.jpg']),
  dict(pill='MATERIAL 03 · TPR + EVA',h='홈이 깊은 TPR·EVA 밑창',p=['바닥은 <b>TPR·EVA</b> 밑창.','홈이 깊어 겨울 길에서도 든든해요.'],photos=[I+'d_sole.jpg'])],
 logo_where='커프 가죽 패치<br>로고 각인',
 dark_h='좋은 겨울 부츠는<br><em>안감</em>이 다릅니다',dark_p=['겉은 <b>가죽</b>, 속은 <b>컬리울</b>.','발이 닿는 곳에 따뜻한 소재를 썼어요.'],
 points=[('양털 커프','접거나 펴서 두 가지 스타일.'),('컬리울 안감','속은 따뜻하고 포근하게.'),('워커 밑창','두툼한 TPR·EVA 밑창.'),('4가지 컬러','그린 · 그레이 · 블루 · 블랙.')],
 colors=[('그린','GREEN',I+'d_green.jpg'),('그레이','GREY',I+'d_grey.jpg'),('블루','BLUE',I+'d_blue.jpg'),('블랙','BLACK',I+'d_black.jpg')],
 details=[[I+'d_top.jpg',I+'d_pair.jpg'],[I+'d_back.jpg',I+'d_box.jpg']],
 info=[('브랜드','AUSTRALIAN SHEPHERD® UGG<br>(에버어그) 어반 라인'),('모델','Urban Martin (어반 마틴)'),('브랜드 · 디자인','호주'),('갑피','그레이·블랙: 소가죽 / 그린·블루: 엠보 누벅 가죽<br>(가죽 패치: 베지터블 가죽)'),('안감','컬리울(양모)'),('깔창','양가죽'),('밑창','TPR · EVA'),('색상','그린 / 그레이 / 블루 / 블랙'),('사이즈','EU 35 ~ 41')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(35,42)),'사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','컬리울 안감이 도톰해서 처음엔 꼭 맞을 수 있어요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','색상마다 있는 사이즈가 달라요. 옵션에서 확인해 주세요.']))
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'AUSTRALIAN SHEPHERD® UGG · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>AUSTRALIAN SHEPHERD®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
