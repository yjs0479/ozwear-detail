import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wEA2013'; I=W+'/img/'; G.OUT=W+'/out'; CODE='EA2013'
P=dict(code=CODE,en='CROFT',title=['뽀글이 울 퍼 슬리퍼','버클 스트랩 슬라이드','플랫폼 4.5cm'],
 mat=['울(양모) 퍼 갑피 · 인조 양털 안감','인조 양털 인솔 · 고무 밑창 4.5cm'],chips=['여성 EU 35 – 41','3가지 컬러'],
 tag_eb='WOOL FUR · PLATFORM SLIDE',tag_h=['폭신하게 신는','뽀글이 슬라이드'],
 tag_p=['곱슬곱슬한 울 퍼로 감싼 슬라이드에','버클 스트랩과 4.5cm 플랫폼 밑창을 더했어요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · WOOL FUR',h='곱슬곱슬 울(양모) 퍼',p=['겉은 <b>울(양모) 퍼</b>.','폭신하고 따뜻한 뽀글이 질감이에요.'],
   cards=[('뽀글이','곱슬한<br>울 퍼'),('버클 스트랩','발등<br>포인트'),('플랫폼','밑창<br>4.5cm')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · LINING',h='부드러운 안감 · 인솔',p=['안감과 인솔은 <b>인조 양털</b>.','맨발에 닿아도 포근해요.'],photos=[I+'d_top.jpg',I+'d_back.jpg']),
  dict(pill='MATERIAL 03 · RUBBER SOLE',h='4.5cm 고무 플랫폼 밑창',p=['바닥은 무늬가 있는 <b>고무</b> 밑창.','키높이 효과에 실내외 모두 편해요.'],photos=[I+'d_sole.jpg',I+'d_side2.jpg'])],
 logo_where='인솔<br>EVERAU 로고',
 dark_h='겨울에 신는<br><em>뽀글이</em> 슬리퍼',dark_p=['겉은 <b>울(양모) 퍼</b>, 밑창은 <b>4.5cm 플랫폼</b>.','집 안에서도 집 앞에서도 따뜻하게.'],
 points=[('울 퍼','폭신한 뽀글이.'),('버클 스트랩','발등 포인트.'),('플랫폼 4.5cm','키높이 밑창.'),('3가지 컬러','그린 · 그레이 · 블랙.')],
 colors=[('그린','GREEN',I+'d_green.jpg'),('그레이','GREY',I+'d_grey.jpg'),('블랙','BLACK',I+'d_black.jpg')],
 details=[[I+'d_side2.jpg'],[I+'d_pair.jpg',I+'d_top2.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Croft (크로프트)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','울(양모) 퍼'),('안감 · 인솔','인조 양털'),('밑창','고무 (밑창 높이 4.5cm)'),('색상','그린 / 그레이 / 블랙'),('사이즈','여성 EU 35 ~ 41')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(35,42)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','뒤가 트인 슬라이드라 발 길이 기준으로 고르시면 돼요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','일부 사이즈는 재고에 따라 품절일 수 있어요.']))
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'EVERAU® · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>EVERAU®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>울 퍼 특성상 초기에 털 빠짐이 있을 수 있어요.</li>')
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
