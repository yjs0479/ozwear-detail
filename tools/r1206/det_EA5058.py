import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
B.MM[45]='300~305'; B.OPT[45]='300-305mm(EU45)'
W='/home/claude/wEA5058'; I=W+'/img/'; G.OUT=W+'/out'; CODE='EA5058'
P=dict(code=CODE,en='MADISON',title=['레이스업 모카신','스웨이드 남성 로퍼','플랫폼 3cm'],
 mat=['소가죽 스웨이드 갑피 · 메시 안감','소가죽 인솔 · EVA 밑창 3cm'],chips=['남성 EU 39 – 45','2가지 컬러'],
 tag_eb='SUEDE · LACE-UP',tag_h=['끈 묶는','스웨이드 모카신'],
 tag_p=['통통한 앞코에 끈을 묶는 모카신.','발목 둘레의 자수 밴드가 포인트예요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · COW SUEDE',h='부드러운 소가죽 스웨이드',p=['겉은 <b>소가죽 스웨이드</b>.','매트하고 부드러운 질감이에요.'],
   cards=[('레이스업','끈으로<br>발에 맞게'),('자수 밴드','발목 둘레<br>포인트'),('EVERAU 로고','뒤꿈치<br>로고')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · INSOLE',h='메시 안감 · 소가죽 인솔',p=['안쪽은 통기성 좋은 <b>메시 안감</b>.','발이 닿는 인솔은 <b>소가죽</b>이에요.'],photos=[I+'d_top.jpg',I+'d_insole.jpg']),
  dict(pill='MATERIAL 03 · EVA SOLE',h='가벼운 EVA 밑창 3cm',p=['바닥은 <b>EVA</b> 밑창(3cm).','가볍고 쿠션감이 있어 오래 걸어도 편해요.'],photos=[I+'d_sole.jpg',I+'d_heel.jpg'])],
 logo_where='뒤꿈치<br>EVERAU 로고',
 dark_h='매일 신는<br><em>스웨이드</em> 모카신',dark_p=['겉은 <b>소가죽 스웨이드</b>, 밑창은 <b>3cm EVA</b>.','청바지·슬랙스 어디에나 잘 어울려요.'],
 points=[('레이스업','끈으로 발에 맞게 조절.'),('플랫폼 3cm','가볍게 키높이.'),('소가죽 스웨이드','부드러운 질감.'),('2가지 컬러','블랙 · 체스트넛.')],
 colors=[('블랙','BLACK',I+'d_black.jpg'),('체스트넛','CHESTNUT',I+'d_chestnut.jpg')],
 details=[[I+'d_side2.jpg'],[I+'d_pair.jpg',I+'d_back.jpg'],[I+'d_box.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Madison (매디슨)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽 스웨이드'),('안감','메시 패브릭'),('인솔','소가죽'),('밑창','EVA (굽 높이 3cm)'),('색상','블랙 / 체스트넛'),('사이즈','남성 EU 39 ~ 45')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(39,46)),'남성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','끈으로 발등 높이를 조절할 수 있어요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','블랙·체스트넛 모두 EU 39 ~ 45 (일부 사이즈는 재고에 따라 품절일 수 있어요).']))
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
