import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
I='/home/claude/w2145/img/'; G.OUT='/home/claude/w2145/out'; CODE='AS2145'
P=dict(code=CODE,en='ALDEN',title=['가죽 클로그 뮬','어그 클로그 슬리퍼','실내외 겸용'],
 mat=['소가죽 갑피 · 패브릭 안감','고무 밑창 · 쿠션 인솔'],chips=['여성 EU 35 – 42','2가지 컬러'],
 tag_eb='LEATHER · CLOG MULE',tag_h=['쏙 신고 나가는','미니멀 가죽 클로그'],
 tag_p=['군더더기 없는 라운드 토에 매트한 소가죽.','뒤가 트인 뮬이라 신고 벗기 편해요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · COW LEATHER',h='매트한 소가죽 갑피',p=['겉은 부드러운 <b>소가죽</b>.','은은한 결이 살아 있는 매트한 질감이에요.'],
   cards=[('클로그 뮬','뒤가 트여<br>쏙 신어요'),('라운드 토','발가락이<br>편한 앞코'),('UGG 라벨','옆면<br>로고 탭')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · CUSHION INSOLE',h='폭신한 쿠션 인솔',p=['발바닥이 닿는 곳은 <b>쿠션 인솔</b>.','오래 걸어도 편안하게 받쳐줘요.'],photos=[I+'d_insole.jpg',I+'d_inside.jpg']),
  dict(pill='MATERIAL 03 · RUBBER SOLE',h='튼튼한 고무 밑창',p=['바닥은 <b>고무 밑창</b>이라','실내외 모두 편하게 신어요.'],photos=[I+'d_c3.jpg'])],
 logo_where='옆면 UGG<br>로고 탭',
 dark_h='매일 신는<br><em>가죽</em> 클로그',dark_p=['겉은 <b>소가죽</b>, 바닥은 <b>고무 밑창</b>.','집 앞부터 출근길까지 가볍게.'],
 points=[('클로그 뮬','신고 벗기 편하게.'),('소가죽','매트하고 부드러운 질감.'),('쿠션 인솔','오래 걸어도 편안하게.'),('2가지 컬러','샌드 · 체스트넛.')],
 colors=[('샌드','SAND',I+'d_sand.jpg'),('체스트넛','CHESTNUT',I+'d_chestnut.jpg')],
 details=[[I+'d_top.jpg'],[I+'d_back.jpg',I+'d_stop.jpg'],[I+'d_box.jpg']],
 info=[('브랜드','AUSTRALIAN SHEPHERD® UGG<br>(에버어그)'),('모델','Alden (알든)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽'),('안감','패브릭'),('밑창','고무'),('색상','샌드 / 체스트넛'),('사이즈','여성 EU 35 ~ 42')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(35,43)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','뒤가 트인 뮬이라 발 길이 기준으로 고르시면 돼요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','샌드 EU 35 ~ 42 · 체스트넛 EU 35 ~ 41까지 있어요.']))
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'AUSTRALIAN SHEPHERD® UGG · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>AUSTRALIAN SHEPHERD®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
os.makedirs('/home/claude/w2145',exist_ok=True); open('/home/claude/w2145/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>가죽 특성상 신을수록 발에 맞게 자연스러운 주름이 생길 수 있어요.</li>')
F=run_big(P,html_path='/home/claude/w2145/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
