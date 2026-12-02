# 12/03 DK 장갑 상세 (DS001 Seamed Glove · DS003 Mitten Glove) — 사진: DK 사이트 대표사진 1장(체스트넛)
import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
D='/home/claude/ozwear-detail/tools/detail_std'
def P_for(CODE):
    I=f'/home/claude/w{CODE}/img/'
    if CODE=='DS001':
        en='SEAMED GLOVE'; title=['스웨이드 퍼 커프 장갑','어그 다섯손가락 장갑','겨울 방한 장갑']; sizes='S · M · L · XL'; shape='다섯 손가락'; model='Seamed Glove (심드 글러브)'
    else:
        en='MITTEN GLOVE'; title=['스웨이드 퍼 커프 벙어리장갑','어그 미튼 장갑','겨울 방한 벙어리장갑']; sizes='S · M'; shape='벙어리(미튼)'; model='Mitten Glove (미튼 글러브)'
    return dict(code=CODE,en=en,title=title,
     mat=['스웨이드 갑피 · 스티치 디테일','손목을 감싸는 보송한 퍼 커프'],chips=[f'여성 {sizes}','체스트넛'],
     tag_eb='SUEDE · FUR CUFF · '+('5 FINGER' if CODE=='DS001' else 'MITTEN'),tag_h=['손목까지 포근한',('퍼 커프 장갑' if CODE=='DS001' else '퍼 커프 벙어리장갑')],
     tag_p=['부드러운 스웨이드 갑피에','손목을 감싸는 퍼 커프를 더했어요.'],
     hero=I+'d_pair.jpg',
     materials=[dict(pill='MATERIAL 01 · SUEDE',h='부드러운 스웨이드 갑피',p=['겉은 결이 고운 <b>스웨이드</b>.','바깥으로 보이는 <b>스티치</b>가 포인트예요.'],
        cards=[('스웨이드','부드러운<br>갑피'),('퍼 커프','손목까지<br>포근하게'),('로고 라벨','커프 위<br>UGG 라벨')],photos=[I+'d_left.jpg']),
      dict(pill='MATERIAL 02 · FUR CUFF',h='손목을 감싸는 퍼 커프',p=['손목 둘레를 <b>보송한 퍼 커프</b>가','감싸 찬바람을 막아 줘요.'],photos=[I+'d_cuff.jpg']),
      dict(pill='SHAPE · '+('5 FINGER' if CODE=='DS001' else 'MITTEN'),h=shape+' 장갑',p=[('손가락이 나뉜 <b>다섯 손가락</b> 장갑이에요.' if CODE=='DS001' else '네 손가락이 함께 들어가는 <b>벙어리장갑</b>이에요.'),'엄지는 따로 들어가요.'],photos=[I+'d_right.jpg'])],
     logo_where='커프 위<br>UGG 로고 라벨',
     dark_h='겨울 외출엔<br><em>퍼 커프</em> 장갑',dark_p=['겉은 <b>스웨이드</b>, 손목은 <b>퍼 커프</b>.','코트·패딩 어디에나 잘 어울려요.'],
     points=[('스웨이드','부드러운 갑피.'),('퍼 커프','손목까지 포근.'),('UGG 라벨','커프 위 로고.'),('체스트넛','기본 컬러.')],
     colors=[('체스트넛','CHESTNUT',I+'d_pair.jpg')],
     details=[[I+'d_left.jpg',I+'d_right.jpg']],
     info=[('브랜드','UGG D&amp;KSHEEPSKIN®<br>(디케이 어그)'),('모델',model),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','스웨이드'),('커프','퍼 커프'),('색상','체스트넛'),('사이즈','여성 '+sizes)],
     size=dict(opts=['x'],note=['x']), sz=None), sizes
for CODE in sys.argv[1:]:
    W=f'/home/claude/w{CODE}'; G.OUT=W+'/out'
    P,sizes=P_for(CODE)
    h=G.build(P)
    h=h.replace('OZWEAR® UGG · '+CODE,'UGG D&amp;KSHEEPSKIN® · 디케이 어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>D&amp;K SHEEPSKIN®</b>이')
    chk=[f'사이즈는 <b>{sizes}</b> 중에서 골라 주세요. 여성 손 기준이에요.','공급사에서 cm 표기를 주지 않아 평소 끼는 장갑 사이즈를 참고해 주세요.','사이 사이즈라면 손이 두꺼운 분은 <b>큰 쪽</b>을 추천드려요.']
    SZ=('<div class="sec white"><div class="eb">SIZE GUIDE</div><h2>사이즈 안내</h2>'+''.join(f'<div class="chk"><i>✓</i><span>{c}</span></div>' for c in chk)
        +'<div class="pin">📌 스웨이드는 끼다 보면 손에 맞게 조금 길들어요.<br>색상은 체스트넛 한 가지예요.</div></div>')
    k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+SZ+'</body></html>'
    os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
    B.BOT_HTML=B.BOT_HTML.replace('<li>천연 가죽 특성상 제품마다 색감과 결에 약간의 차이가 있을 수 있어요.</li>','<li>스웨이드·퍼 특성상 제품마다 색감과 털 결에 약간의 차이가 있을 수 있어요.</li>')
    F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
    od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND')
    F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
    F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
    print('ND',F1.size,'HJ',F2.size)
    GG=G
    R='/home/claude/ozwear-detail/r1202ev/'+CODE; os.makedirs(R,exist_ok=True)
    print(len(GG.split(F,R+'/cp')),len(GG.split(F1,R+'/nd')),len(GG.split(F2,R+'/hj')))
