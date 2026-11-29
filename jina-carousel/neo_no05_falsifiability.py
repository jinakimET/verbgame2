import sys,re; sys.path.insert(0,'.')
from PIL import Image, ImageDraw
from engine import F, tl, wrap, wrap2, draw_just, gl, ctext
W,H=1080,1440; M=80
BG='#F9EAD7'; K='#17191B'; WHITE='#FFFFFF'
LV={'하':('#BFE23A',K,'중학 수준'),'중':('#FFE164',K,'고1 수준'),'상':('#E10600',WHITE,'고3 수준')}
P={
'하':("A scientist says, \"All swans are white.\" Seeing a thousand white swans does not prove it. But one black swan shows that it is wrong. A good scientific idea can be tested, and it can fail the test. That is why scientists look for mistakes.",
     ['scientist','prove','wrong','tested','fail','mistakes'],
     "한 과학자가 \"모든 백조는 하얗다\"고 말해요. 하얀 백조를 천 마리 봐도 그것이 증명되지는 않아요. 하지만 검은 백조 한 마리면 그것이 틀렸다는 것이 드러나요. 좋은 과학적 생각은 시험해 볼 수 있고, 시험에서 틀릴 수도 있어요. 그래서 과학자들은 실수를 찾으려고 해요."),
'중':("No number of white swans can prove that all swans are white, but one black swan can show that the claim is false. Karl Popper argued that a theory must be able to fail a test. If a theory can explain every possible result, it tells us nothing. Science grows when ideas are tested, not just supported.",
     ['prove','claim','argued','theory','possible','supported'],
     "아무리 많은 하얀 백조도 모든 백조가 하얗다는 것을 증명할 수 없지만, 검은 백조 한 마리는 그 주장이 거짓임을 보여 줄 수 있다. 칼 포퍼는 이론이 시험에서 틀릴 수 있어야 한다고 주장했다. 어떤 이론이 가능한 모든 결과를 설명할 수 있다면, 그 이론은 우리에게 아무것도 알려 주지 않는다. 과학은 생각이 뒷받침되기만 할 때가 아니라 시험될 때 성장한다."),
'상':("Karl Popper held that what distinguishes science from non-science is falsifiability: a theory is scientific only if some conceivable observation could refute it. A theory that accommodates every outcome, however contradictory, is therefore not strong but empty. Accordingly, scientists value bold predictions, since only those that risk failure can be genuinely tested.",
     ['distinguishes','falsifiability','refute','accommodates','empty','genuinely'],
     "칼 포퍼는 과학과 비과학을 구별하는 것이 반증 가능성이라고 보았다. 즉 어떤 이론이 과학적이려면, 그것을 반박할 수 있는 관찰이 하나라도 생각 가능해야 한다. 서로 모순되는 결과까지 모두 수용하는 이론은 따라서 강한 것이 아니라 텅 빈 것이다. 그래서 과학자들은 대담한 예측을 높이 평가하는데, 실패할 위험을 감수하는 예측만이 진정으로 시험될 수 있기 때문이다."),
}
def nwords(t): return len(t.split())
def box(d,b,fill,r=18,sh=12,bw=5):
    x0,y0,x1,y1=b
    d.rounded_rectangle((x0+sh,y0+sh,x1+sh,y1+sh),r,fill=K)
    d.rounded_rectangle(b,r,fill=fill,outline=K,width=bw)
def base(lv=None):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    for gx in range(40,W,40):
        for gy in range(40,H,40): d.ellipse((gx-2,gy-2,gx+2,gy+2),fill='#EAD6BD')
    f=F(28); t='영어지문 세계관 · 수준별 읽기'; tw=tl(t,f)
    box(d,(M,64,M+tw+44,118),K,r=27,sh=0,bw=0); ctext(d,(M,64,M+tw+44,118),t,f,'#BFE23A')
    if lv:
        c,tc,name=LV[lv]; t2=f'{lv} · {name}'; tw2=tl(t2,f)
        box(d,(W-M-tw2-44-8,64,W-M-8,118),c,r=27,sh=6,bw=4); ctext(d,(W-M-tw2-44-8,64,W-M-8,118),t2,f,tc)
    d.text((M,H-92),'@jina.ssam_english',font=F(26,False),fill='#6B5B4A')
    return im,d
def swipe(d):
    t='스와이프'; f=F(28); d.text((W-M-74-tl(t,f),H-94),t,font=f,fill=K)
    box(d,(W-M-56,H-102,W-M-4,H-50),'#BFE23A',r=26,sh=4,bw=4); ctext(d,(W-M-56,H-102,W-M-4,H-50),'→',F(30),K)
