import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
I='/home/claude/wdk083/img/'; G.OUT='/home/claude/wdk083/out'; CODE='DK083'
P=dict(code=CODE,en='KENIA SLIPPER',title=['퍼 칼라 플랫폼','어그 털슬리퍼','스웨이드 털 뮬'],
 mat=['스웨이드 갑피 · 풍성한 퍼 칼라','도톰한 플랫폼 밑창'],chips=['여성 S · M · L · XL','체스트넛 · 샌드 · 블랙'],
 tag_eb='SUEDE · FUR COLLAR · PLATFORM',tag_h=['풍성한 퍼 칼라','플랫폼 털슬리퍼'],
 tag_p=['부드러운 스웨이드 갑피에','발등을 감싸는 풍성한 퍼 칼라를 둘렀어요.'],
 hero=I+'d_pair.jpg',
 materials=[dict(pill='MATERIAL 01 · SUEDE',h='부드러운 스웨이드',p=['겉은 결이 고운 <b>스웨이드</b>.','옆면 UGG 로고가 포인트예요.'],
   cards=[('스웨이드','결이 고운<br>스웨이드'),('퍼 칼라','발등까지<br>풍성한 퍼'),('플랫폼','도톰한<br>키높이 밑창')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · FUR',h='풍성한 퍼 칼라 · 털 안감',p=['발목 둘레를 <b>퍼 칼라</b>가 감싸고','안쪽도 보송한 털이라 따뜻해요.'],photos=[I+'d_top.jpg']),
  dict(pill='MATERIAL 03 · OUTSOLE',h='플랫폼 트레드 밑창',p=['도톰한 <b>플랫폼</b> 밑창에','바닥 전체 트레드 패턴이 있어요.'],photos=[I+'d_sole.jpg'])],
 logo_where='옆면 UGG<br>D&amp;K 로고',
 dark_h='좋은 어그는<br><em>소재</em>가 다릅니다',dark_p=['겉은 <b>스웨이드</b>, 발목은 <b>풍성한 퍼</b>.','플랫폼 밑창으로 키높이 효과까지.'],
 points=[('퍼 칼라','발등까지 풍성.'),('스웨이드','부드러운 갑피.'),('플랫폼','키높이 밑창.'),('3가지 컬러','체스트넛 · 샌드 · 블랙.')],
 colors=[('체스트넛','CHESTNUT',I+'d_c1.jpg'),('샌드','SAND',I+'d_c2.jpg'),('블랙','BLACK',I+'d_c3.jpg')],
 details=[[I+'d_l1.jpg'],[I+'d_l2.jpg',I+'d_l3.jpg'],[I+'d_sp.jpg',I+'d_bp.jpg'],[I+'d_btop.jpg']],
 info=[('브랜드','UGG D&amp;KSHEEPSKIN®<br>(디케이 어그)'),('모델','Kenia Slipper (케니아 슬리퍼)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','스웨이드'),('칼라 · 안감','퍼 · 털 안감'),('색상','체스트넛 · 샌드 · 블랙'),('사이즈','여성 S · M · L · XL')],
 size=dict(opts=['x'],note=['x']))
def size_sml():
    R=[('225 ~ 230','S (EU 35-36)','S 225-230mm(EU35-36)'),('235 ~ 240','M (EU 37-38)','M 235-240mm(EU37-38)'),('245 ~ 250','L (EU 39-40)','L 245-250mm(EU39-40)'),('255 ~ 265','XL (EU 41-42)','XL 255-265mm(EU41-42)')]
    rows=''.join(f'<tr><td>{a}</td><td>{b}</td><td class="r">{c}</td></tr>' for a,b,c in R)
    chk=['평소 신는 사이즈(mm)에 맞는 S · M · L · XL을 골라 주세요.','슬리퍼라 발뒤꿈치가 열려 있어 사이즈가 조금 여유 있어요.','사이 사이즈라면 발볼이 넓은 분은 <b>큰 쪽</b>을 추천드려요.']
    pin=['📌 제품 라벨에는 <b>S · M · L · XL</b>로 표기되어 있어요.','체스트넛 · 샌드 · 블랙 모두 S ~ XL이 있어요.']
    return ('<div class="sec white"><div class="eb">SIZE GUIDE</div><h2>사이즈 안내</h2>'+''.join(f'<div class="chk"><i>✓</i><span>{c}</span></div>' for c in chk)+
      f'<h3 class="szh">여성 사이즈 가이드</h3><table class="vt"><tr><th>평소 사이즈(mm)</th><th>제품 라벨</th><th>옵션 선택</th></tr>{rows}</table><div class="pin">{"<br>".join(pin)}</div></div>')
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'UGG D&amp;KSHEEPSKIN® · 디케이 어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>D&amp;K SHEEPSKIN®</b>이')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_sml()+'</body></html>'
os.makedirs(G.OUT,exist_ok=True); open(G.OUT+'/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<li>천연 가죽 특성상 제품마다 색감과 결에 약간의 차이가 있을 수 있어요.</li>','<li>스웨이드·퍼 특성상 제품마다 색감과 털 결에 약간의 차이가 있을 수 있어요.</li>')
F=run_big(P,html_path=G.OUT+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
