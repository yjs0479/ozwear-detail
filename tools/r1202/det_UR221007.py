import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wUR221007'; I=W+'/img/'; G.OUT=W+'/out'; CODE='UR221007'
P=dict(code=CODE,en='URBAN CHELSEA',title=['어반 첼시','소가죽 첼시부츠','컬리울 안감 앵클부츠'],
 mat=['나파 소가죽 · 패턴 소가죽 갑피','컬리울 안감 · TPR/EVA 밑창'],chips=['EU 35 – 41','블랙'],
 tag_eb='NAPPA LEATHER · CURLY WOOL',tag_h=['매끈한 가죽에','따뜻한 안감까지'],
 tag_p=['부드러운 나파 소가죽에 양쪽 밴드로 쉽게 신고 벗어요.','안쪽은 컬리울이라 겨울에도 따뜻해요.'],
 hero=I+'d_pair.jpg',
 materials=[dict(pill='MATERIAL 01 · NAPPA LEATHER',h='나파 소가죽 갑피',p=['앞은 매끈한 <b>나파 소가죽</b>,','뒤는 무늬가 있는 <b>패턴 소가죽</b>이에요.'],
   cards=[('양쪽 밴드','쉽게<br>신고 벗기'),('블록 굽','안정적인<br>블록 힐'),('컬리울','속까지<br>따뜻하게')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · CURLY WOOL',h='포근한 컬리울 안감',p=['안쪽은 곱슬곱슬한 <b>컬리울(양모)</b>.','발을 감싸 따뜻해요.'],photos=[I+'d_inner.jpg']),
  dict(pill='MATERIAL 03 · TPR + EVA',h='TPR·EVA 밑창',p=['바닥은 <b>TPR·EVA</b> 밑창.','홈이 있어 미끄럼이 덜해요.'],photos=[I+'d_sole.jpg'])],
 logo_where='안쪽<br>로고 라벨',
 dark_h='좋은 겨울 부츠는<br><em>안감</em>이 다릅니다',dark_p=['겉은 <b>나파 소가죽</b>, 속은 <b>컬리울</b>.','발이 닿는 곳에 따뜻한 소재를 썼어요.'],
 points=[('나파 소가죽','매끈하고 부드러운 가죽.'),('컬리울 안감','속은 따뜻하고 포근하게.'),('양쪽 밴드','쉽게 신고 벗어요.'),('블록 굽','오래 걸어도 안정적으로.')],
 colors=[('블랙','BLACK',I+'d_black.jpg')],
 details=[[I+'d_top.jpg',I+'d_back.jpg'],[I+'d_angle.jpg']],
 info=[('브랜드','AUSTRALIAN SHEPHERD® UGG<br>(에버어그) 어반 라인'),('모델','Urban Chelsea (어반 첼시)'),('브랜드 · 디자인','호주'),('갑피','나파 소가죽 · 패턴 소가죽'),('안감','컬리울(양모)'),('밑창','TPR · EVA'),('색상','블랙'),('사이즈','EU 35 ~ 41')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(35,42)),'사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','컬리울 안감이 있어 처음엔 꼭 맞을 수 있어요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','사이즈별 재고는 옵션에서 확인해 주세요.']))
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'AUSTRALIAN SHEPHERD® UGG · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>AUSTRALIAN SHEPHERD®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
