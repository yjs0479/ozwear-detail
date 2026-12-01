import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wAS5024'; I=W+'/img/'; G.OUT=W+'/out'; CODE='AS5024'
P=dict(code=CODE,en='MARVEN',title=['스웨이드 클로그','뒤축 없는 뮬 슬리퍼','실내외 겸용'],
 mat=['소가죽 스웨이드 갑피 · 마이크로파이버 안감','EVA·고무 밑창 · 속굽 3cm'],chips=['여성 EU 35 – 40','2가지 컬러'],
 tag_eb='SUEDE · CLOG',tag_h=['쏙 신고 나가는','스웨이드 클로그'],
 tag_p=['앞코를 감싸는 소가죽 스웨이드에 뒤가 트인 뮬.','안쪽 3cm 속굽이 숨어 있어요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · COW SUEDE',h='부드러운 소가죽 스웨이드',p=['겉은 <b>소가죽 스웨이드</b>.','매트하고 부드러운 질감이에요.'],
   cards=[('클로그','앞코를<br>감싸는 모양'),('뒤트임 뮬','쏙 신고<br>벗어요'),('UGG 로고','옆면<br>로고')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · INSOLE',h='마이크로파이버 안감 · 속굽 3cm',p=['안쪽은 <b>마이크로파이버</b> 안감.','발뒤꿈치에 <b>3cm 속굽</b>이 숨어 있어요.'],photos=[I+'d_insole.jpg']),
  dict(pill='MATERIAL 03 · EVA + RUBBER',h='EVA·고무 밑창',p=['바닥은 <b>EVA·고무</b> 밑창(1cm).','가볍고 실내외 모두 편하게 신어요.'],photos=[I+'d_sole.jpg',I+'d_heel.jpg'])],
 logo_where='옆면<br>UGG 로고',
 dark_h='매일 신는<br><em>스웨이드</em> 클로그',dark_p=['겉은 <b>소가죽 스웨이드</b>, 속은 <b>3cm 속굽</b>.','집 앞부터 카페까지 가볍게.'],
 points=[('클로그','앞코를 감싸는 모양.'),('속굽 3cm','티 나지 않게 키높이.'),('소가죽 스웨이드','부드러운 질감.'),('2가지 컬러','체스트넛 · 토프.')],
 colors=[('체스트넛','CHESTNUT',I+'d_chestnut.jpg'),('토프','TAUPE',I+'d_taupe.jpg')],
 details=[[I+'d_top.jpg'],[I+'d_pair.jpg',I+'d_back.jpg'],[I+'d_box.jpg']],
 info=[('브랜드','AUSTRALIAN SHEPHERD® UGG<br>(에버어그)'),('모델','Marven (마븐)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽 스웨이드'),('안감','마이크로파이버'),('밑창','EVA · 고무 (밑창 1cm, 속굽 3cm)'),('색상','체스트넛 / 토프'),('사이즈','여성 EU 35 ~ 40')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(35,41)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','뒤가 트인 뮬이라 발 길이 기준으로 고르시면 돼요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','체스트넛 EU 35 ~ 40 · 토프 EU 38 ~ 40까지 있어요.']))
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'AUSTRALIAN SHEPHERD® UGG · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>AUSTRALIAN SHEPHERD®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>스웨이드 특성상 물에 젖으면 얼룩이 생길 수 있어요.</li>')
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
