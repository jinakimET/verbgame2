# No.26 시간에서 다시 과업으로 — No.7 후속. 컬러칩 18 (#250104 #D71A06 #CDF73D)
from newfmt import *
th=Theme(base='#250104',blobs=['#D71A06','#CDF73D','#3A0A0C'],acc='#CDF73D',acc_txt='#250104',soft='#EEF7B8',dim=0.5)
NO='No.26'
cover=[Card([Pill(f'{NO} · 경제·사회'),
  Gap(20),Head(['일은 다시',[('시간',True),('이 아닌 걸로?',False)]],size=100),Gap(10),
  Text('시간으로 재던 일이\n해낸 일로 돌아오는 과정',46,bold=True,lh=1.45),
  Gap(24),Stamp('2026 수능 21번 연결',38),Gap(16),
  Text('오늘 읽을 개념\n과업 중심 노동의 귀환 (No.7 후속)',34,th.soft,lh=1.45)],pad=64)]
PAGES=[
 ("No.7에서 본 대로 공장은 일의 단위를 ‘해야 할 일’에서 ‘일한 시간’으로 바꾸었다. 이 기준은 노동자를 지키는 데도 쓰였다. 1914년 1월 포드는 하루 9시간 근무를 8시간으로 줄이고 일당 5달러를 내걸었고, 9시간 2교대는 8시간 3교대가 되었다.\n"
  "⟦시간은 임금과 근무 규칙을 모두 재는 단위가 되었다.⟧ 그런데 결과가 앉아 있는 시간에 비례하지 않는 일이 늘어난다면, 시간은 계속 좋은 기준일까?",
  "출처: The Henry Ford, Ford’s Five-Dollar Day · NBER Working Paper 2101"),
 ("1959년 경영학자 피터 드러커는 머리로 하는 ‘지식 노동(knowledge work)’이 커질 것이라고 썼다. 이런 일은 시간만 봐서는 결과를 가늠하기 어렵다. 2003년 미국 베스트바이 본사는 어디서 언제 일하든 결과만 보는 ‘ROWE’ 방식을 시작했다. 중국 여행사 씨트립의 콜센터 실험에서는 재택 직원의 성과가 9개월간 13% 올랐다.\n"
  "⟦일을 시간이 아니라 결과로 재는 방식이 다시 나타났다.⟧ 그렇다면 결과로 재는 일의 보수는 어떻게 정해질까?",
  "출처: Drucker, The Landmarks of Tomorrow (1959) · Bloom 외, QJE 130(1), 2015 · ROWE의 성과 수치는 독립 검증을 확인하지 못해 싣지 않음"),
 ("결과로 재는 방식의 끝에는 건당 보수가 있다. 국제노동기구(ILO)에 따르면 온라인 플랫폼의 소액 과업은 한 건마다 값을 받는다. 시간이 아니라 해낸 일을 센다는 점에서 일 자체가 길이를 정하던 과업 중심과 닮았다. 다만 2017년 ILO 조사에서 노동자는 매시간 평균 20분을 보수 없는 일에 썼다.\n"
  "연결이 늘자 쉴 틈도 문제가 되어, 프랑스는 2017년 연결을 끊을 권리를 노동법에 넣었다.\n"
  "⟦2026학년도 수능 21번은 ‘made a lot of work less sticky’의 뜻을 묻는다.⟧ modularised, outsourcing, freelance, platform, employer가 이 흐름 안의 말이다.",
  "출처: ILO 2017 크라우드워커 조사 · 프랑스 노동법 L.2242-17(협상 의무 형태) · 과업 중심과의 비교는 이 편의 해석"),
]
wA=[Pill('기출 단어 · 2026 수능 21번'),Head([[('일을 ',False),('나누고 맡기다',True)]]),
  Word('platform','플랫폼','Workers find jobs on a platform.'),
  Word('freelance','프리랜서의','She does freelance design work.'),
  Word('outsourcing','외주, 외부 위탁','Outsourcing cut the firm’s costs.'),
  Word('employer','고용주','The employer sets the deadline.'),
  Word('regulations','규정','New regulations protect workers.')]
wB=[Pill('기출 단어 · 2026 수능 21번'),Head([[('일의 ',False),('모양이 바뀌다',True)]]),
  Word('modularised','모듈화된','The job was modularised into tasks.'),
  Word('standardised','표준화된','Standardised steps made it easy to switch.'),
  Word('disconnected','연결이 끊긴','He felt disconnected from work.'),
  Word('switch','전환하다','Many workers switch jobs often.'),
  Word('traces','흔적','Old habits leave traces.')]
make(th,NO,'시간에서 다시 과업으로','output/no26_glass',cover,[wA,wB],PAGES,HL='#E6FA9E')
