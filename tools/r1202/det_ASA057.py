import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wASA057'; I=W+'/img/'; G.OUT=W+'/out'; CODE='ASA057'
P=dict(code=CODE,en='LAVA HAT',title=['뽀글이 버킷햇','물결 트리밍 포인트','겨울 벙거지'],
 mat=['폴리에스터 뽀글이(플리스) 겉감','안감 · 챙 끝 트리밍'],chips=['S-M · L-XL','3가지 컬러'],
 tag_eb='FLEECE · BUCKET HAT',tag_h=['폭신하게 감싸는','뽀글이 버킷햇'],
 tag_p=['몽글몽글한 뽀글이 겉감에','챙 끝 물결 트리밍이 포인트예요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · FLEECE',h='몽글몽글 뽀글이 겉감',p=['겉은 <b>폴리에스터 뽀글이</b>.','가볍고 따뜻해요.'],
   cards=[('버킷햇','얼굴을<br>감싸는 챙'),('물결 트리밍','챙 끝<br>포인트'),('UGG 라벨','옆면<br>가죽 라벨')],photos=[I+'d_chestnut.jpg',I+'d_trim.jpg']),
  dict(pill='MATERIAL 02 · LINING',h='부드러운 안감',p=['안쪽은 <b>매끈한 안감</b>이라','머리카락이 덜 엉켜요.'],photos=[I+'d_inside.jpg',I+'d_life_in.jpg']),
  dict(pill='MATERIAL 03 · LABEL',h='옆면 가죽 라벨',p=['옆면에 작은 <b>UGG 라벨</b>.','과하지 않은 포인트예요.'],photos=[I+'d_tag.jpg'])],
 logo_where='옆면<br>UGG 라벨',
 dark_h='겨울 코디의<br><em>뽀글이</em> 버킷햇',dark_p=['겉은 <b>뽀글이</b>, 챙 끝은 <b>물결 트리밍</b>.','어떤 아우터에도 잘 어울려요.'],
 points=[('뽀글이','폭신하고 따뜻해요.'),('물결 트리밍','챙 끝 포인트.'),('2가지 사이즈','S-M · L-XL.'),('3가지 컬러','체스트넛 · 크림 · 블랙.')],
 colors=[('체스트넛','CHESTNUT',I+'d_chestnut.jpg'),('크림','CREAM',I+'d_cream.jpg'),('블랙','BLACK',I+'d_black.jpg')],
 details=[[I+'d_inside2.jpg'],[I+'d_box.jpg']],
 info=[('브랜드','AUSTRALIAN SHEPHERD® UGG<br>(에버어그)'),('모델','Lava Hat (라바 햇)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('소재','폴리에스터'),('색상','체스트넛 / 크림 / 블랙'),('사이즈','S-M / L-XL')],
 size=dict(opts=['x'],note=['x']), sz=None)
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'AUSTRALIAN SHEPHERD® UGG · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>AUSTRALIAN SHEPHERD®</b>가')
SZ=('<div class="sec white"><div class="eb">SIZE GUIDE</div><h2>사이즈 안내</h2>'
 +''.join(f'<div class="chk"><i>✓</i><span>{c}</span></div>' for c in ['평소 쓰는 모자 사이즈 기준으로 골라 주세요.','머리둘레가 작거나 보통이면 <b>S-M</b>, 큰 편이면 <b>L-XL</b>.','뽀글이 원단이라 살짝 늘어나요.'])
 +'<h3 class="szh">모자 사이즈</h3><table class="vt"><tr><th>옵션</th><th>추천</th></tr><tr><td>S-M</td><td class="r">작은~보통 머리둘레</td></tr><tr><td>L-XL</td><td class="r">큰 머리둘레 · 넉넉하게</td></tr></table>'
 +'<div class="pin">📌 공급사에서 cm 둘레 표기를 주지 않아 대략적인 추천이에요.<br>사이즈가 애매하면 <b>L-XL</b>을 추천드려요.</div></div>')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+SZ+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>뽀글이 원단 특성상 마찰이 많으면 보풀이 생길 수 있어요.</li>')
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
