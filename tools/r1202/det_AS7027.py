import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wAS7027'; I=W+'/img/'; G.OUT=W+'/out'; CODE='AS7027'
P=dict(code=CODE,en='HAIVE',title=['5.7cm 통굽 슬라이드','스웨이드 플랫폼 슬리퍼','키높이 슬리퍼'],
 mat=['소가죽 스웨이드 갑피 · 패브릭 안감','가벼운 EVA 통굽 5.7cm'],chips=['여성 EU 35 – 41','2가지 컬러'],
 tag_eb='SUEDE · PLATFORM SLIDE',tag_h=['쏙 신는 슬라이드에','5.7cm 통굽 키높이'],
 tag_p=['넓은 소가죽 스웨이드 밴드가 발등을 감싸요.','두툼한 EVA 통굽이라 가볍게 키높이.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · COW SUEDE',h='부드러운 소가죽 스웨이드',p=['발등 밴드는 <b>소가죽 스웨이드</b>.','스티치 디테일로 내추럴한 느낌이에요.'],
   cards=[('슬라이드','쏙 신고<br>벗어요'),('5.7cm 통굽','가벼운<br>키높이'),('UGG 로고','밴드 위<br>로고')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · FABRIC INSOLE',h='패브릭 인솔',p=['발바닥이 닿는 곳은 <b>패브릭 인솔</b>.','맨발로 신어도 보송해요.'],photos=[I+'d_insole.jpg']),
  dict(pill='MATERIAL 03 · EVA PLATFORM',h='가벼운 EVA 통굽 5.7cm',p=['두툼해 보여도 <b>EVA</b>라 가벼워요.','바닥 패턴이 미끄럼을 줄여줘요.'],photos=[I+'d_sole.jpg',I+'d_heel.jpg'])],
 logo_where='밴드 위<br>UGG 로고',
 dark_h='가볍게<br><em>5.7cm</em> 키높이',dark_p=['겉은 <b>소가죽 스웨이드</b>, 바닥은 <b>EVA 통굽</b>.','동네 산책부터 카페까지 가볍게.'],
 points=[('슬라이드','신고 벗기 편하게.'),('5.7cm 통굽','가벼운 EVA 키높이.'),('소가죽 스웨이드','부드러운 내추럴 질감.'),('2가지 컬러','체스트넛 · 베이지.')],
 colors=[('체스트넛','CHESTNUT',I+'d_chestnut.jpg'),('베이지','BEIGE',I+'d_beige.jpg')],
 details=[[I+'d_top.jpg'],[I+'d_pair.jpg',I+'d_back.jpg'],[I+'d_box.jpg']],
 info=[('브랜드','AUSTRALIAN SHEPHERD® UGG<br>(에버어그)'),('모델','Haive (하이브)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽 스웨이드'),('안감 · 인솔','패브릭'),('밑창','EVA (굽 높이 5.7cm)'),('색상','체스트넛 / 베이지'),('사이즈','여성 EU 35 ~ 41')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(35,42)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','앞이 트인 슬라이드라 발 길이 기준으로 고르시면 돼요.','발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','체스트넛 EU 35 · 37 ~ 41 · 베이지 EU 35 ~ 41까지 있어요.']))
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
