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
  "⟦일을 시간이 아니라 결과로 재는 방식이 다시 나타났다.⟧ 그렇다면 시간과 장소에서 풀려난 일은 어떤 모양이 될까?",
  "출처: Drucker, The Landmarks of Tomorrow (1959) · Bloom 외, QJE 130(1), 2015 · ROWE의 성과 수치는 독립 검증을 확인하지 못해 싣지 않음"),
 ("일이 시간과 장소에서 풀려나자 일은 잘게 나뉘어 온라인에서 거래되었다. 2026학년도 수능 21번 원문은 이렇게 말한다. 디지털 플랫폼이 많은 일을 덜 달라붙게(less sticky) 만들었다. 일이 모듈화(modularised)·표준화(standardised)되고 디지털 일 시장이 생기면, 서비스 노동과 특정 장소 사이의 끈이 풀린다.\n"
  "뉴욕의 작은 회사가 하루는 나이로비, 다음 날은 뉴델리의 프리랜서(freelance) 받아쓰기 전문가를 쓸 수 있다. 사무실도 공장도 짓지 않고 이메일 몇 통이면 된다.\n"
  "⟦수능 21번의 ‘less sticky’는 일이 특정 장소에 덜 묶인다는 뜻이다.⟧ 시간뿐 아니라 장소에서도 풀려난 일이다.",
  "출처: 2026학년도 수능 21번 원문 대조 · 정답은 평가원 공식 답안으로 확인 필요 · 일을 해낸 일로 세는 과업 중심과의 비교는 이 편의 해석")]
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
