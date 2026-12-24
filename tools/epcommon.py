# 공통 헬퍼: 문제/편 데이터 생성 + 대비 검사
import json, os
def lum(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    c=[x/12.92 if x<=0.03928 else ((x+0.055)/1.055)**2.4 for x in c]
    return .2126*c[0]+.7152*c[1]+.0722*c[2]
def cr(a,b):
    la,lb=sorted((lum(a),lum(b)),reverse=True); return (la+.05)/(lb+.05)
ERR=[]
def Q(sit,gloss,en,pos,key,exen,exko,ans,w1,w2):
    """ans=(v,m) / w=(v,m,ex_en,ko) / pos=정답 위치(0~2) / key=exen 안의 형광펜 대상(활용형 그대로)"""
    if key not in exen: ERR.append((key,exen))
    opts=[{"v":w[0],"m":w[1],"ex":w[2],"ko":w[3]} for w in (w1,w2)]
    opts.insert(pos,{"v":ans[0],"m":ans[1],"ko":exko})
    return {"sit":sit,"gloss":gloss,"en":en,"ans":pos,"key":key,"opts":opts,"ex":[exen,exko]}
def write_ep(no,theme,title,pal,qs):
    if ERR: raise SystemExit("KEY 불일치:\n"+"\n".join(map(str,ERR)))
    p={**pal,"ink":pal["bg"]}
    a,pp=cr(p["accent"],p["bg"]),cr(p["paper"],p["bg"])
    flag="" if a>=4.0 and pp>=7 else "  <-- 대비 확인"
    print(no,"accent/bg %.1f paper/bg %.1f%s"%(a,pp,flag))
    d={"no":no,"theme":theme,"coverTitle":title,"coverSub":"구동사 3택 퀴즈 · 3문제","palette":p,"q":qs}
    os.makedirs(f"episodes/ep{no}",exist_ok=True)
    json.dump(d,open(f"episodes/ep{no}/ep.json","w"),ensure_ascii=False,indent=1)
