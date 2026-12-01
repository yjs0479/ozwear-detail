import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
I='/home/claude/w3186/img/'; G.OUT='/home/claude/w3186/out'; CODE='AS3186'
P=dict(code=CODE,en='RIVEN',title=['레더 울트라 미니','어그부츠 숏부츠','울 안감 털부츠'],
 mat=['소가죽(스플릿 레더) 갑피 · 울 안감','가벼운 EVA 밑창'],chips=['여성 EU 35 – 41','2가지 컬러'],
 tag_eb='LEATHER · ULTRA MINI',tag_h=['매끈한 레더로 완성한','데일리 울트라 미니'],
 tag_p=['발목 아래로 짧게 떨어지는 울트라 미니 실루엣.','매끈한 레더 겉면이라 어떤 옷에도 깔끔하게 어울려요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · LEATHER',h='매끈한 레더 갑피',p=['겉면은 <b>소가죽 스플릿 레더</b>.','스웨이드보다 얼룩 관리가 쉬워 매일 신기 좋아요.'],
   cards=[('깔끔한 광택','은은한 광이<br>도는 레더'),('쉬운 관리','마른 천으로<br>닦아내요'),('데일리','어떤 옷에도<br>잘 어울려요')],photos=[I+'d_life0.jpg']),
  dict(pill='MATERIAL 02 · WOOL LINING',h='포근한 울 안감',p=['안쪽은 따뜻한 <b>울(양털) 안감</b>.','겨울에도 발이 포근하게 감싸져요.'],photos=[I+'d_life5.jpg']),
  dict(pill='MATERIAL 03 · EVA SOLE',h='가벼운 EVA 밑창',p=['도톰하지만 가벼운 <b>EVA 밑창</b>이라','오래 걸어도 편안해요.'],photos=[I+'d_bk1.jpg'])],
 logo_where='뒤꿈치 UGG<br>로고 라벨',
 dark_h='좋은 어그는<br><em>소재</em>가 다릅니다',dark_p=['겉은 <b>소가죽 레더</b>, 속은 <b>울 안감</b>.','발이 닿는 곳에 따뜻한 소재를 썼어요.'],
 points=[('레더 겉면','매끈하고 관리가 쉬워요.'),('울 안감','속은 따뜻하고 포근하게.'),('울트라 미니 기장','발목 아래 짧은 기장.'),('2가지 컬러','블랙 · 다크 체스트넛.')],
 colors=[('블랙','BLACK',I+'d_bk1.jpg'),('다크 체스트넛','DARK CHESTNUT',I+'d_dc1.jpg')],
 details=[[I+'d_life10.jpg'],[I+'d_life3.jpg',I+'d_life6.jpg'],[I+'d_bk2.jpg',I+'d_dc2.jpg'],[I+'d_top.jpg']],
 info=[('브랜드','AUSTRALIAN SHEPHERD® UGG<br>(에버어그)'),('모델','Riven (리븐)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽 스플릿 레더 (마이크로파이버)'),('안감','울'),('밑창','EVA'),('색상','블랙 / 다크 체스트넛'),('사이즈','여성 EU 35 ~ 41')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(35,42)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','울 안감이 도톰해서 처음엔 꼭 맞을 수 있어요. 신을수록 발에 맞게 편해져요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','블랙 · 다크 체스트넛 모두 EU 35 ~ 41까지 있어요.']))
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'AUSTRALIAN SHEPHERD® UGG · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>AUSTRALIAN SHEPHERD®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
open('full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<div class="t">결 따라 브러싱</div><div class="d">스웨이드 전용 브러시로<br>한 방향으로 쓸어요.</div>','<div class="t">레더 닦기</div><div class="d">얼룩은 마른 천으로<br>가볍게 닦아내요.</div>').replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>울 안감 특성상 초기에 털 빠짐이 있을 수 있어요.</li>')
F=run_big(P,html_path=os.path.abspath('full.html')); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
