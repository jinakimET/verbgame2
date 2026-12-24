// 구동사 3택 퀴즈 카드 빌더: node tools/build.js episodes/ep001/ep.json
const fs=require('fs'),path=require('path');const {chromium}=require('playwright');
const root=path.resolve(__dirname,'..');const epPath=path.resolve(process.argv[2]);const ep=JSON.parse(fs.readFileSync(epPath));
const outDir=path.dirname(epPath);const P=ep.palette; // bg, accent, paper, ink, deco
const F=`file://${root}/assets/fonts`;
const css=`
@font-face{font-family:PL;font-weight:400;src:url(${F}/Paperlogy-4Regular.ttf)}
@font-face{font-family:PL;font-weight:600;src:url(${F}/Paperlogy-6SemiBold.ttf)}
@font-face{font-family:PL;font-weight:800;src:url(${F}/Paperlogy-8ExtraBold.ttf)}
@font-face{font-family:PL;font-weight:900;src:url(${F}/Paperlogy-9Black.ttf)}
@font-face{font-family:PF;src:url(${F}/pinkfong/Bold.ttf)}
@font-face{font-family:NB;src:url(${F}/hakgyo/NadeuriB.ttf)}
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1920px;background:${P.bg};font-family:PL,sans-serif;color:#fff;overflow:hidden;position:relative}
.safe{position:absolute;left:0;top:240px;width:1080px;height:1440px;padding:40px 70px;display:flex;flex-direction:column}
.badge{align-self:flex-start;background:${P.accent};color:${P.bg};font-weight:900;font-size:38px;padding:10px 30px;border-radius:40px;letter-spacing:1px}
.kicker{font-size:40px;font-weight:600;color:${P.accent};margin-top:14px}
.chick{width:360px;height:389px;background:url(${root}/assets/character/chick.png) center/cover;-webkit-mask-image:radial-gradient(ellipse 50% 50% at 50% 50%,#000 62%,transparent 100%);mask-image:radial-gradient(ellipse 50% 50% at 50% 50%,#000 62%,transparent 100%)}
.sit{font-family:NB;font-size:104px;line-height:1.28;margin-top:60px;word-break:keep-all}
.gloss{font-size:38px;font-weight:600;color:${P.accent};margin-top:26px}
.en{font-family:PF;font-size:88px;line-height:1.3;margin-top:64px;padding-left:8px}.en u{display:inline-block;width:250px;height:8px;background:${P.accent};text-decoration:none;margin:0 6px;border-radius:4px}
.opts{margin-top:auto;margin-bottom:20px;display:flex;flex-direction:column;gap:26px}
.opt{display:flex;align-items:center;gap:30px;background:${P.paper};color:${P.bg};border-radius:36px;padding:26px 36px}
.opt .l{width:84px;height:84px;border-radius:50%;background:${P.bg};color:${P.accent};font-family:PF;font-size:50px;display:flex;align-items:center;justify-content:center;flex:none}
.opt .v{font-family:PF;font-size:78px;line-height:1.1}
.opt .m{font-size:32px;font-weight:600;margin-top:4px;opacity:.85}
.opt.ok{background:${P.accent};outline:8px solid #fff}
.opt.no{opacity:.55}
.ans{font-family:PF;font-size:150px;line-height:1.05;margin-top:30px;background:linear-gradient(transparent 62%,${P.accent}cc 62%,${P.accent}cc 94%,transparent 94%);align-self:flex-start;color:#fff;padding:0 10px}
.mean{font-size:48px;font-weight:800;margin-top:22px}
.ex{background:${P.paper};color:${P.bg};border-radius:36px;padding:34px 40px;margin-top:34px}
.ex .e{font-family:PF;font-size:50px;line-height:1.3}.ex .e b{background:${P.accent};padding:0 8px;border-radius:8px}
.ex .k{font-size:34px;font-weight:600;margin-top:10px}
.mini{display:flex;flex-direction:column;gap:18px;margin-top:30px}
.mini>div{border:4px solid ${P.accent}88;border-radius:30px;padding:16px 30px}
.mini .h{font-family:PF;font-size:46px;color:${P.accent}}.mini .h small{font-family:PL;font-size:32px;font-weight:600;color:#fff;margin-left:12px}
.mini .e{font-size:36px;font-weight:600;margin-top:6px;line-height:1.3}
.cov-t{font-family:NB;font-size:124px;line-height:1.22;margin-top:50px;word-break:keep-all}
.cov-t em{font-style:normal;color:${P.accent}}
.cov-s{font-size:46px;font-weight:600;margin-top:26px;color:${P.accent}}
.sum{display:flex;flex-direction:column;gap:14px;margin-top:20px}.sum .g{background:#ffffff12;border-radius:30px;padding:8px 30px;display:flex;flex-direction:column}.sum .r{padding:6px 0}.sum .r+.r{border-top:2px solid ${P.accent}33}.sum .vl{display:flex;align-items:baseline;gap:16px}.sum .v{font-family:PF;font-size:50px;color:${P.accent}}.sum .m{font-size:28px;font-weight:600;opacity:.8}.sum .k{font-size:34px;font-weight:600;margin-top:2px}
.row{display:flex;justify-content:center;margin-top:auto}`;
const L=['A','B','C'];
const hl=(s,w)=>s.replace(w,`<b>${w}</b>`);
const page=(b,c)=>`<html><head><meta charset=utf-8><style>${css}</style></head><body><div class=safe${c?` style="justify-content:center"`:''}>${b}</div></body></html>`;
const cards=[];
cards.push(['00-cover',page(`<div class=badge>EP.${ep.no}</div><div class=kicker>${ep.theme}</div><div class=cov-t>${ep.coverTitle}</div><div class=cov-s>${ep.coverSub}</div><div class=row><div class=chick style="width:520px;height:562px"></div></div>`)]);
ep.q.forEach((q,i)=>{const n=i+1;
 cards.push([`${String(n*2-1).padStart(2,'0')}-q${n}`,page(`<div class=badge>Q${n} / ${ep.q.length}</div><div class=sit>${q.sit}</div><div class=gloss>${q.gloss}</div><div class=en>${q.en}</div><div class=opts>${q.opts.map((o,j)=>`<div class=opt><div class=l>${L[j]}</div><div class=v>${o.v}</div></div>`).join('')}</div>`)]);
 const a=q.opts[q.ans];
 cards.push([`${String(n*2).padStart(2,'0')}-a${n}`,page(`<div class=badge>정답 ${L[q.ans]}</div><div class=ans>${a.v}</div><div class=mean>${a.m}</div><div class=ex><div class=e>${hl(q.ex[0],q.key||a.v.split(' ')[0])}</div><div class=k>${q.ex[1]}</div></div><div class=mini>${q.opts.map((o,j)=>j==q.ans?'':`<div><div class=h>${o.v}<small>${o.m}</small></div><div class=e>${o.ex}</div></div>`).join('')}</div><div class=row><div class=chick style="width:240px;height:259px"></div></div>`)]);
});
cards.push(['99-end',page(`<div class=badge>EP.${ep.no} 정리</div><div class=sum>${ep.q.map(q=>`<div class=g>${q.opts.map(o=>`<div class=r><div class=vl><span class=v>${o.v}</span><span class=m>${o.m}</span></div><div class=k>${o.ko}</div></div>`).join('')}</div>`).join('')}</div>`,1)]);
(async()=>{const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1080,height:1920}});
for(const [n,h] of cards){const f=path.join(outDir,`${n}.html`);fs.writeFileSync(f,h);await pg.goto('file://'+f);await pg.evaluate(()=>document.fonts.ready);const w=await pg.evaluate(()=>{const e=document.querySelector('.en'),o=document.querySelector('.opts');return e&&o?o.getBoundingClientRect().top-e.getBoundingClientRect().bottom:99});if(w<40)console.warn('WARN 보기와 간격 좁음',n,Math.round(w));await pg.screenshot({path:path.join(outDir,`${n}.png`)});console.log(n)}
await br.close()})();
