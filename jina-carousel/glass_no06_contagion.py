# No.6 감정 전염 — 새 양식: 표지 + 지문형 책 쪽 3장 + 단어 2장
import sys,re,shutil,os; sys.path.insert(0,'.')
from engine import *
import engine
from PIL import Image, ImageDraw, ImageFont
# 컬러칩 24 (Color Hunt 슬레이트 블루 #27374D #526D82 #9DB2BF #DDE6ED) 파랑 계열
th=Theme(base='#0E151D',blobs=['#526D82','#9DB2BF','#27374D'],acc='#9DB2BF',acc_txt='#0E151D',soft='#DDE6ED',dim=0.5)
NO='No.6'; CHIP='수능 빈출 배경지식'
OUT='output/no06_glass'
SERIF='/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc'; SERIFB='/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'
_sf={}
def SF(sz,b=False):
    k=(sz,b)
    if k not in _sf: _sf[k]=ImageFont.truetype(SERIFB if b else SERIF,sz,index=1)
    return _sf[k]
CREAM='#F6F1E6'; INK='#2A2623'; GREY='#8C847A'; HL='#BFD6EA'
# ---------------- 표지 + 단어 (기존 글라스 양식)
cover=[Card([Pill(f'{NO} · 심리'),
  Gap(20),Head(['감정은',[('어떻게',True),(' 옮겨 갈까?',False)]],size=108),Gap(10),
  Text('웃음도 불안도\n옮는 이유',46,bold=True,lh=1.45),
  Gap(24),Stamp('2025 수능 37번 · 22번 연결',36),Gap(16),
  Text('오늘 읽을 개념\n감정 전염 (emotional contagion)',34,th.soft,lh=1.45)],pad=64)]
wA=[Pill('기출 단어 · 2025 수능 37번'),Head([[('새 떼의 ',False),('감정 전염',True)]]),
  Word('startle','놀라게 하다','A sudden sound can startle the birds.'),
  Word('infected','전염된, 감염된','One frightened bird makes the others infected with fear.'),
  Word('fearful','두려워하는','A fearful bird may warn its flockmates.'),
  Word('flockmate','같은 무리의 동료','Each flockmate watches the others.'),
  Word('nervous','불안한','Nervous birds take off together.')]
wB=[Pill('기출 단어 · 2025 수능 22번'),Head([[('감정 이해와 ',False),('협력',True)]]),
  Word('accurately','정확하게','We read other people\'s feelings accurately.'),
  Word('cooperate','협력하다','Groups cooperate when they understand each other.'),
  Word('perspective','관점','Try to see the other person\'s perspective.'),
  Word('conflict','갈등','Misreading feelings can cause conflict.')]
render(th,[cover,wA,wB],OUT+'/_t','수능 빈출 배경지식',label=f'영어지문 세계관 {NO}')
# ---------------- 지문 3쪽
PAGES=[
 ("우리는 누군가 웃는 모습을 보면 어느새 따라 웃고, 불안해하는 사람 곁에 있으면 마음이 불편해진다. 심리학에서는 이처럼 감정이 한 사람에게서 다른 사람에게로 옮겨 가는 현상을 감정 전염(emotional contagion)이라고 부른다.\n"
  "⟦1993년 엘레인 햇필드와 존 카치오포, 리처드 랩슨은 감정 전염을, 다른 사람의 표정, 목소리, 자세, 움직임을 자동으로 따라 하고 맞추다가 결국 감정까지 비슷해지는 경향⟧이라고 설명했다.\n"
  "여기서 눈여겨볼 말은 ‘자동으로’이다. 상대의 마음을 헤아리려고 애쓰지 않아도, 표정과 몸짓을 따라 하는 사이에 감정은 저절로 옮겨 간다.",
  "출처: E. Hatfield, J. T. Cacioppo, R. L. Rapson, Current Directions in Psychological Science 2(3), 1993"),
 ("그렇다면 직접 얼굴을 보지 않아도 감정은 옮겨 갈까? 2014년 연구진은 페이스북 이용자 689,003명을 대상으로 이를 실험했다. 연구진은 이용자가 뉴스피드에서 보는 글의 감정 표현을 조절했다.\n"
  "⟦일주일 동안 긍정적인 글을 덜 본 사람들은 이후 자신이 쓰는 글에서 부정적인 단어를 더 많이 사용했다.⟧ 연구진은 표정이나 목소리 같은 비언어적 신호가 없어도, 다른 사람이 표현한 감정을 접하는 것만으로 감정이 옮겨 갈 수 있다고 보았다.\n"
  "연구진은 글의 내용을 직접 읽지 않고, 긍정적·부정적 단어가 나타난 횟수만 세었다.",
  "출처: A. D. I. Kramer, J. E. Guillory, J. T. Hancock, PNAS 111(24), 2014"),
 ("감정 전염은 개인의 기분에서 끝나지 않는다. 한 사람의 두려움이 곁의 사람에게 옮겨 가면, 집단은 같은 방식으로 위험을 느끼고 함께 움직인다. 새 떼의 감정 전염은 2025학년도 수능 37번 지문의 소재이기도 했다.\n"
  "감정을 정확히 이해하는 능력이 집단의 협력과 어떻게 이어지는지를 다룬 글은 2025학년도 수능 22번에 나왔다. 감정이 어떻게 옮겨 가는지 아는 것은, 집단이 왜 그렇게 움직였는지 이해하는 첫걸음이 된다.\n"
  "⟦결국 감정은 한 사람의 마음 안에 머무르지 않고, 함께 있는 사람들 사이를 오가며 집단의 행동을 바꾼다.⟧",
  "")]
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
        n=len(layout(p,hl,f,BW)); h+=n*lh
        if i<len(paras)-1: h+=int(sz*0.6)
    return h
