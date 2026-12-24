import random,colorsys,json
from mix import *
from chips import h2r
T=triples()
USED=[2,3,4,5,6,7,8,9,11,16,18,20,23,24,25,26,29,31,34,35,36,37,38,39,40,41,42,44,27,10,12,13,14,15,19,21,22,28,30,32,33,48,52]
def vec(t):
    return [h2r(c) for c in (t[1],t[2],t[3])]
def dist(a,b):
    return sum(sum((x-y)**2 for x,y in zip(p,q))**.5 for p,q in zip(a,b))
usedv=[]
for n in USED:
    v=LIB[n]
    if len(v)>=3: usedv.append([h2r(v[0]),h2r(v[1]),h2r(v[2])])
# 후보 필터: 보라 지배 제외, 유채색 기준 채도 적당, 이미 쓴 칩 조합과 충분히 다른 것
def purple(c):
    h,s,l=hsl(c); return 255<h<310 and s>0.25
def neon(c):
    h,sv,l=hsl(c); return sv>0.85 and l>0.55
def loud_base(c):
    h,sv,l=hsl(c); return sv>0.65 and l>0.17
def text_on_paper(t): return mix(t[1],'#000000',0.25)
def okread(t):
    b,a,p=t[1],t[2],t[3]
    ph,ps,pl=hsl(p)
    return (not neon(a) and not loud_base(b) and ps<0.55 and pl>0.72
            and cr(text_on_paper(t),p)>=10 and 4.5<=cr(a,b)<=11 and cr(p,b)>=8)
cand=[t for t in T if not purple(t[1]) and not purple(t[2]) and sat(t[2])>0.5 and lum(t[1])<0.2 and okread(t)]
random.seed(7); random.shuffle(cand)
cand=[t for t in cand if min(dist(vec(t),u) for u in usedv)>260]
print(len(cand))
# 팬톤식: 라이브러리에 '한 칩 안에' 같이 있던 색 쌍을 최소 1쌍 포함하면 가산
pairs=set()
for n,v in LIB.items():
    for a in v:
        for b in v:
            if a!=b: pairs.add((a,b))
def score(t):
    return sum((a,b) in pairs for a in (t[0],t[2],t[3]) for b in (t[0],t[2],t[3]) if a!=b)
cand.sort(key=lambda t:-score(t))
cand=cand[:3467]
pick=[]
hues=[]
for t in sorted(cand,key=lambda t:hsl(t[1])[0]):
    pass
# 최대 간격 탐욕 선택(기준색 색상 분산)
def hb(c): return int(hsl(c)[0]//30)
pick=[cand[0]]
while len(pick)<20:
    pool=[t for t in cand if all(t[1]!=p[1] and t[0]!=p[0] for p in pick) and sum(t[2]==p[2] for p in pick)<3 and sum(t[3]==p[3] for p in pick)<3
          and sum(hb(t[1])==hb(p[1]) for p in pick)<6 and sum(hb(t[2])==hb(p[2]) for p in pick)<8 and sum(t[1]==p[1] or t[0]==p[0] for p in pick)==0
          and sum(lum(t[3])>0.75 for p in [0])>=0]
    best=max(pool,key=lambda t:min(dist(vec(t),vec(p))+0.6*abs(hd(hsl(t[2])[0],hsl(p[2])[0]))for p in pick))
    pick.append(best); cand.remove(best)
json.dump(pick,open('picked.json','w'))
from PIL import Image,ImageDraw,ImageFont
f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',22)
SER=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc',21) if __import__('os').path.exists('/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc') else f
im=Image.new('RGB',(1500,1300),'#222'); d=ImageDraw.Draw(im)
G=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',15)
for i,t in enumerate(pick):
    x=20+(i%4)*370; y=20+(i//4)*255
    d.rectangle([x,y,x+350,y+235],fill=t[1])
    d.text((x+18,y+12),f"No.{41+i}",font=f,fill=t[2])
    d.text((x+100,y+16),f"대비 {cr(t[2],t[1]):.1f}",font=G,fill='#bbb')
    d.rectangle([x+16,y+56,x+334,y+220],fill=t[3])
    tc=text_on_paper(t)
    d.text((x+28,y+68),"글쓰기는 왜 보이지 않는",font=SER,fill=tc)
    d.text((x+28,y+98),"대화일까? 독자는 말을 걸 수",font=SER,fill=tc)
    d.text((x+28,y+128),"없지만 늘 곁에서 듣고 있다.",font=SER,fill=tc)
    d.text((x+28,y+170),"핵심 문장 강조",font=f,fill=t[1])
    d.rectangle([x+28,y+200,x+130,y+206],fill=t[2])
im.save('../../../deliver/mix_preview.png'); print('ok',len(pick))
for i,t in enumerate(pick): print(41+i,t,score(t))
