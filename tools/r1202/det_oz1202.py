# 12/02 12시 오즈웨어 OZB071·OZB072·OZB074 버킷백 + CS030 래빗퍼 에비에이터 상세 3종 (gen_ozw 형식)
import sys,os,subprocess; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
I='/home/claude/woz/img/'; D='/home/claude/ozwear-detail/tools/detail_std'; R='/home/claude/ozwear-detail/r1202ev/'
BOT0=B.BOT_HTML
def bagP(code,en,title,colors,dim,mat_line,info_mat,size_txt,suede=True):
    c0=colors[0][2]
    mats=[dict(pill='MATERIAL 01 · SHEARLING',h='포근한 양털 트리밍',p=['입구와 옆선을 <b>양털(시어링)</b>로 감싸','겨울에 잘 어울리는 포근한 무드예요.'],
            cards=[('양털 트리밍','입구·옆선<br>시어링'),('퀼팅','다이아몬드<br>퀼팅 바디'),('골드 UGG','드로스트링<br>로고 장식')],photos=[I+f'{code}_x_logo_{colors[0][3]}.jpg',I+f'{code}_x_logo_{colors[-1][3]}.jpg'] if len(colors)>1 else [I+f'{code}_x_logo_{colors[0][3]}.jpg',I+f'{code}_x_pouch_{colors[0][3]}.jpg']),
          dict(pill='MATERIAL 02 · 3-WAY',h='3가지 방법으로 들어요',p=['<b>체인 숄더</b> · <b>크로스(긴 스트랩)</b> · <b>핸드</b>.','상황에 맞게 바꿔 들 수 있어요.'],photos=[I+f'{code}_x_top_{colors[0][3]}.jpg']),
          dict(pill='MATERIAL 03 · DRAWSTRING',h='골드 체인 드로스트링',p=['입구를 <b>골드 체인 드로스트링</b>으로','조여 닫는 버킷 스타일이에요.'],photos=[c0])]
    return dict(code=code,en=en,title=title,mat=mat_line,chips=[dim,f'{len(colors)}가지 컬러' if len(colors)>1 else colors[0][0]],
      tag_eb='SHEARLING · QUILTED BUCKET BAG',tag_h=['양털 트리밍','퀼팅 버킷백'],tag_p=['퀼팅 바디에 양털 트리밍,','골드 UGG 로고 체인이 포인트예요.'],
      hero=c0,materials=mats,logo_where='드로스트링<br>골드 UGG 로고',
      dark_h='겨울 코디의<br><em>양털</em> 버킷백',dark_p=['<b>양털 트리밍</b>과 <b>퀼팅</b>.','코트·패딩 어디에나 잘 어울려요.'],
      points=[('양털 트리밍','포근한 겨울 무드.'),('퀼팅 바디','다이아몬드 퀼팅.'),('3-WAY','숄더 · 크로스 · 핸드.'),('골드 UGG','로고 체인 포인트.')],
      colors=[(k,e,img) for k,e,img,_ in colors],details=[[x] for _,_,x,_ in colors[1:]] or None,
      info=[('브랜드','OZWEAR® UGG (오즈웨어)'),('모델',en.title()),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('소재',info_mat),('색상',' / '.join(k for k,_,_,_ in colors)),('크기',size_txt)],
      size=dict(opts=['x'],note=['x']),suede=suede,size_txt=size_txt)