def draw_page(idx,txt,foot):
    paras=parse(txt)
    im=bg(th,idx+1); d=ImageDraw.Draw(im)
    chrome(im,th,idx+1)
    d=ImageDraw.Draw(im)
    # 솔리드 박스 (테두리 없음)
    d.rounded_rectangle((BX0,BY0,BX1,BY1),22,fill=CREAM)
    fh=SF(26); head='영어지문 세계관 · 감정 전염'; d.text((BX0+(BX1-BX0-tl(head,fh))/2,BY0+40),head,font=fh,fill=GREY)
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
            # 형광펜
            k=0
            while k<len(ln):
                if ln[k][1] and ln[k][0]!=' ':
                    j=k
                    while j+1<len(ln) and ln[j+1][1]: j+=1
                    while ln[j][0]==' ': j-=1
                    d.rounded_rectangle((xs[k]-4,y+gt-pad,ends[j]+4,y+gb+pad),6,fill=HL); k=j+1
                else: k+=1
            for k,(u,h) in enumerate(ln):
                if u!=' ': d.text((xs[k],y),u,font=f,fill=INK)
            y+=lh
        if i<len(paras)-1: y+=int(sz*0.6)
    if foot:
        ff=SF(23); fl=wrap(foot,ff,BW)
        for k,l in enumerate(fl): d.text((BX0+PADX,BY1-118+k*32-(len(fl)-1)*32),l,font=ff,fill=GREY)
    pn=f'{idx} / {len(PAGES)}'; fp=SF(26); d.text((BX0+(BX1-BX0-tl(pn,fp))/2,BY1-62),pn,font=fp,fill=GREY)
    im.save(f'{OUT}/att_{idx+1}.png')
def chrome(im,th,n):
    d=ImageDraw.Draw(im); d.text((M,72),f'영어지문 세계관 {NO}',font=F(30),fill=th.acc)
    fo=F(26); tw=tl(CHIP,fo); glass(im,(W-M-tw-40,62,W-M,114),a=18,r=26,edge=140); ctext(ImageDraw.Draw(im),(W-M-tw-40,62,W-M,114),CHIP,fo,th.wh)
    d=ImageDraw.Draw(im); d.text((M,H-92),'@jina.ssam_english',font=F(26,False),fill=th.soft)
    t='스와이프'; f2=F(28); d.text((W-M-70-tl(t,f2),H-94),t,font=f2,fill=th.wh)
    d.ellipse((W-M-52,H-100,W-M,H-48),fill=th.acc); ctext(d,(W-M-52,H-100,W-M,H-48),'→',F(32),th.acc_txt)
AVAIL=BY1-BY0-150-125
SZ=None
for sz in range(44,33,-1):
    if all(page_height(parse(t),sz)<=AVAIL for t,_ in PAGES): SZ=sz; break
assert SZ,'지문이 한 쪽에 들어가지 않음'
print('body size',SZ,[page_height(parse(t),SZ) for t,_ in PAGES],AVAIL)
for i,(t,fo) in enumerate(PAGES,1): draw_page(i,t,fo)
os.replace(f'{OUT}/_t_1.png',f'{OUT}/att_1.png'); os.replace(f'{OUT}/_t_2.png',f'{OUT}/att_5.png'); os.replace(f'{OUT}/_t_3.png',f'{OUT}/att_6.png')
# att_2~4 are passages: re-save names (draw_page wrote att_{idx+1})
