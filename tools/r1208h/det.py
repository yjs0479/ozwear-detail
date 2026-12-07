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
W='/home/claude/wEA1031'; I=W+'/img/'; G.OUT=W+'/out'; CODE='EA1031'
P=dict(code=CODE,en='PINEA',title=['태슬 드라이빙 모카신','부드러운 소가죽 스웨이드','가벼운 플랫 로퍼'],
 mat=['소가죽 스웨이드 갑피 · 돈피 안감','돈피 인솔 · 고무 밑창 0.5cm'],chips=['여성 EU 37 – 41','샌드 · 체스트넛 · 초콜릿'],
 tag_eb='COW SUEDE · TASSEL MOCCASIN',tag_h=['가볍게 신는','태슬 모카신'],
 tag_p=['앞코의 가죽 끈 리본과 태슬,','발을 부드럽게 감싸는 스웨이드 모카신이에요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · COW SUEDE',h='부드러운 소가죽 스웨이드',p=['겉은 결이 고운 <b>소가죽 스웨이드</b>.','손으로 꿰맨 듯한 모카신 스티치예요.'],
   cards=[('모카신','발을 감싸는<br>스티치'),('태슬 리본','앞코<br>포인트'),('플랫','밑창 0.5cm<br>가벼운 착화')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · LINING',h='돈피 안감 · 인솔',p=['안감과 인솔은 <b>돈피(돼지가죽)</b>.','맨발에도 부드럽게 닿아요.'],photos=[I+'d_inside.jpg',I+'d_inside2.jpg']),
  dict(pill='MATERIAL 03 · RUBBER SOLE',h='미끄럼 방지 고무 밑창',p=['바닥은 무늬가 있는 <b>고무</b> 밑창.','운전할 때도 걸을 때도 편해요.'],photos=[I+'d_sole.jpg',I+'d_back.jpg'])],
 logo_where='옆선<br>EVERAU 로고',
 dark_h='매일 신는<br><em>스웨이드</em> 모카신',dark_p=['겉은 <b>소가죽 스웨이드</b>, 안은 <b>돈피</b>.','출근길부터 주말 나들이까지 가볍게.'],
 points=[('드라이빙 모카신','발을 감싸는 모양.'),('태슬 리본','앞코 포인트.'),('소가죽 스웨이드','부드러운 질감.'),('3가지 컬러','샌드 · 체스트넛 · 초콜릿.')],
 colors=[('샌드','SAND',I+'d_sand.jpg'),('체스트넛','CHESTNUT',I+'d_chestnut.jpg'),('초콜릿','CHOCOLATE',I+'d_chocolate.jpg')],
 details=[[I+'d_life1.jpg'],[I+'d_top.jpg',I+'d_pair2.jpg'],[I+'d_tassel.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Pinea (피니아)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽 스웨이드'),('안감 · 인솔','돈피(돼지가죽)'),('밑창','고무 (밑창 높이 0.5cm)'),('색상','샌드 · 체스트넛 · 초콜릿'),('사이즈','여성 EU 37 ~ 41')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(37,42)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','스웨이드 모카신은 신을수록 발에 맞게 길들여져요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','재고가 있는 색·사이즈만 판매해요.']))
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'EVERAU® · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>EVERAU®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<div class="t">결 따라 브러싱</div><div class="d">스웨이드 전용 브러시로<br>한 방향으로 쓸어요.</div>','<div class="t">결 따라 브러싱</div><div class="d">스웨이드 전용 브러시로<br>한 방향으로 쓸어요.</div>').replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>스웨이드 특성상 물에 젖으면 얼룩이 생길 수 있어요.</li>')
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND')
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