def build_one(P,szlist,notes,care):
    code=P['code']; W='/home/claude/w'+code; G.OUT=W+'/out'; os.makedirs(W,exist_ok=True)
    h=G.build(P)
    SZ=('<div class="sec white"><div class="eb">SIZE GUIDE</div><h2>크기 안내</h2>'+''.join(f'<div class="chk"><i>✓</i><span>{c}</span></div>' for c in notes)
        +'<h3 class="szh">'+('제품 크기 (공급사 표기)' if szlist[0][0]!='옵션' else '사이즈')+'</h3><table class="vt">'+''.join(f'<tr><th>{a}</th><th>{b}</th></tr>' if i==0 else f'<tr><td>{a}</td><td class="r">{b}</td></tr>' for i,(a,b) in enumerate(szlist))+'</table></div>')
    k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+SZ+'</body></html>'
    open(W+'/full.html','w').write(h)
    bh=BOT0.replace('착용을 피해주세요','사용을 피해주세요')
    for a,b in care: bh=bh.replace(a,b)
    B.BOT_HTML=bh
    F=run_big(P,html_path=W+'/full.html'); od=G.OUT+'/'+code
    parts=G.render(h,860,od+'/ND')
    G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
    G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
    os.makedirs(R+code,exist_ok=True)
    for src,pre in [(od+'/FULLBIG.jpg','cp'),(od+'/ND_FULL.jpg','nd'),(od+'/HJ_FULL.jpg','hj')]:
        print(subprocess.run(['python3','/home/claude/ozwear-detail/tools/r1202/slice.py',src,R+code,pre],capture_output=True,text=True).stdout.strip())
SUEDE=[]
LEATHER=[('<div class="t">결 따라 브러싱</div><div class="d">스웨이드 전용 브러시로<br>한 방향으로 쓸어요.</div>','<div class="t">마른 천으로 닦기</div><div class="d">가죽 표면은 부드러운<br>마른 천으로 닦아요.</div>')]
only=sys.argv[1:]
if not only or 'OZB071' in only:
  P=bagP('OZB071','SHEARLING QUILTED MINI BUCKET BAG',['양털 퀼팅 미니 버킷백','3-WAY 체인 숄더 · 크로스','겨울 미니백'],
    [('체스트넛','CHESTNUT',I+'OZB071_d_chestnut.jpg','chestnut'),('초콜릿','CHOCOLATE',I+'OZB071_d_chocolate.jpg','chocolate')],'25×12×22cm',
    ['양털(쉽스킨) 트리밍','스웨이드 퀼팅 바디'],'겉: 쉽스킨(양털)·가죽·스웨이드 / 안감: 폴리에스터','가로 25 × 폭 12 × 높이 22cm (업체 표기)')
  build_one(P,[('구분','크기'),('가로','25cm'),('폭','12cm'),('높이','22cm'),('구성','가방 + 체인 숄더 + 긴 크로스 스트랩')],
    ['<b>미니 사이즈</b> 버킷백이에요.','휴대폰·지갑·파우치가 들어가는 크기예요.','체인 숄더 · 긴 스트랩(크로스) · 핸드 3-WAY.'],SUEDE)
if not only or 'OZB072' in only:
  P=bagP('OZB072','SHEARLING QUILTED BUCKET BAG',['양털 퀼팅 버킷백','3-WAY 체인 숄더 · 크로스','겨울 데일리백'],
    [('체스트넛','CHESTNUT',I+'OZB072_d_chestnut.jpg','chestnut'),('초콜릿','CHOCOLATE',I+'OZB072_d_chocolate.jpg','chocolate')],'32×30×16cm',
    ['양털(쉽스킨) 트리밍','스웨이드 퀼팅 바디'],'겉: 쉽스킨(양털)·가죽·스웨이드 / 안감: 폴리에스터','가로 32 × 높이 30 × 폭 16cm (업체 표기)')
  build_one(P,[('구분','크기'),('가로','32cm'),('높이','30cm'),('폭','16cm'),('구성','가방 + 체인 숄더 + 양털 파우치')],
    ['<b>데일리 사이즈</b> 버킷백이에요.','양털 미니 파우치가 함께 보여요(공급사 사진 기준).','체인 숄더 · 크로스 · 핸드 3-WAY.'],SUEDE)
