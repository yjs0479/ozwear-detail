# 소품 상세 공통 (det_ASZ060 방식)
import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
def make(CODE,P,size_lines,pin,care=None):
    W='/home/claude/w'+CODE; G.OUT=W+'/out'
    h=G.build(P)
    h=h.replace('OZWEAR® UGG · '+CODE,'AUSTRALIAN SHEPHERD® UGG · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>AUSTRALIAN SHEPHERD®</b>가')
    SZ=('<div class="sec white"><div class="eb">SIZE GUIDE</div><h2>크기 안내</h2>'+''.join(f'<div class="chk"><i>✓</i><span>{c}</span></div>' for c in size_lines)+f'<div class="pin">📌 {pin}</div></div>')
    k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+SZ+'</body></html>'
    os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
    if care: B.BOT_HTML=B.BOT_HTML.replace('<div class="t">결 따라 브러싱</div><div class="d">스웨이드 전용 브러시로<br>한 방향으로 쓸어요.</div>',care)
    F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
    od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
    F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
    F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
    print('ND',F1.size,'HJ',F2.size)
