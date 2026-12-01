import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wAS7026'; I=W+'/img/'; G.OUT=W+'/out'; CODE='AS7026'
P=dict(code=CODE,en='EIVE',title=['5.9cm 통굽 스트랩 샌들','스웨이드 플랫폼 샌들','벨크로 키높이 샌들'],
 mat=['소가죽 스웨이드 스트랩 · 패브릭 안감','가벼운 EVA 통굽 5.9cm'],chips=['여성 EU 36 – 40','2가지 컬러'],
 tag_eb='SUEDE · PLATFORM SANDAL',tag_h=['넓은 스웨이드 스트랩에','5.9cm 통굽 키높이'],
 tag_p=['발등 크로스 스트랩과 발목 벨크로 스트랩.','두툼한 EVA 통굽이라 가볍게 키높이.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · COW SUEDE',h='부드러운 소가죽 스웨이드',p=['스트랩은 <b>소가죽 스웨이드</b>.','발에 닿는 느낌이 부드러워요.'],
   cards=[('크로스 스트랩','발등을<br>감싸요'),('벨크로','발목 길이<br>조절'),('UGG 로고','스트랩 위<br>로고')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · STRAP',h='발목 벨크로 스트랩',p=['발목 스트랩은 <b>벨크로</b>로 길이 조절.','걸어도 벗겨지지 않게 잡아줘요.'],photos=[I+'d_strap.jpg',I+'d_insole.jpg']),
  dict(pill='MATERIAL 03 · EVA PLATFORM',h='가벼운 EVA 통굽 5.9cm',p=['두툼해 보여도 <b>EVA</b>라 가벼워요.','바닥 패턴이 미끄럼을 줄여줘요.'],photos=[I+'d_sole.jpg',I+'d_heel.jpg'])],
 logo_where='스트랩 위<br>UGG 로고',
 dark_h='가볍게<br><em>5.9cm</em> 키높이',dark_p=['겉은 <b>소가죽 스웨이드</b>, 바닥은 <b>EVA 통굽</b>.','휴가지부터 동네 산책까지 가볍게.'],
 points=[('스트랩 샌들','발등·발목을 잡아줘요.'),('5.9cm 통굽','가벼운 EVA 키높이.'),('벨크로','길이를 맞춰 편하게.'),('2가지 컬러','베이지 · 체스트넛.')],
 colors=[('베이지','BEIGE',I+'d_beige.jpg'),('체스트넛','CHESTNUT',I+'d_chestnut.jpg')],
 details=[[I+'d_top.jpg'],[I+'d_pair.jpg',I+'d_back.jpg'],[I+'d_box.jpg']],
 info=[('브랜드','AUSTRALIAN SHEPHERD® UGG<br>(에버어그)'),('모델','Eive (에이브)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽 스웨이드'),('안감 · 인솔','패브릭'),('밑창','EVA (굽 높이 5.9cm)'),('색상','베이지 / 체스트넛'),('사이즈','여성 EU 36 ~ 40')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(36,41)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','발목 스트랩은 벨크로로 길이를 맞출 수 있어요.','사이즈 사이라면 <b>큰 쪽</b>을 추천드려요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','베이지 EU 36 ~ 40 · 체스트넛 EU 36 ~ 37까지 있어요.']))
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
