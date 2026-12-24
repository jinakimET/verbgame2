# 컬러칩 라이브러리(jina-color-chips) 번호 -> Theme 역할 배정 (No.27~40)
def h2r(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in (0,2,4))
def r2h(r): return '#%02X%02X%02X'%tuple(max(0,min(255,round(x))) for x in r)
def mix(a,b,t): a=h2r(a);b=h2r(b); return r2h([a[i]*(1-t)+b[i]*t for i in range(3)])
def lum(h):
    f=lambda c:(c/255/12.92) if c/255<=0.03928 else ((c/255+0.055)/1.055)**2.4
    r,g,b=h2r(h); return 0.2126*f(r)+0.7152*f(g)+0.0722*f(b)
def cr(a,b):
    la,lb=lum(a),lum(b); 
    if la<lb: la,lb=lb,la
    return (la+0.05)/(lb+0.05)
def sat(h):
    r,g,b=[x/255 for x in h2r(h)]; mx,mn=max(r,g,b),min(r,g,b); return 0 if mx==0 else (mx-mn)/mx
CHIPS={
 13:['#F9EBD7','#046A38','#E34222'],
 4:['#080F1B','#329DD2','#FF4C2B'],
 40:['#111217','#DFE5EB','#EF233C'],
 31:['#D1C856','#433F33','#734A30'],
 32:['#C8D4B0','#306745','#514036'],
 27:['#141B2D','#F4F1EA','#FF5A4E'],
 33:['#C0BFC3','#C7A4A8','#64556A'],
 11:['#0B0B0B','#FF2DA8','#D4FF3F'],
 37:['#E67622','#C7AF93','#804F2D'],
 28:['#59B5FF','#FFFFFF','#FF50BF'],
 20:['#E3FDFD','#CBF1F5','#A6E3E9','#71C9CE'],
 14:['#F9EAD7','#BFE23A','#E10600'],
 8:['#0FA241','#17411B','#ECF665'],
 22:['#FFC7C7','#FFE2E2','#F6F6F6','#8785A2'],
}
ACC={13:'#F9EBD7',4:'#329DD2',8:'#ECF665'}
def theme(n):
    cs=CHIPS[n]; dk=min(cs,key=lum)
    if lum(dk)<0.06: base=mix(dk,'#000000',0.45)
    else:
        mid=max([c for c in cs if lum(c)<0.5] or cs,key=sat); base=mix(mid,'#000000',0.84)
    cand=[c for c in cs if cr(c,base)>=4.5 and c!=dk]
    if not cand: cand=[mix(max(cs,key=sat),'#FFFFFF',0.35)]
    acc=max(cand,key=lambda c:sat(c)*0.8+lum(c)*0.2)
    mids=[c for c in cs if c not in (acc,)]
    pal=sorted(set(mids+[mix(max(cs,key=sat),base,0.5)]),key=lum)
    col=[c for c in dict.fromkeys(cs) if 0.01<lum(c)<0.85]
    col=sorted(col,key=sat,reverse=True)[:2]
    while len(col)<2: col.append(mix(col[0],base,0.4))
    blobs=[col[0],col[1],mix(col[0],base,0.6)]
    acc=ACC.get(n,acc)
    soft=mix(acc,'#FFFFFF',0.6)
    hc=max(cs,key=sat) if sat(max(cs,key=sat))>0.15 else acc
    hl=mix(hc,'#FFFFFF',0.6 if lum(hc)<0.35 else 0.3)
    return dict(hl=hl,base=base,blobs=blobs,acc=acc,acc_txt=base,soft=soft)
MAP={27:13,28:4,29:40,30:31,31:32,32:27,33:33,34:11,35:37,36:28,37:20,38:14,39:8,40:22}
if __name__=='__main__':
    for n,c in MAP.items(): t=theme(c); print(n,c,t,round(cr(t['acc'],t['base']),1))
