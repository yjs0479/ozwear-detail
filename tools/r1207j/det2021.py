import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
for k,mm,o in [('36-37','230~235','230-235mm(EU36-37)'),('38-39','240~245','240-245mm(EU38-39)'),('40-41','250~265','250-265mm(EU40-41)')]:
    B.MM[k]=mm; B.OPT[k]=o
W='/home/claude/wEA2021'; I=W+'/img/'; G.OUT=W+'/out'; CODE='EA2021'
P=dict(code=CODE,en='CLOUD SLIPPERS PLUS',title=['구름 쿠션 슬리퍼','통굽 EVA 슬라이드','욕실 · 실내 · 외출 겸용'],
 mat=['폭신한 EVA 일체형','물에 강하고 가벼운 소재'],chips=['여성 EU 36 – 41','5가지 컬러'],
 tag_eb='EVA · CLOUD SLIDES',tag_h=['구름 밟는 듯 폭신한','통굽 쿠션 슬리퍼'],
 tag_p=['두툼한 EVA 한 덩어리로 만들어','가볍고 물에 젖어도 걱정 없어요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · EVA',h='가볍고 폭신한 EVA',p=['전체가 <b>EVA 발포 소재</b> 일체형.','가볍고 쿠션감이 좋아요.'],
   cards=[('물결 디자인','입체감 있는<br>라인'),('통굽 쿠션','발바닥<br>폭신하게'),('일체형','물에 젖어도<br>OK')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · FOOTBED',h='발 모양 따라 오목한 바닥',p=['발바닥이 닿는 면은 <b>오목하게</b> 파여','발이 안정감 있게 자리 잡아요.'],photos=[I+'d_top.jpg',I+'d_pair.jpg']),
  dict(pill='MATERIAL 03 · SOLE',h='미끄럼 줄인 바닥 패턴',p=['바닥에 <b>지그재그 패턴</b>을 넣어','욕실·베란다에서도 덜 미끄러워요.'],photos=[I+'d_sole.jpg',I+'d_back.jpg'])],
 logo_where='호주 브랜드<br>EVERAU 정품',
 dark_h='집에서도 밖에서도<br><em>구름</em> 슬리퍼',dark_p=['통째로 <b>EVA</b>라 가볍고 물에 강해요.','욕실·실내·동네 산책까지.'],
 points=[('통굽 쿠션','폭신한 착화감.'),('EVA 일체형','물에 젖어도 OK.'),('미끄럼 패턴','바닥 지그재그.'),('5가지 컬러','핑크 · 그린 · 그레이 · 블랙 · 화이트.')],
 colors=[('핑크','PINK',I+'d_pink.jpg'),('그린','GREEN',I+'d_green.jpg'),('그레이','GREY',I+'d_grey.jpg'),('블랙','BLACK',I+'d_black.jpg'),('화이트','WHITE',I+'d_white.jpg')],
 details=[[I+'d_side2.jpg'],[I+'d_pair.jpg',I+'d_back.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Cloud Slippers Plus (클라우드 슬리퍼 플러스)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('소재','EVA 발포 (일체형)'),('포장','신발 상자 없음 (비닐 포장)'),('색상','핑크 / 그린 / 그레이 / 블랙 / 화이트'),('사이즈','여성 EU 36-37 · 38-39 · 40-41')],
 size=dict(opts=['x'],note=['x']),
 sz=(['36-37','38-39','40-41'],'여성 사이즈 가이드',['사이즈가 <b>두 사이즈씩 묶여</b> 나와요 (예: EU 36-37).','평소 사이즈가 묶음 안에 들어가는 옵션을 골라 주세요.','슬리퍼라 약간 여유 있게 신는 제품이에요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','EU 40-41은 핑크 · 그린만 있어요.','일부 사이즈·컬러는 재고에 따라 품절일 수 있어요.']))
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'EVERAU® · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>EVERAU®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>EVA 소재는 뜨거운 곳(차 안·난로 옆)에 두면 변형될 수 있어요.</li>').replace('<li>가죽 특성상 물에 젖으면 얼룩이 생길 수 있어요.</li>','')
B.BOT_HTML=B.BOT_HTML.replace('<div class="t">결 따라 브러싱</div><div class="d">스웨이드 전용 브러시로<br>한 방향으로 쓸어요.</div>','<div class="t">물세척 가능</div><div class="d">흐르는 물에 헹구고<br>그늘에서 말려 주세요.</div>')
B.BOT_HTML=B.BOT_HTML.replace('<li>방수 제품이 아니므로 비나 눈이 많은 날에는 착용을 피해주세요.</li>','<li>젖은 바닥에서는 미끄러질 수 있으니 조심해 주세요.</li>').replace('<li>천연 가죽 특성상 제품마다 색감과 결에 약간의 차이가 있을 수 있어요.</li>','<li>모니터 환경에 따라 실제 색상과 약간 차이가 있을 수 있어요.</li>')
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
