import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wEA5063M'; I=W+'/img/'; G.OUT=W+'/out'; CODE='EA5063M'
P=dict(code=CODE,en='HAZCO MEN',title=['남성 퍼 클로그','뒤축 없는 털 뮬 슬리퍼','실내외 겸용'],
 mat=['소가죽 스웨이드 갑피 · 울 안감','울 인솔 · EVA 밑창 · 속굽 2cm'],chips=['남성 EU 42 – 44','3가지 컬러'],
 tag_eb='SUEDE · FUR CLOG',tag_h=['쏙 신고 나가는','남성 털 클로그'],
 tag_p=['앞코를 감싸는 스웨이드 클로그 안에','포근한 울 안감을 넣었어요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · COW SUEDE',h='부드러운 소가죽 스웨이드',p=['겉은 <b>소가죽 스웨이드</b>.','매트하고 부드러운 질감이에요.'],
   cards=[('클로그','앞코를<br>감싸는 모양'),('버클 스트랩','발등<br>포인트'),('뒤트임 뮬','쏙 신고<br>벗어요')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · WOOL',h='포근한 울 안감 · 울 인솔',p=['안쪽과 발바닥은 <b>울(양모)</b>.','겨울에도 발이 따뜻해요.'],photos=[I+'d_lining.jpg',I+'d_top.jpg']),
  dict(pill='MATERIAL 03 · EVA SOLE',h='EVA 밑창 · 속굽 2cm',p=['바닥은 가벼운 <b>EVA</b> 밑창(1cm).','뒤꿈치 안쪽에 <b>2cm 속굽</b>이 있어요.'],photos=[I+'d_sole.jpg',I+'d_back.jpg'])],
 logo_where='인솔<br>EVERAU 로고',
 dark_h='매일 신는<br><em>남성</em> 털 클로그',dark_p=['겉은 <b>소가죽 스웨이드</b>, 속은 <b>포근한 울</b>.','집 앞 산책부터 실내까지 편하게.'],
 points=[('클로그','앞코를 감싸는 모양.'),('울 안감','포근하고 따뜻하게.'),('속굽 2cm','티 나지 않게 키높이.'),('3가지 컬러','체스트넛 · 카리부 · 초콜릿.')],
 colors=[('체스트넛','CHESTNUT',I+'d_chestnut.jpg'),('카리부','CARIBOU',I+'d_caribou.jpg'),('초콜릿','CHOCOLATE',I+'d_chocolate.jpg')],
 details=[[I+'d_side2.jpg'],[I+'d_pair.jpg',I+'d_strap.jpg'],[I+'d_box.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Hazco Men (하즈코 남성)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽 스웨이드'),('안감 · 인솔','울(양모)'),('밑창','EVA (밑창 1cm, 속굽 2cm)'),('색상','체스트넛 / 카리부 / 초콜릿'),('사이즈','남성 EU 42 ~ 44')],
 size=dict(opts=['x'],note=['x']),
 sz=([42,43,44],'남성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','뒤가 트인 클로그라 발 길이 기준으로 고르시면 돼요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','남성 EU 42 ~ 44 세 사이즈로 나와요.']))
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'EVERAU® · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>EVERAU®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>울 안감 특성상 초기에 털 빠짐이 있을 수 있어요.</li>')
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
