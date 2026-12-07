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
W='/home/claude/wEA7062'; I=W+'/img/'; G.OUT=W+'/out'; CODE='EA7062'
P=dict(code=CODE,en='LAYNE',title=['더블 버클 스트랩 샌들','부드러운 소가죽 스웨이드','코르크 풋베드 · 뒤끈'],
 mat=['소가죽 스웨이드 갑피 · 스웨이드 깔창','EVA+고무 밑창 1cm · 풋베드 2cm'],chips=['여성 EU 38 – 39','체스트넛'],
 tag_eb='COW SUEDE · DOUBLE BUCKLE SANDAL',tag_h=['뒤끈까지 단단한','버클 샌들'],
 tag_p=['앞쪽 두 줄 버클과 뒤꿈치 스트랩으로','발을 안정감 있게 잡아 주는 샌들이에요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · COW SUEDE',h='부드러운 소가죽 스웨이드',p=['겉은 결이 고운 <b>소가죽 스웨이드</b>.','앤티크 골드 버클로 길이를 맞춰요.'],
   cards=[('더블 버클','발등 두 줄<br>길이 조절'),('뒤끈','뒤꿈치 버클<br>벗겨짐 방지'),('풋베드','발바닥 모양<br>코르크 2cm')],photos=[I+'d_buckle.jpg']),
  dict(pill='MATERIAL 02 · FOOTBED',h='스웨이드 깔창 · 코르크 풋베드',p=['깔창은 <b>소가죽 스웨이드</b>.','발 모양을 따라 굴곡진 풋베드예요.'],photos=[I+'d_insole.jpg',I+'d_cork.jpg']),
  dict(pill='MATERIAL 03 · SOLE',h='가벼운 EVA+고무 밑창',p=['바닥은 무늬가 있는 <b>EVA+고무</b> 밑창.','밑창 1cm · 풋베드 2cm로 편안해요.'],photos=[I+'d_sole.jpg',I+'d_side.jpg'])],
 logo_where='깔창<br>EVERAU 로고',
 dark_h='여름 내내 신는<br><em>스웨이드</em> 샌들',dark_p=['겉은 <b>소가죽 스웨이드</b>, 바닥은 <b>코르크 풋베드</b>.','산책부터 여행까지 가볍게.'],
 points=[('더블 버클','발등 길이 조절.'),('뒤꿈치 스트랩','걸을 때 안정감.'),('코르크 풋베드','발 모양 굴곡.'),('체스트넛','데일리 브라운.')],
 colors=[('체스트넛','CHESTNUT',I+'d_chestnut.jpg')],
 details=[[I+'d_life1.jpg'],[I+'d_top.jpg',I+'d_angle.jpg'],[I+'d_life2.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Layne (레인)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽 스웨이드(스플릿)'),('안감','마이크로파이버'),('깔창','소가죽 스웨이드(스플릿)'),('밑창','EVA+고무 (밑창 1cm · 풋베드 2cm)'),('색상','체스트넛'),('사이즈','여성 EU 38 · 39')],
 size=dict(opts=['x'],note=['x']),
 sz=([38,39],'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','버클로 발등과 뒤꿈치 길이를 조절할 수 있어요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','재고가 있는 사이즈만 판매해요.']))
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