def title(d,t,y,size=64,hl=None,hlc='#BFE23A',x=M):
    f=F(size)
    for seg,h in t:
        tw=tl(seg,f)
        if h:
            gt,gb=gl(size); pad=int(size*0.14)
            d.rectangle((x-8,y+gt-pad,x+tw+8,y+gb+pad),fill=hlc)
        d.text((x,y),seg,font=f,fill=K); x+=tw
    return y+int(size*1.3)
def passage(d,text,marks,x,y,w,size,color):
    f=F(size,False); fb=F(size); lh=int(size*1.62); sp=tl(' ',f)
    gt,gb=gl(size); pad=int(size*0.12)
    toks=text.split(' '); lines=[]; cur=[]; cw=0
    for t in toks:
        core=re.sub(r"[^A-Za-z'-]","",t).lower().rstrip("'")
        hl=core in marks; ft=fb if hl else f; tw=tl(t,ft)
        if cur and cw+sp+tw>w: lines.append(cur); cur=[]; cw=0
        cur.append((t,hl,tw)); cw+=(sp if len(cur)>1 else 0)+tw
    lines.append(cur)
    if d is None: return len(lines)*lh
    for i,ln in enumerate(lines):
        cx=x; yy=y+i*lh
        for t,hl,tw in ln:
            if hl:
                core=re.match(r"[A-Za-z'-]+",t); cwid=tl(core.group(0),fb) if core else tw
                d.rectangle((cx-4,yy+gt-pad,cx+cwid+4,yy+gb+pad),fill='#BFE23A')
            d.text((cx,yy),t,font=fb if hl else f,fill=color); cx+=tw+sp
    return len(lines)*lh
paths=[]
BOXH=900; INNER=BOXH-110
def fit_size(hfn,lo=36,hi=60):
    for sz in range(hi,lo-1,-1):
        if hfn(sz)<=INNER: return sz
    raise AssertionError('text does not fit box')
def save(im,n): p=f'output/no05_neo/neo_att_{n}.png'; im.save(p); paths.append(p)
n=0
# 1 cover
im,d=base(); n+=1
box(d,(M,250,W-M,1250),WHITE)
X0=M+64
d.text((X0,320),'같은 주제,',font=F(96),fill=K)
y=title(d,[('세 가지 ',False),('수준',True),('으로',False)],445,96,x=X0)
d.rectangle((X0,y+40,X0+120,y+48),fill=K)
f=F(44,False); yy=y+100
for l in ['오늘의 주제는 「반증 가능성」.','같은 내용을 중학, 고1, 고3 수준의','영어로 각각 읽어 보세요.']:
    assert X0+tl(l,f)<W-M-40,l
    d.text((X0,yy),l,font=f,fill=K); yy+=70
yy+=50; x=X0
for lv in ['하','중','상']:
    c,tc,name=LV[lv]; t=f'{lv} {name}'; tw=tl(t,F(36))
    box(d,(x,yy,x+tw+44,yy+76),c,r=16,sh=7,bw=4); ctext(d,(x,yy,x+tw+44,yy+76),t,F(36),tc); x+=tw+44+26
assert x<W-M
for i,l in enumerate(['수준이 올라가면 무엇이 달라지는지도','마지막 장에 정리했어요.']):
    d.text((X0,yy+130+i*52),l,font=F(34,False),fill='#6B5B4A')
swipe(d); save(im,n)
# fix: cover title x offset
for lv in ['하','중','상']:
    text,marks,ko=P[lv]; c,tc,name=LV[lv]
    # passage
    im,d=base(lv); n+=1
    title(d,[('지문 읽기',False)],170,60)
    d.text((M,262),f'{nwords(text)} words · 형광 표시는 단어 장에서 설명',font=F(30,False),fill='#6B5B4A')
    w=W-2*M-112; size=fit_size(lambda sz: passage(None,text,marks,0,0,w,sz,K))
    h=passage(None,text,marks,0,0,w,size,K)
    top=int(330+(1320-330-BOXH)/2); box(d,(M,top,W-M,top+BOXH),WHITE)
    passage(d,text,marks,M+56,top+(BOXH-h)/2+8,w,size,K)
    swipe(d); save(im,n)
    # translation
    im,d=base(lv); n+=1
    title(d,[('해석',False)],170,60)
    sz=fit_size(lambda z: len(wrap(ko,F(z,False),W-2*M-112))*int(z*1.65)); f=F(sz,False); ls=wrap(ko,f,W-2*M-112); lh=int(sz*1.65)
    top=int(330+(1320-330-BOXH)/2); box(d,(M,top,W-M,top+BOXH),c)
    y0=top+(BOXH-len(ls)*lh)/2+8
    for i,(l,last) in enumerate(wrap2(ko,f,W-2*M-112)): draw_just(d,l,M+56,y0+i*lh,W-2*M-112,f,tc,not last)
    swipe(d); save(im,n)
