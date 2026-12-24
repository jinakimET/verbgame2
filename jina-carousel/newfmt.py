# 새 양식 공통 모듈: 표지(글라스) + 지문 책 쪽 2~3장(크림 박스) + 단어 카드(글라스)
import sys,os; sys.path.insert(0,'.')
from engine import *
import engine
from PIL import Image, ImageDraw, ImageFont
SERIF='/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc'; SERIFB='/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'
_sf={}
def SF(sz,b=False):
    k=(sz,b)
    if k not in _sf: _sf[k]=ImageFont.truetype(SERIFB if b else SERIF,sz,index=1)
    return _sf[k]
CREAM='#F6F1E6'; INK='#2A2623'; GREY='#8C847A'
BX0,BX1,BY0,BY1=M,W-M,150,1320; PADX=72; BW=BX1-BX0-2*PADX
def parse(t):
    paras=[]
    for p in t.split('\n'):
        hl=[]; out=''; on=False
        for ch in p:
            if ch=='⟦': on=True; continue
            if ch=='⟧': on=False; continue
            out+=ch; hl.append(on)
        paras.append((out,hl))
    return paras
def layout(para,hl,f,w):
    units=engine._units(para); pos=0; U=[]
    for u in units: U.append((u,hl[pos] if pos<len(hl) else False)); pos+=len(u)
    lines=[]; cur=[]
    def width(c): return tl(''.join(x for x,_ in c).rstrip(),f)
    for u,h in U:
        if u==' ':
            if cur and cur[-1][0]!=' ': cur.append((u,h))
            continue
        if width(cur+[(u,h)])<=w: cur.append((u,h)); continue
        while cur and cur[-1][0]==' ': cur.pop()
        if cur: lines.append(cur)
        cur=[(u,h)]
    while cur and cur[-1][0]==' ': cur.pop()
    if cur: lines.append(cur)
    return lines
def page_height(paras,sz):
    f=SF(sz); lh=int(sz*1.85); h=0
    for i,(p,hl) in enumerate(paras):
        h+=len(layout(p,hl,f,BW))*lh
        if i<len(paras)-1: h+=int(sz*0.6)
    return h
def make(th,NO,TOPIC,OUT,cover,words,PAGES,HL,CHIP='수능 빈출 배경지식'):
    """words: 단어 슬라이드(블록 리스트)들의 리스트"""
    os.makedirs(OUT,exist_ok=True)
    import re as _re; _m=_re.match(r'(no|bonus)(\d+)_glass$',os.path.basename(OUT.rstrip('/'))); P=((_m.group(2) if _m.group(1)=='no' else 'b'+_m.group(2))+'_') if _m else ''
    n=len(PAGES)
    render(th,[cover]+words,OUT+'/_t',CHIP,label=f'영어지문 세계관 {NO}')
    def chrome(im,idx):
        d=ImageDraw.Draw(im); d.text((M,72),f'영어지문 세계관 {NO}',font=F(30),fill=th.acc)
        fo=F(26); tw=tl(CHIP,fo); glass(im,(W-M-tw-40,62,W-M,114),a=18,r=26,edge=140); ctext(ImageDraw.Draw(im),(W-M-tw-40,62,W-M,114),CHIP,fo,th.wh)
        d=ImageDraw.Draw(im); d.text((M,H-92),'@jina.ssam_english',font=F(26,False),fill=th.soft)
        t='스와이프'; f2=F(28); d.text((W-M-70-tl(t,f2),H-94),t,font=f2,fill=th.wh)
        d.ellipse((W-M-52,H-100,W-M,H-48),fill=th.acc); ctext(d,(W-M-52,H-100,W-M,H-48),'→',F(32),th.acc_txt)
    AVAIL=BY1-BY0-150-175
    SZ=None
    for sz in range(44,31,-1):
        if all(page_height(parse(t),sz)<=AVAIL for t,_ in PAGES): SZ=sz; break
    assert SZ,'지문이 한 쪽에 들어가지 않음: 글을 줄이거나 쪽을 나눠야 함'
    print(NO,'body size',SZ,[page_height(parse(t),SZ) for t,_ in PAGES],AVAIL)
    for idx,(txt,foot) in enumerate(PAGES,1):
        paras=parse(txt)
        im=bg(th,idx+1); chrome(im,idx+1); d=ImageDraw.Draw(im)
        d.rounded_rectangle((BX0,BY0,BX1,BY1),22,fill=getattr(th,'paper',CREAM))
        fh=SF(26); head=f'영어지문 세계관 · {TOPIC}'; d.text((BX0+(BX1-BX0-tl(head,fh))/2,BY0+40),head,font=fh,fill=GREY)
        d.line((BX0+PADX,BY0+100,BX1-PADX,BY0+100),fill='#D9D1C2',width=2)
        sz=SZ; f=SF(sz); lh=int(sz*1.85); bb=d.textbbox((0,0),'가',font=f); gt,gb=bb[1],bb[3]; pad=int(sz*0.12)
        y=BY0+150
        for i,(p,hl) in enumerate(paras):
            lines=layout(p,hl,f,BW)
            for li,ln in enumerate(lines):
                last=li==len(lines)-1
                txt_=''.join(x for x,_ in ln); extra=BW-tl(txt_,f)
                sp=[k for k,(x,_) in enumerate(ln) if x==' ']
                gaps=sp if sp else list(range(len(ln)-1))
                add=(extra/len(gaps)) if (gaps and not last and 0<extra<=0.9*sz) else 0
                xs=[]; x=BX0+PADX
                for k,(u,h) in enumerate(ln):
                    xs.append(x); x+=tl(u,f)+(add if k in gaps else 0)
                ends=[xs[k]+tl(ln[k][0],f) for k in range(len(ln))]
                k=0
                while k<len(ln):
                    if ln[k][1] and ln[k][0]!=' ':
                        j=k
                        while j+1<len(ln) and ln[j+1][1]: j+=1
                        while ln[j][0]==' ': j-=1
                        d.rounded_rectangle((xs[k]-4,y+gt-pad,ends[j]+4,y+gb+pad),6,fill=HL); k=j+1
                    else: k+=1
                for k,(u,h) in enumerate(ln):
                    if u!=' ': d.text((xs[k],y),u,font=f,fill=getattr(th,'ink',INK))
                y+=lh
            if i<len(paras)-1: y+=int(sz*0.6)
        if foot:
            ff=SF(23); fl=wrap(foot,ff,BW)
            for k,l in enumerate(fl): d.text((BX0+PADX,BY1-118+k*32-(len(fl)-1)*32),l,font=ff,fill=GREY)
        pn=f'{idx} / {n}'; fp=SF(26); d.text((BX0+(BX1-BX0-tl(pn,fp))/2,BY1-62),pn,font=fp,fill=GREY)
        im.save(f'{OUT}/{P}att_{idx+1}.png')
    os.replace(f'{OUT}/_t_1.png',f'{OUT}/{P}att_1.png')
    for k in range(len(words)): os.replace(f'{OUT}/_t_{k+2}.png',f'{OUT}/{P}att_{n+2+k}.png')
