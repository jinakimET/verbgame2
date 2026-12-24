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
 12:['#CBB3E8','#D4FF3F','#E34234'],
 15:['#E8DCC6','#1F3B2E','#CBB3E8'],
 21:['#F9F5F6','#F8E8EE','#FDCEDF','#F2BED1'],
 30:['#303D5D','#8B613F','#662981'],
 10:['#120808','#BDE3F7','#E20C20'],
 19:['#24508F','#FEFDFE','#FD614B'],
 48:['#85CACE','#FE6B03'],
 52:['#85CACE','#FDE044'],
 28:['#59B5FF','#FFFFFF','#FF50BF'],
 20:['#E3FDFD','#CBF1F5','#A6E3E9','#71C9CE'],
 14:['#F9EAD7','#BFE23A','#E10600'],
 8:['#0FA241','#17411B','#ECF665'],
 22:['#FFC7C7','#FFE2E2','#F6F6F6','#8785A2'],
}
ACC={13:'#F9EBD7',15:'#E8DCC6',30:'#D3A56F'}  # 보라 쏠림 방지/대비 확보를 위해 같은 칩 안의 색(또는 그 밝은 톤)으로 강조색 지정
HLOV={30:'#DDBE94'}  # 형광펜은 강조색과 같은 계열로(보라 대신 갈색)
BASEFROM={48:'#85CACE',52:'#85CACE'}
def theme(n):
    cs=CHIPS[n]; dk=min(cs,key=lum)
    if lum(dk)<0.06: base=mix(dk,'#000000',0.45)
    else:
        mid=max([c for c in cs if lum(c)<0.5] or cs,key=sat); base=mix(mid,'#000000',0.84)
    if n in BASEFROM: base=mix(BASEFROM[n],'#000000',0.86)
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
    hl=HLOV.get(n,hl)
    return dict(hl=hl,base=base,blobs=blobs,acc=acc,acc_txt=base,soft=soft)
MAP={27:13,28:14,29:19,30:48,31:32,32:30,33:33,34:28,35:52,36:21,37:10,38:15,39:12,40:22}
APPROX={10,19,48,52}  # 라이브러리에서 ≈(추정 헥스) 표시된 칩: 처음 쓸 때 지나쌤 확인
if __name__=='__main__':
    for n,c in MAP.items(): t=theme(c); print(n,c,t,round(cr(t['acc'],t['base']),1))

def used_chips(root='.'):
    """저장소 glass_*.py 첫 줄의 '컬러칩 N'을 모아 이미 쓴 칩 번호를 돌려준다. No.1은 헤더가 없어 27로 고정(RULES.md 기록)."""
    import re,glob
    u={27:'No.1'}
    for f in sorted(glob.glob(root+'/glass_*.py')):
        t=open(f,encoding='utf-8').read(400); m=re.search(r'컬러칩 (\d+)',t)
        if m: u.setdefault(int(m.group(1)),f.split('/')[-1])
    return u
def audit(root='.'):
    """제작 전 검사: 칩이 라이브러리에 있는지, 이번 묶음 안에서 중복 없는지, 이미 쓴 칩이 아닌지."""
    u=used_chips(root); vals=list(MAP.values()); errs=[]
    for n,c in MAP.items():
        if c not in CHIPS: errs.append(f'No.{n}: 칩 {c}이 CHIPS에 없음')
        if c in u: errs.append(f'No.{n}: 칩 {c}은 이미 {u[c]}에서 사용')
    if len(set(vals))!=len(vals): errs.append('이번 묶음 안에서 칩 번호가 겹침')
    if errs: raise SystemExit('컬러칩 규칙 위반:\n'+'\n'.join(errs))
    print('컬러칩 검사 통과 (≈ 확인 필요 칩:',sorted(set(vals)&APPROX),')')
