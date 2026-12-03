# 12/04 02시 DK109F Olessa Fur Strap Slipper 상세 — 드롭박스 흰배경·화보, 파는 색 샌드·월넛 브라운만. 소재는 사진으로 보이는 것만.
import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std'); sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1203')
from build import *
import build as B
import gen_ozw as G
D='/home/claude/ozwear-detail/tools/detail_std'
CODE='DK109F'; I=f'/home/claude/w{CODE}/img/'; W=f'/home/claude/w{CODE}'; G.OUT=W+'/out'
def size_sxl():
    R=[('225 ~ 230','S (EU 35-36)','S 225-230mm(EU35-36)'),('235 ~ 240','M (EU 37-38)','M 235-240mm(EU37-38)'),('245 ~ 250','L (EU 39-40)','L 245-250mm(EU39-40)'),('255 ~ 265','XL (EU 41-42)','XL 255-265mm(EU41-42)')]
    rows=''.join(f'<tr><td>{a}</td><td>{b}</td><td class="r">{c}</td></tr>' for a,b,c in R)
    chk=['평소 신는 사이즈(mm)에 맞는 S · M · L · XL을 골라 주세요.','털이 도톰해서 처음엔 꼭 맞을 수 있어요. 신을수록 발에 맞게 편해져요.','사이 사이즈라면 발볼이 넓은 분은 <b>큰 쪽</b>을 추천드려요.']
    pin=['📌 제품 라벨에는 <b>S · M · L · XL</b>로 표기되어 있어요.','색상은 샌드 · 월넛 브라운 두 가지예요. 굽 높이는 공급사 자료가 없어 표기하지 않았어요.']
    return ('<div class="sec white"><div class="eb">SIZE GUIDE</div><h2>사이즈 안내</h2>'+''.join(f'<div class="chk"><i>✓</i><span>{c}</span></div>' for c in chk)+
      f'<h3 class="szh">여성 사이즈 가이드</h3><table class="vt"><tr><th>평소 사이즈(mm)</th><th>제품 라벨</th><th>옵션 선택</th></tr>{rows}</table><div class="pin">{"<br>".join(pin)}</div></div>')
szs='S · M · L · XL'
P=dict(code=CODE,en='FLUFFY FUR STRAP SLIPPER',title=['풍성한 퍼 스트랩 털슬리퍼','어그 털슬리퍼','스웨이드 털뮬'],
 mat=['스웨이드 갑피 · 풍성한 퍼 스트랩','도톰한 홈 밑창'],chips=['여성 '+szs,'샌드 · 월넛 브라운'],
 tag_eb='SUEDE · FUR · SLIPPER',tag_h=['발등을 덮는 풍성한 퍼','포근한 털슬리퍼'],
 tag_p=['스웨이드 갑피 위로 풍성한 퍼 스트랩을','발등에 크게 둘렀어요.'],
 hero=I+'d_pair.jpg',
 materials=[dict(pill='DETAIL 01 · FUR',h='풍성한 퍼 스트랩',p=['발등과 발목 둘레를 <b>보송한 퍼</b>가','도톰하게 감싸요.'],
    cards=[('퍼 스트랩','발등까지<br>포근하게'),('슬립온','쓱 신고<br>벗기 편해요'),('홈 밑창','실내외<br>겸용')],photos=[I+'d_fur.jpg']),
  dict(pill='DETAIL 02 · INSIDE',h='안쪽까지 보송하게',p=['발을 넣는 입구 둘레까지','<b>보송한 퍼</b>로 감쌌어요.'],photos=[I+'d_in.jpg']),
  dict(pill='DETAIL 03 · SOLE',h='도톰한 홈 밑창',p=['홈이 파인 <b>도톰한 밑창</b>으로','실내외 모두 신기 좋아요.'],photos=[I+'d_sole.jpg'])],
 logo_where='옆면<br>UGG 로고',
 dark_h='겨울엔<br><em>퍼 스트랩 털슬리퍼</em>',dark_p=['겉은 <b>스웨이드</b>, 발등은 <b>풍성한 퍼</b>.','집에서도, 가까운 외출에도 편해요.'],
 points=[('스웨이드','부드러운 갑피.'),('퍼 스트랩','발등까지 포근.'),('홈 밑창','실내외 겸용.'),('2가지 컬러','샌드 · 월넛 브라운.')],
 details=[[I+'d_life_s.jpg',I+'d_life_w.jpg'],[I+'d_logo.jpg']],
 info=[('브랜드','UGG D&amp;KSHEEPSKIN®<br>(디케이 어그)'),('모델','Olessa Fur Strap Slipper'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','스웨이드'),('스트랩','퍼'),('색상','샌드 · 월넛 브라운'),('사이즈','여성 '+szs)])
P['colors']=[('샌드','SAND',I+'d_pair.jpg'),('월넛 브라운','WALNUT BROWN',I+'d_pair_w.jpg')]; P['size']=dict(opts=['x'],note=['x'])
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'UGG D&amp;KSHEEPSKIN® · 디케이 어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>D&amp;K SHEEPSKIN®</b>이')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_sxl()+'</body></html>'
os.makedirs(G.OUT,exist_ok=True); open(G.OUT+'/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<li>천연 가죽 특성상 제품마다 색감과 결에 약간의 차이가 있을 수 있어요.</li>','<li>스웨이드·퍼 특성상 제품마다 색감과 털 결에 약간의 차이가 있을 수 있어요.</li>')
F=run_big(P,html_path=G.OUT+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND')
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
R='/home/claude/ozwear-detail/r1204ev/'+CODE; os.makedirs(R,exist_ok=True)
print(CODE,len(G.split(F,R+'/cp')),len(G.split(F1,R+'/nd')),len(G.split(F2,R+'/hj')))