if not only or 'OZB074' in only:
  P=bagP('OZB074','SHEARLING QUILTED GRAINED BUCKET BAG',['양털 퀼팅 그레인 레더 버킷백','3-WAY 체인 숄더 · 크로스','블랙 겨울백'],
    [('블랙','BLACK',I+'OZB074_d_black.jpg','black')],'32×30×16cm',
    ['양털(쉽스킨) 트리밍','그레인 레더 퀼팅 바디'],'겉: 쉽스킨(양털)·그레인 가죽 / 안감: 폴리에스터','가로 32 × 높이 30 × 폭 16cm (업체 표기)',suede=False)
  build_one(P,[('구분','크기'),('가로','32cm'),('높이','30cm'),('폭','16cm'),('구성','가방 + 체인 숄더 + 양털 파우치')],
    ['<b>데일리 사이즈</b> 버킷백이에요.','오돌토돌한 <b>그레인 레더</b> 퀼팅이에요.','체인 숄더 · 크로스 · 핸드 3-WAY.'],LEATHER)
if not only or 'CS030' in only:
  P=dict(code='CS030',en='VINTAGE RODEO AVIATOR HAT',title=['빈티지 가죽 래빗퍼','에비에이터 트래퍼햇','귀달이 방한모자'],
   mat=['양가죽(램스킨) 겉감','래빗 퍼 안감·귀덮개'],chips=['S/M · L/XL','브라운'],
   tag_eb='LAMBSKIN · RABBIT FUR',tag_h=['빈티지 가죽','에비에이터 햇'],tag_p=['빈티지한 브라운 가죽에','풍성한 래빗 퍼 귀덮개.'],
   hero=I+'CS030_d_front.jpg',
   materials=[dict(pill='MATERIAL 01 · LAMBSKIN',h='빈티지 양가죽 겉감',p=['겉감은 부드러운 <b>양가죽(램스킨)</b>,','빈티지한 브라운 컬러예요.'],
      cards=[('양가죽','부드러운<br>램스킨'),('래빗 퍼','풍성한<br>귀덮개'),('똑딱 단추','귀덮개<br>고정')],photos=[I+'CS030_d_leather.jpg',I+'CS030_d_btn.jpg']),
     dict(pill='MATERIAL 02 · RABBIT FUR',h='풍성한 래빗 퍼',p=['이마·귀덮개 안쪽까지 <b>래빗 퍼</b>.','찬바람을 막아줘요.'],photos=[I+'CS030_d_side.jpg',I+'CS030_d_top.jpg']),
     dict(pill='MATERIAL 03 · STYLE',h='올려도, 내려도',p=['귀덮개를 <b>내리면 방한</b>,','올려서 <b>단추로 고정</b>할 수 있어요.'],photos=[I+'CS030_d_life1.jpg'])],
   logo_where='호주 브랜드<br>OZWEAR 정품',
   dark_h='한겨울의<br><em>래빗 퍼</em> 트래퍼햇',dark_p=['<b>양가죽</b>에 <b>래빗 퍼</b>.','스키·여행·출퇴근 방한용.'],
   points=[('양가죽','빈티지 브라운.'),('래빗 퍼','풍성하고 따뜻.'),('귀덮개','내리고 올리고.'),('2가지 사이즈','S/M · L/XL.')],
   colors=[('브라운','BROWN',I+'CS030_d_front.jpg')],details=[[I+'CS030_d_life2.jpg'],[I+'CS030_d_life3.jpg']],
   info=[('브랜드','OZWEAR® UGG (오즈웨어)'),('모델','Vintage Rodeo Leather Rabbit Fur Aviator Hat'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('소재','겉: 양가죽(램스킨) / 퍼: 래빗 퍼(토끼털)'),('색상','브라운'),('사이즈','S/M / L/XL')],
   size=dict(opts=['x'],note=['x']))
  build_one(P,[('옵션','추천'),('S/M','작은~보통 머리둘레'),('L/XL','큰 머리둘레 · 넉넉하게')],
    ['평소 쓰는 모자 사이즈 기준으로 골라 주세요.','머리둘레가 작거나 보통이면 <b>S/M</b>, 큰 편이면 <b>L/XL</b>.','📌 공급사에서 cm 둘레 표기를 주지 않아 대략적인 추천이에요.'],
    LEATHER+[('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>천연 래빗 퍼 특성상 초기에 털 빠짐이 있을 수 있어요.</li>')])
