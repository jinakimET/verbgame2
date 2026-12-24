import sys,os,shutil; sys.path.insert(0,'.'); sys.path.insert(0,'ep')
from newfmt import *
import eps_d,chips
EPS=eps_d.EPS
chips.audit('.')
only=[int(x) for x in sys.argv[1:]] or None
for e in EPS:
    if only and e['no'] not in only: continue
    e['theme']=chips.theme(chips.MAP[e['no']]); e['theme']['soft']=e['theme']['soft']
    th=Theme(base=e['theme']['base'],blobs=e['theme']['blobs'],acc=e['theme']['acc'],acc_txt=e['theme']['acc_txt'],soft=e['theme']['soft'],dim=0.5)
    if 'paper' in e['theme']: th.paper=e['theme']['paper']; th.ink=e['theme']['ink']
    NO=f"No.{e['no']}"
    cover=[Card([Pill(f"{NO} · {e['area']}"),Gap(20),Head(e['head'],size=100),Gap(10),
      Text(e['sub'],46,bold=True,lh=1.45),Gap(24),Stamp(e['stamp'],34 if len(e['stamp'])>16 else 38),Gap(16),
      Text('오늘 읽을 개념\n'+e['concept'],34,th.soft,lh=1.45)],pad=64)]
    # 단어 카드 제목용 문구
    yr=e['stamp'].replace(' 연결','')
    wslides=[]
    for i,ws in enumerate(e['words']):
        wslides.append([Pill(f'기출 단어 · {yr}'),Head([[('핵심 ',False),('단어 '+str(i+1)+'/2',True)]]),*[Word(a,b,c) for a,b,c in ws]])
    out=f"out/no{e['no']}_glass"
    make(th,NO,e['topic'],out,cover,wslides,e['pages'],HL=e['theme']['hl'])
    # 파일명: 편번호-약자_종류_쪽번호
    d=f"final/{e['no']}-{e['ab']}"; os.makedirs(d,exist_ok=True)
    n=len(e['pages'])
    names={1:'gl'}
    for k in range(2,n+2): names[k]='tx'
    for k in range(n+2,n+2+len(wslides)): names[k]='gl'
    for k in sorted(names):
        shutil.copy(f"{out}/{e['no']}_att_{k}.png",f"{d}/{e['no']}-{e['ab']}_{names[k]}_{k:02d}.png")
