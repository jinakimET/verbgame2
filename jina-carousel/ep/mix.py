# 컬러칩 합성: 라이브러리 전체 색을 섞어 새 3색 조합(기준색·짝꿍색·종이톤)을 만든다. 팬톤 칩(43~53)의 '기준색+짝꿍색' 구성을 따른다.
import colorsys,random,itertools
from chips import h2r,r2h,mix,lum,cr,sat
LIB={1:['#17191B','#E4E3DE','#8B3DFF'],2:['#005C47','#E0F354','#FD550A'],3:['#1A2841','#F0E1CE','#B11722'],4:['#080F1B','#329DD2','#FF4C2B'],
5:['#4A388E','#CDC6E4','#FFBF48'],6:['#2C99D6','#F8FAFC','#EB2F33'],7:['#121212','#FDF9EA','#FE5105'],8:['#0FA241','#17411B','#ECF665'],
9:['#B6DFED','#002941','#FD6E6E'],10:['#120808','#BDE3F7','#E20C20'],11:['#0B0B0B','#FF2DA8','#D4FF3F'],12:['#CBB3E8','#D4FF3F','#E34234'],
13:['#F9EBD7','#046A38','#E34222'],14:['#F9EAD7','#BFE23A','#E10600'],15:['#E8DCC6','#1F3B2E','#CBB3E8'],16:['#C9A0A7','#3A0F34','#C75A3A'],
17:['#C8296B','#FEFDFE','#8FF5C8'],18:['#250104','#D71A06','#CDF73D'],19:['#24508F','#FEFDFE','#FD614B'],20:['#E3FDFD','#CBF1F5','#A6E3E9','#71C9CE'],
21:['#F9F5F6','#F8E8EE','#FDCEDF','#F2BED1'],22:['#FFC7C7','#FFE2E2','#F6F6F6','#8785A2'],23:['#AD8B73','#CEAB93','#E3CAA5','#FFFBE9'],
24:['#27374D','#526D82','#9DB2BF','#DDE6ED'],25:['#FFB6B9','#FAE3D9','#BBDED6','#61C0BF'],26:['#0F5C45','#FFFFFF','#F28C28'],
27:['#141B2D','#F4F1EA','#FF5A4E'],28:['#59B5FF','#FFFFFF','#FF50BF'],29:['#0C0C0C','#2F94DD','#FF7350'],30:['#303D5D','#8B613F','#662981'],
31:['#D1C856','#433F33','#734A30'],32:['#C8D4B0','#306745','#514036'],33:['#C0BFC3','#C7A4A8','#64556A'],34:['#0B3B8F','#7C97AE','#F3F4F7'],
35:['#A1BDD6','#EFBDC8','#172645'],36:['#CDCCCD','#58457C','#B9A07A'],37:['#E67622','#C7AF93','#804F2D'],38:['#BC164D','#FFD0DF','#FFE164'],
39:['#347246','#BCCBAE','#A49274'],40:['#111217','#DFE5EB','#EF233C'],41:['#04183B','#2C92E5','#ED1F9E'],42:['#6D0317','#E52150','#F4EB06'],
43:['#8CCCE8','#1E3628','#E67442'],44:['#FBE8AD','#AF2F48','#C7D5A0'],45:['#85CACE','#C1D329'],46:['#85CACE','#9C0006'],47:['#85CACE','#910048'],
48:['#85CACE','#FE6B03'],49:['#85CACE','#BBA9D1'],50:['#85CACE','#3A5C7C'],51:['#85CACE','#FB6C5F'],52:['#85CACE','#FDE044'],53:['#85CACE','#F1ACB9']}
def hsl(h):
    r,g,b=[x/255 for x in h2r(h)]; H,L,S=colorsys.rgb_to_hls(r,g,b); return H*360,S,L
def hd(a,b): d=abs(a-b)%360; return min(d,360-d)
def deep(c): return mix(c,'#000000',0.84)
ALL=sorted({c for v in LIB.values() for c in v})
def bases():
    out=[]
    for c in ALL:
        if lum(c)<0.06 and sat(c)>0.12: out.append((c,c))           # 라이브러리의 어두운 색 그대로
        elif 0.06<=lum(c)<0.45 and sat(c)>0.35: out.append((c,deep(c)))  # 중간 톤 색은 어둡게 눌러 배경으로(기존 방식)
    return out
def valid(b0,b,a,s):
    if b0==a or a==s: return False
    if cr(a,b)<4.5 or sat(a)<0.4 or not (0.25<lum(a)<0.85): return False
    hb,sb,_=hsl(b0); ha,_,_=hsl(a); d=hd(hb,ha)
    if sat(b0)>0.25 and not (d<=45 or 150<=d<=210 or 110<=d<=135): return False   # 유사·보색·삼색(팬톤식 조화)만
    hs,ss,ls=hsl(s)
    if ss>0.2 and min(hd(hs,ha),hd(hs,hsl(b0)[0]))>35: return False                # 종이톤은 기준색/짝꿍색과 같은 계열이거나 무채색
    return lum(s)>0.45
def triples():
    T=[]
    for b0,b in bases():
        for a in ALL:
            for s in ALL:
                if valid(b0,b,a,s): T.append((b0,b,a,s))
    return T
def src(c): return [n for n,v in LIB.items() if c in v]
def known_triples(): return {frozenset(v[:3]) for v in LIB.values()}
if __name__=='__main__':
    T=triples(); print(len(T))