# vocab
V=[('하','scientist','과학자','A scientist says'),('하','prove','증명하다','does not prove it'),('하','wrong','틀린','shows that it is wrong'),('하','test','시험하다 (tested)','can be tested'),('하','fail','실패하다, 통과하지 못하다','it can fail the test'),('하','mistake','실수, 오류 (mistakes: 복수형)','scientists look for mistakes'),
   ('중','prove','증명하다','can prove that all swans are white'),('중','claim','주장','the claim is false'),('중','argue','주장하다 (argued)','Karl Popper argued that'),('중','theory','이론','a theory must be able'),('중','possible','가능한','every possible result'),('중','support','뒷받침하다 (supported)','not just supported')]
V2=[('상','distinguish','구별하다 (distinguishes)','what distinguishes science from non-science'),('상','falsifiability','반증 가능성','is falsifiability'),('상','refute','반박하다','observation could refute it'),('상','accommodate','수용하다','A theory that accommodates every outcome'),('상','empty','텅 빈','not strong but empty'),('상','genuinely','진정으로','can be genuinely tested')]
def vocab(items,head):
    global n
    im,d=base(); n+=1
    title(d,head,170,60)
    n_=len(items); RH=min(150,int((990-18*n_)/n_)); sc=RH/120; y=int(330+(1320-330-n_*(RH+18))/2)
    for lv,en,ko,ex in items:
        c,tc,_=LV[lv]
        box(d,(M,y,W-M,y+RH),WHITE,r=14,sh=7,bw=4)
        bx=(M+22,y+RH/2-26,M+74,y+RH/2+26); d.rounded_rectangle(bx,10,fill=c,outline=K,width=3); ctext(d,bx,lv,F(28),tc)
        fe,fk,fx=F(int(44*sc)),F(int(32*sc)),F(int(28*sc),False)
        ty=y+(RH-int(102*sc))/2-int(6*sc)
        d.text((M+100,ty),en,font=fe,fill=K); d.text((M+100+tl(en,fe)+20,ty+int(16*sc)),ko,font=fk,fill='#3A2F25')
        assert M+100+tl(ex,fx)<W-M-20, ex
        d.text((M+100,ty+int(60*sc)),ex,font=fx,fill='#6B5B4A')
        assert M+100+tl(en,fe)+20+tl(ko,fk)<W-M-20, en
        y+=RH+18
    assert y<=1330, y
    swipe(d); save(im,n)
vocab([v for v in V if v[0]=='하'],[('단어 정리 ',False),('하',True)])
vocab([v for v in V if v[0]=='중'],[('단어 정리 ',False),('중',True)])
vocab(V2,[('단어 정리 ',False),('상',True)])
# compare
im,d=base(); n+=1
title(d,[('수준이 올라가면 ',False),('달라지는 것',True)],170,56)
y=290
rows=[('하',"A good scientific idea can be tested, and it can fail the test."),('중',"If a theory can explain every possible result, it tells us nothing."),('상',"A theory that accommodates every outcome, however contradictory, is therefore not strong but empty.")]
d.text((M,y),'같은 생각, 다른 수준: "틀릴 수 있어야 과학적이다"',font=F(34),fill=K); y+=70
for lv,s in rows:
    c,tc,_=LV[lv]; f=F(30,False); ls=wrap(s,f,W-2*M-150); h=len(ls)*45+40
    box(d,(M,y,W-M,y+h),WHITE,r=14,sh=7,bw=4)
    bx=(M+20,y+h/2-25,M+70,y+h/2+25); d.rounded_rectangle(bx,10,fill=c,outline=K,width=3); ctext(d,bx,lv,F(28),tc)
    for i,l in enumerate(ls): d.text((M+96,y+20+i*45),l,font=f,fill=K)
    y+=h+22
y+=16
pts=[('문장 길이','짧은 문장 여러 개 → 가정(If)과 대조(but)가 있는 문장 → 콜론과 삽입, 관계사절이 있는 긴 문장'),('어휘','scientist, prove, wrong → claim, theory, possible → falsifiability, refute, accommodate 같은 철학·논증 용어'),('구조','단순한 나열 → If A, B / not just → what distinguishes A from B is ~ / not A but B'),('읽는 요령','상 수준에서는 콜론(:) 뒤가 앞 문장의 설명이고, not strong but empty에서 not A but B를 찾아요')]
for k,v in pts:
    f=F(30,False); ls=wrap(v,f,W-2*M-190)
    d.text((M,y),k,font=F(30),fill='#E10600')
    for i,l in enumerate(ls): d.text((M+190,y+i*44),l,font=f,fill=K)
    y+=len(ls)*44+18
print('compare end',y)
assert y<=1330, y
save(im,n)
print(paths)
