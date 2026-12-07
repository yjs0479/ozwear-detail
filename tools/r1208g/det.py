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
B.MM.update({40:'250',41:'260',42:'265',43:'275',44:'280',45:'285',46:'295'})
B.OPT.update({40:'250mm(EU40)',41:'260mm(EU41)',42:'265mm(EU42)',43:'275mm(EU43)',44:'280mm(EU44)',45:'285mm(EU45)',46:'295mm(EU46)'})
W='/home/claude/wEA2051'; I=W+'/img/'; G.OUT=W+'/out'; CODE='EA2051'
P=dict(code=CODE,en='JUSTICE',title=['남성 벨크로 슬라이드','소가죽 스웨이드','코르크 풋베드 · 3cm 쿠션'],
 mat=['소가죽 스웨이드 갑피 · 스웨이드 깔창','코르크 풋베드 · 고무+EVA 밑창'],chips=['남성 EU 41 – 46','체스트넛 · 샌드'],
 tag_eb='COW SUEDE · VELCRO SLIDE',tag_h=['한 장 넓은 스트랩','벨크로 슬라이드'],
 tag_p=['넓은 스웨이드 스트랩을 벨크로로 조절하는 슬라이드예요.','발등 높이에 맞춰 조이고, 코르크 풋베드가 발을 편하게 받쳐줘요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · COW SUEDE',h='부드러운 소가죽 스웨이드',p=['넓은 스트랩은 결이 고운 <b>소가죽 스웨이드</b>.','안쪽 <b>벨크로</b>로 발등에 맞게 조절해요.'],
   cards=[('벨크로 조절','발등 높이에<br>맞춰 조이기'),('코르크 풋베드','발 모양을<br>편하게 받쳐줘요'),('3cm 쿠션','오래 서 있어도<br>편안하게')],photos=[I+'d_side.jpg',I+'d_side2.jpg']),
  dict(pill='MATERIAL 02 · FOOTBED',h='스웨이드 깔창 · 코르크 풋베드',p=['발이 닿는 곳은 부드러운 <b>스웨이드</b>.','깔창 쿠션 3cm로 폭신하게 받쳐줘요.'],photos=[I+'d_insole.jpg',I+'d_top.jpg']),
  dict(pill='MATERIAL 03 · OUTSOLE',h='고무 + EVA 밑창',p=['바닥은 <b>고무와 EVA</b>를 섞어 가볍고 미끄럼에 강해요.','밑창 두께 1cm, 깔창 쿠션 3cm.'],photos=[I+'d_sole.jpg',I+'d_sole2.jpg'])],
 logo_where='스트랩 옆·깔창<br>EVERAU 로고',
 dark_h='여름엔 맨발로,<br><em>겨울엔 양말과 함께</em>',dark_p=['겉은 <b>소가죽 스웨이드</b>, 바닥은 <b>코르크 풋베드</b>.','집 앞 산책부터 실내화까지 사계절 편하게 신어요.'],
 points=[('벨크로 스트랩','발등에 맞게 조절.'),('소가죽 스웨이드','부드럽고 고급스럽게.'),('코르크 풋베드','발을 편하게 받쳐줘요.'),('빅사이즈','EU 45·46까지.')],
 colors=[('체스트넛','CHESTNUT',I+'d_chestnut.jpg'),('샌드','SAND',I+'d_sand.jpg')],
 details=[[I+'d_life1.jpg'],[I+'d_back.jpg',I+'d_top2.jpg'],[I+'d_life2.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Justice (저스티스)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽 스웨이드'),('안감 · 깔창','마이크로파이버 · 소가죽 스웨이드'),('밑창','고무 + EVA (두께 1cm, 깔창 쿠션 3cm)'),('색상','체스트넛 · 샌드'),('사이즈','남성 EU 41 ~ 46')],
 size=dict(opts=['x'],note=['x']),
 sz=([41,42,43,44,45,46],'남성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.','벨크로 스트랩으로 발등 둘레를 조절할 수 있어요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','브랜드 사이즈표(발 길이) 기준: EU41 259 · EU42 266 · EU43 273 · EU44 280 · EU45 287 · EU46 294mm','재고가 있는 색·사이즈만 판매해요.']))
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'EVERAU® · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>EVERAU®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<div class="t">결 따라 브러싱</div><div class="d">스웨이드 전용 브러시로<br>한 방향으로 쓸어요.</div>','<div class="t">결 따라 브러싱</div><div class="d">스웨이드 전용 브러시로<br>한 방향으로 쓸어요.</div>').replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>스웨이드·코르크 특성상 색이 조금씩 다를 수 있어요.</li>')
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND')
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
