import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wEA5065'; I=W+'/img/'; G.OUT=W+'/out'; CODE='EA5065'
P=dict(code=CODE,en='CAPRA',title=['벨크로 크로스 스트랩','스웨이드 메리제인 스니커즈','3.5cm 쿠션 고무 밑창'],
 mat=['소가죽 스웨이드 갑피 · 패브릭 안감','고무 밑창 3.5cm'],chips=['여성 EU 35 – 41','3가지 컬러'],
 tag_eb='SUEDE · MARY JANE SNEAKERS',tag_h=['한 번에 신고 벗는','벨크로 스니커즈'],
 tag_p=['X자로 교차하는 벨크로 스트랩과','도톰한 고무 밑창의 스웨이드 스니커즈예요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · COW SUEDE',h='부드러운 소가죽 스웨이드',p=['겉은 <b>소가죽 스웨이드</b>.','보송한 결의 매트한 질감이에요.'],
   cards=[('크로스 스트랩','X자<br>벨크로'),('메리제인','발등이 트인<br>디자인'),('밑창 3.5cm','은근한<br>키높이')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · LINING',h='패브릭 안감',p=['안감은 부드러운 <b>패브릭</b>.','양말과 함께 편하게 신어요.'],photos=[I+'d_top.jpg',I+'d_back.jpg']),
  dict(pill='MATERIAL 03 · RUBBER SOLE',h='도톰한 고무 밑창',p=['바닥은 무늬가 깊은 <b>고무</b> 밑창 3.5cm.','오래 걸어도 편하고 잘 미끄러지지 않아요.'],photos=[I+'d_sole.jpg',I+'d_side2.jpg'])],
 logo_where='스트랩<br>EVERAU 로고',
 dark_h='매일 신는<br><em>스웨이드</em> 스니커즈',dark_p=['겉은 <b>소가죽 스웨이드</b>, 안은 <b>패브릭</b>.','출근길부터 주말 나들이까지 가볍게.'],
 points=[('벨크로 스트랩','쉽게 신고 벗기.'),('메리제인','발등이 트인 디자인.'),('스웨이드','보송한 질감.'),('3가지 컬러','그레이화이트 · 체스트넛 · 샌드.')],
 colors=[('그레이화이트','GREY WHITE',I+'d_greywhite.jpg'),('체스트넛','CHESTNUT',I+'d_chestnut.jpg'),('샌드','SAND',I+'d_sand.jpg')],
 details=[[I+'d_side2.jpg'],[I+'d_pair.jpg',I+'d_top2.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Capra (카프라)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽 스웨이드'),('안감','패브릭'),('밑창','고무 (밑창 높이 3.5cm)'),('색상','그레이화이트 / 체스트넛 / 샌드'),('사이즈','여성 EU 35 ~ 41')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(35,42)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','벨크로로 발등 둘레를 조절할 수 있어요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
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
