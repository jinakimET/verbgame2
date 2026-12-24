import sys; sys.path.insert(0,'.'); sys.path.insert(0,'ep')
from newfmt import *
import eps_d
AVAIL=BY1-BY0-150-175
for e in [x for x in eps_d.EPS if x["no"]>=41]:
    SZ=None
    for sz in range(44,31,-1):
        if all(page_height(parse(t),sz)<=AVAIL for t,_ in e['pages']): SZ=sz;break
    print(e['no'],e['ab'],'SZ',SZ if SZ else 'OVERFLOW')
    if not SZ: continue
    f=SF(SZ)
    for pi,(t,foot) in enumerate(e['pages'],1):
        for p,hl in parse(t):
            ls=layout(p,hl,f,BW)
            last=''.join(x for x,_ in ls[-1]).strip()
            if len(last)<=3: print('  widow p',pi,repr(last),'| line before:',''.join(x for x,_ in ls[-2]).strip()[-12:])
        ff=SF(23); fl=wrap(foot,ff,BW)
        if len(fl)>2 or (len(fl)==2 and len(fl[-1])<=4): print('  foot p',pi,len(fl),repr(fl[-1]))
