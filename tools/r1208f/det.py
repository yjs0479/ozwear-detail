# 12/08 규칙: 쿠팡 상세 맨 위 '호주언니' 신뢰 배너 빼고 인증서만(CP_top_cert_nobrand), 상호 문구 빼기
import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
D='/home/claude/ozwear-detail/tools/detail_std'
_as=G.assemble
def assemble2(parts,top,bot,*a,**k):
    top=top.replace('CP_top_noshoes.png','CP_top_cert_nobrand.png').replace('ND_top.png','ND_top_nobrand.png')
    if isinstance(bot,str): bot=bot.replace('ND_bot.png','ND_bot_nobrand.png')
    return _as(parts,top,bot,*a,**k)
G.assemble=assemble2
B.BOT_HTML=B.BOT_HTML.replace('<li>판매자 상호: 호주언니 (Hoju Sister) · A/S 문의 +61 405 600 382</li>','<li>A/S 문의 +61 405 600 382</li>')
W='/home/claude/wEA7086'; I=W+'/img/'; G.OUT=W+'/out'; CODE='EA7086'
P=dict(code=CODE,en='MOANA',title=['통굽 메리제인','스웨이드 · 4cm 키높이','가벼운 EVA 밑창'],
 mat=['소가죽 스웨이드 갑피 · 돈피 안감','EVA 밑창 · 굽 4cm'],chips=['여성 EU 38 – 39','샌드 · 체스트넛'],
 tag_eb='COW SUEDE · PLATFORM MARY JANE',tag_h=['폭신한 통굽','메리제인'],
 tag_p=['둥근 앞코와 벨크로 스트랩의 메리제인에','가벼운 EVA 통굽을 더해 4cm 키높이 효과를 주는 데일리 슈즈예요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · COW SUEDE',h='부드러운 소가죽 스웨이드',p=['겉은 결이 고운 <b>소가죽 스웨이드</b>로 만들었어요.','벨크로 스트랩이라 신고 벗기 편해요.'],
   cards=[('4cm 키높이','자연스럽게<br>다리 길어 보이게'),('벨크로 스트랩','신고 벗기<br>간편하게'),('EVA 밑창','두툼해도<br>가볍게')],photos=[I+'d_side.jpg',I+'d_back2.jpg']),
  dict(pill='MATERIAL 02 · LINING & INSOLE',h='돈피 안감 · 돈피 깔창',p=['발에 닿는 안감과 깔창은 부드러운 <b>돈피</b>.','통기가 잘 돼 오래 신어도 편안해요.'],photos=[I+'d_insole.jpg',I+'d_insole2.jpg']),
  dict(pill='MATERIAL 03 · EVA SOLE',h='4cm EVA 통굽 밑창',p=['바닥은 가벼운 <b>EVA</b> 통굽.','굽 높이 4cm, 홈 패턴으로 미끄럼을 줄였어요.'],photos=[I+'d_sole.jpg',I+'d_sole2.jpg'])],
 logo_where='깔창·뒤꿈치<br>EVERAU 로고',
 dark_h='매일 신는<br><em>통굽 메리제인</em>',dark_p=['겉은 <b>소가죽 스웨이드</b>, 바닥은 <b>4cm EVA 통굽</b>.','청바지·슬랙스·스커트 어디에나 잘 어울려요.'],
 points=[('4cm 키높이','가벼운 EVA 통굽.'),('벨크로 스트랩','신고 벗기 편해요.'),('소가죽 스웨이드','부드럽고 따뜻한 느낌.'),('돈피 안감','발에 편안해요.')],
 colors=[('샌드','SAND',I+'d_sand.jpg'),('체스트넛','CHESTNUT',I+'d_chestnut.jpg')],
 details=[[I+'d_life1.jpg'],[I+'d_back.jpg',I+'d_top.jpg'],[I+'d_life2.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Moana (모아나)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽 스웨이드'),('안감 · 깔창','돈피'),('밑창','EVA (굽 높이 4cm)'),('색상','샌드 · 체스트넛'),('사이즈','여성 EU 38 ~ 39')],
 size=dict(opts=['x'],note=['x']),
 sz=([38,39],'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.','벨크로 스트랩으로 발등 둘레를 조절할 수 있어요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','EU 38 = 240mm · EU 39 = 245mm (브랜드 사이즈표 기준)','재고가 있는 사이즈만 판매해요.']))
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'EVERAU® · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>EVERAU®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<div class="t">결 따라 브러싱</div><div class="d">스웨이드 전용 브러시로<br>한 방향으로 쓸어요.</div>','<div class="t">결 따라 브러싱</div><div class="d">스웨이드 전용 브러시로<br>한 방향으로 쓸어요.</div>').replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>스웨이드 특성상 색이 조금씩 다를 수 있어요.</li>')
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND')
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
