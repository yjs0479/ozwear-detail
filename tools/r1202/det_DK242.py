import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
I='/home/claude/wdk242/img/'; G.OUT='/home/claude/wdk242/out'; CODE='DK242'
P=dict(code=CODE,en='TWEED MARY JANE',title=['트위드 메리제인','어그 털 메리제인','벨크로 스트랩 털신'],
 mat=['트위드 원단 갑피 · 보송한 털 안감','도톰한 트레드 밑창'],chips=['여성 EU 35 – 41','누드 · 블랙'],
 tag_eb='TWEED · FUR LINING · MARY JANE',tag_h=['트위드로 완성한','포근한 겨울 메리제인'],
 tag_p=['반짝이는 실이 섞인 트위드 원단에','안쪽은 보송한 털 안감이에요.'],
 hero=I+'d_pair.jpg',
 materials=[dict(pill='MATERIAL 01 · TWEED',h='고급스러운 트위드 갑피',p=['겉은 결이 살아 있는 <b>트위드 원단</b>.','둥근 앞코로 발이 편안해요.'],
   cards=[('트위드','은은한 반짝임<br>트위드 원단'),('벨크로 스트랩','붙였다 떼어<br>발등 조절'),('라운드 토','넉넉한<br>둥근 앞코')],photos=[I+'d_tweed.jpg']),
  dict(pill='MATERIAL 02 · LINING',h='보송한 털 안감',p=['안쪽 전체가 <b>보송한 털 안감</b>이라','맨발로 신어도 따뜻해요.'],photos=[I+'d_lining.jpg']),
  dict(pill='MATERIAL 03 · OUTSOLE',h='트레드 패턴 밑창',p=['바닥 테두리까지 <b>트레드 패턴</b>이 있어','실내외 모두 편하게 신어요.'],photos=[I+'d_side.jpg'])],
 logo_where='스트랩 UGG<br>레터링 로고',
 dark_h='좋은 어그는<br><em>소재</em>가 다릅니다',dark_p=['겉은 <b>트위드</b>, 속은 <b>보송한 털</b>.','로고 스트랩으로 귀여운 포인트를 줬어요.'],
 points=[('트위드 원단','은은하게 반짝이는 갑피.'),('벨크로 스트랩','발등 맞춤 조절.'),('털 안감','맨발로도 포근.'),('2가지 컬러','누드 · 블랙.')],
 colors=[('누드','NUDE',I+'d_c1.jpg'),('블랙','BLACK',I+'d_c2.jpg')],
 details=[[I+'d_life1.jpg'],[I+'d_bl1.jpg',I+'d_bl2.jpg'],[I+'d_top.jpg',I+'d_btop.jpg'],[I+'d_two.jpg'],[I+'d_bl3.jpg',I+'d_nl.jpg']],
 info=[('브랜드','UGG D&amp;KSHEEPSKIN®<br>(디케이 어그)'),('모델','Tweed Mary Jane (트위드 메리제인)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','트위드 원단'),('안감','털 안감'),('색상','누드 · 블랙'),('사이즈','여성 EU 35 ~ 41 (블랙 EU 36 ~ 41)')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(35,42)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','털 안감이 도톰해서 처음엔 꼭 맞을 수 있어요. 신을수록 발에 맞게 편해져요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','누드 EU 35 ~ 41 · 블랙 EU 36 ~ 41까지 있어요.']))
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'UGG D&amp;KSHEEPSKIN® · 디케이 어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>D&amp;K SHEEPSKIN®</b>이')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
os.makedirs(G.OUT,exist_ok=True); open(G.OUT+'/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<li>천연 가죽 특성상 제품마다 색감과 결에 약간의 차이가 있을 수 있어요.</li>','<li>트위드 원단 특성상 제품마다 짜임과 색감에 약간의 차이가 있을 수 있어요.</li>')
F=run_big(P,html_path=G.OUT+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
