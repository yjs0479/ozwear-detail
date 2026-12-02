import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
I='/home/claude/wdk099/img/'; G.OUT='/home/claude/wdk099/out'; CODE='DK099'
P=dict(code=CODE,en='LUCCA SLIPPER',title=['퍼 칼라 니트 슬리퍼','어그 털슬리퍼','플랫폼 털 뮬'],
 mat=['니트 갑피 · 보송한 퍼 칼라','도톰한 플랫폼 밑창'],chips=['여성 S · M · L','크림 · 그레이'],
 tag_eb='KNIT · FUR COLLAR · PLATFORM',tag_h=['니트에 퍼를 두른','포근한 겨울 털슬리퍼'],
 tag_p=['짜임이 살아 있는 니트 갑피에','발등을 감싸는 풍성한 퍼 칼라를 더했어요.'],
 hero=I+'d_pair.jpg',
 materials=[dict(pill='MATERIAL 01 · KNIT',h='도톰한 니트 갑피',p=['겉은 짜임이 살아 있는 <b>니트</b>.','앞코의 가죽 로고 패치가 포인트예요.'],
   cards=[('니트','도톰한<br>니트 짜임'),('퍼 칼라','발등까지<br>풍성한 퍼'),('로고 패치','앞코<br>UGG 로고')],photos=[I+'d_c3.jpg']),
  dict(pill='MATERIAL 02 · FUR',h='풍성한 퍼 칼라 · 털 안감',p=['발목 둘레를 <b>퍼 칼라</b>가 감싸고','안쪽도 보송한 털이라 따뜻해요.'],photos=[I+'d_top.jpg']),
  dict(pill='MATERIAL 03 · OUTSOLE',h='플랫폼 트레드 밑창',p=['도톰한 <b>플랫폼</b> 밑창에','바닥 전체 트레드 패턴이 있어요.'],photos=[I+'d_sole.jpg'])],
 logo_where='앞코 UGG<br>로고 패치',
 dark_h='좋은 어그는<br><em>소재</em>가 다릅니다',dark_p=['겉은 <b>니트</b>, 발목은 <b>풍성한 퍼</b>.','플랫폼 밑창으로 키높이 효과까지.'],
 points=[('퍼 칼라','발등까지 풍성.'),('니트 갑피','도톰하고 포근.'),('플랫폼','키높이 밑창.'),('2가지 컬러','크림 · 그레이.')],
 colors=[('크림','CREAM',I+'d_c1.jpg'),('그레이','GREY',I+'d_c2.jpg')],
 details=[[I+'d_life.jpg'],[I+'d_side.jpg',I+'d_g2.jpg'],[I+'d_top.jpg',I+'d_gtop.jpg'],[I+'d_gp.jpg']],
 info=[('브랜드','UGG D&amp;KSHEEPSKIN®<br>(디케이 어그)'),('모델','Lucca Slipper (루카 슬리퍼)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','니트'),('칼라 · 안감','퍼 · 털 안감'),('색상','크림 · 그레이'),('사이즈','여성 S · M · L')],
 size=dict(opts=['x'],note=['x']))
def size_sml():
    R=[('225 ~ 230','S (EU 35-36)','S 225-230mm(EU35-36)'),('235 ~ 240','M (EU 37-38)','M 235-240mm(EU37-38)'),('245 ~ 250','L (EU 39-40)','L 245-250mm(EU39-40)')]
    rows=''.join(f'<tr><td>{a}</td><td>{b}</td><td class="r">{c}</td></tr>' for a,b,c in R)
    chk=['평소 신는 사이즈(mm)에 맞는 S · M · L을 골라 주세요.','슬리퍼라 발뒤꿈치가 열려 있어 사이즈가 조금 여유 있어요.','사이 사이즈라면 발볼이 넓은 분은 <b>큰 쪽</b>을 추천드려요.']
    pin=['📌 제품 라벨에는 <b>S · M · L</b>로 표기되어 있어요.','크림 · 그레이 모두 S · M · L이 있어요. (XL 없음)']
    return ('<div class="sec white"><div class="eb">SIZE GUIDE</div><h2>사이즈 안내</h2>'+''.join(f'<div class="chk"><i>✓</i><span>{c}</span></div>' for c in chk)+
      f'<h3 class="szh">여성 사이즈 가이드</h3><table class="vt"><tr><th>평소 사이즈(mm)</th><th>제품 라벨</th><th>옵션 선택</th></tr>{rows}</table><div class="pin">{"<br>".join(pin)}</div></div>')
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'UGG D&amp;KSHEEPSKIN® · 디케이 어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>D&amp;K SHEEPSKIN®</b>이')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_sml()+'</body></html>'
os.makedirs(G.OUT,exist_ok=True); open(G.OUT+'/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<li>천연 가죽 특성상 제품마다 색감과 결에 약간의 차이가 있을 수 있어요.</li>','<li>니트·퍼 특성상 제품마다 짜임과 털 결에 약간의 차이가 있을 수 있어요.</li>')
F=run_big(P,html_path=G.OUT+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
