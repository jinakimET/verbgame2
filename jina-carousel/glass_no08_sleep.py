# No.8 우리는 왜 잠을 자야 할까 — 새 양식. 컬러칩 16 (Dusty Mauve #C9A0A7 · Deep Plum #3A0F34 · Terracotta #C75A3A) 플럼
from newfmt import *
th=Theme(base='#1E0A1C',blobs=['#C9A0A7','#C75A3A','#3A0F34'],acc='#E3BFC5',acc_txt='#1E0A1C',soft='#F0DEE1',dim=0.5)
NO='No.8'
cover=[Card([Pill(f'{NO} · 과학·기술'),
  Gap(20),Head(['잠은 왜 아직도',[('수수께끼',True),('일까?',False)]],size=100),Gap(10),
  Text('꼭 필요한 건 분명한데\n정확히 무엇을 할까?',46,bold=True,lh=1.45),
  Gap(24),Stamp('2027 수능 38번 연결',38),Gap(16),
  Text('오늘 읽을 개념\n수면의 기능 (REM 수면, 뇌의 노폐물 청소)',34,th.soft,lh=1.45)],pad=64)]
PAGES=[
 ("잠든 사람은 겉으로 보면 아무 일도 하지 않는 것 같다. 그런데 1953년 유진 아세린스키와 나타니엘 클라이트먼은 잠든 사람의 눈이 일정한 시간 동안 빠르고 불규칙하게 움직이는 때가 밤새 되풀이된다고 보고했다.\n"
  "이때는 호흡과 심장 박동도 달라졌다. ⟦이 시간에 깨운 사람들은 그렇지 않을 때보다 꿈을 꾸고 있었다고 더 자주 답했다.⟧ 이것이 오늘날 ‘렘(REM)수면’이라 부르는 상태의 발견이다.\n"
  "잠은 아무 일도 없는 시간이 아니었다. 그렇다면 잠을 못 자게 하면 어떻게 될까?",
  "출처: E. Aserinsky & N. Kleitman, Science 118(3062), 1953"),
 ("연구진은 쥐가 잠들지 못하게 하는 실험으로 이 질문에 답을 찾았다. 쥐를 완전히 재우지 않자 어떤 결과가 나왔는지는 1989년 논문에 정리되어 있다.\n"
  "⟦잠을 완전히 빼앗긴 쥐 아홉 마리는 11일에서 32일 사이에 죽었다.⟧ 렘수면만 빼앗긴 쥐 열두 마리는 16일에서 54일 사이에 죽었다. 실험이 끝나기 전에 죽음이 임박해 연구진이 실험을 멈춘 경우도 있었다.\n"
  "잠이 꼭 필요하다는 것은 이렇게 드러났다. 그렇다면 몸 안에서는 잠이 무엇을 하고 있을까?",
  "출처: A. Rechtschaffen et al., Sleep Deprivation in the Rat: X. Integration and Discussion of the Findings, Sleep 12(1), 1989"),
 ("2013년 《사이언스》에 실린 연구는 잠든 생쥐의 뇌를 살폈다. ⟦잠들었을 때 뇌세포 사이의 빈 공간이 깨어 있을 때보다 60% 넓어졌고, 뇌 속 노폐물인 베타 아밀로이드가 더 빨리 씻겨 나갔다.⟧ 연구진은 잠이 뇌의 노폐물을 치우는 시간이라고 보았다.\n"
  "2027학년도 수능 38번의 주제는 ‘수면의 의미’이다. 잠이 필요하다는 사실부터 뇌 속에서 일어나는 일까지 알고 읽으면, vital(필수적인), biologically(생물학적으로) 같은 단어가 쉽게 읽힌다.",
  "출처: L. Xie et al., Sleep Drives Metabolite Clearance from the Adult Brain, Science 342, 2013")]
wA=[Pill('기출 단어 · 2027 수능 38번'),Head([[('잠의 ',False),('필요성',True)]]),
  Word('interferes','방해하다','Noise interferes with sleep.'),
  Word('biologically','생물학적으로','We are biologically made to sleep.'),
  Word('pressing','시급한','Sleep is a pressing need.'),
  Word('innately','선천적으로','Humans innately need rest.'),
  Word('poorly','제대로 못, 형편없이','He slept poorly last night.')]
wB=[Pill('기출 단어 · 2027 수능 38번'),Head([[('잠의 ',False),('수수께끼',True)]]),
  Word('mystery','수수께끼','Why we sleep is still a mystery.'),
  Word('hammock','해먹','She slept in a hammock.'),
  Word('vital','필수적인','Sleep is vital for health.'),
  Word('understood','이해된','Many parts of sleep are not fully understood.'),
  Word('debt','빚, 부채','Lost sleep builds up like debt.')]
make(th,NO,'우리는 왜 잠을 자야 할까','output/no08_glass',cover,[wA,wB],PAGES,HL='#E8CFD3')
