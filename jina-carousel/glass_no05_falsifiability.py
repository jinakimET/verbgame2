import sys; sys.path.insert(0,'.')
from engine import *
# 컬러칩 31: #D1C856 · #433F33 · #734A30 (노랑·올리브 계열). 배경은 같은 색상군의 어두운 톤.
th=Theme(base='#16140C',blobs=['#D1C856','#8E8A3A','#433F33'],acc='#D1C856',acc_txt='#17150E',soft='#EDE8B8',dim=0.5)
NO='No.5'
S=[]
# 1 표지
S.append([Card([Pill(f'{NO} · 철학·사고'),
  Gap(20),Head(['틀릴 수 있어야',[('과학',True),('일까?',False)]],size=104),Gap(10),
  Text('과학은 틀림을\n어떻게 다룰까?',46,bold=True,lh=1.45),
  Gap(24),Stamp('2024 · 2026 수능 연결',38),Gap(16),
  Text('오늘 읽을 개념\n반증 가능성 (falsifiability)',34,th.soft,lh=1.45)],pad=64)])
# 2 퀴즈 ①
S.append([Pill('미니 퀴즈 · 읽기 전에 맞혀 보기'),Head(['“모든 백조는 하얗다”','가장 확실하게 틀렸다고','보이려면?'],size=58),
  Option('1','하얀 백조를 1만 마리 더 관찰한다'),
  Option('2','검은 백조를 한 마리 발견한다'),
  Option('3','백조에 관한 책을 100권 읽는다'),
  Option('4','전문가 100명에게 투표를 받는다'),
  Text('정답과 이유는 이 캐러셀 안에 있어요.',32,th.acc,True),Upside('정답 ② 검은 백조 한 마리')])
# 3 생각해 볼까요
S.append([Pill('생각해 볼까요'),Head(['많이 봐도','증명은 안 돼요'],size=72),
  Card([Text('“모든 백조는 하얗다”라는 주장이 있어요. 하얀 백조를 열 마리, 천 마리 봐도 이 주장이 맞다고 단정할 수는 없어요.'),
        Text('아직 보지 못한 백조가 어딘가에 있을 수 있기 때문이에요.')]),
  Card([AccText('하얀 백조를 아무리 많이 봐도, 모든 백조가 하얗다는 것은 증명되지 않아요.',40,True,1.45),AccText('그럼 이 주장이 틀렸다는 것은 어떻게 보일 수 있을까요?',36,True,1.45)],accent=True)])
# 4 검은 백조
S.append([Pill('검은 백조'),Head([[('한 마리',True),('면 충분해요',False)]],size=76),
  Card([Text('네덜란드 탐험가 빌럼 더 플라밍은 1697년 서호주에서 검은 백조를 본 것으로 알려져 있어요. 유럽 사람들이 하얗다고 믿던 백조에 검은 백조가 있었던 거예요.'),
        Text('이 한 마리로 “모든 백조는 하얗다”는 주장은 틀린 것이 되었어요. 앞 퀴즈의 답은 ②예요.')]),
  Card([AccText('맞다는 확인에는 끝이 없지만, 틀렸다는 확인은 한 번이면 돼요.',40,True,1.45),AccText('이 성질에는 이름이 있어요.',36,True,1.45)],accent=True)])
# 5 핵심 개념
S.append([Pill('핵심 개념'),Head([[('반증 가능성',True),('이란?',False)]],size=76),
  Card([Text('이론이 틀렸다는 것을 보여 줄 수 있는 관찰이나 실험이 원리적으로 존재하는 성질이에요',42,bold=True,lh=1.45)]),
  Card([Text('철학자 칼 포퍼는 반증 가능성이 있는 이론이 과학적이라고 보았어요. 1934년 『탐구의 논리(Logik der Forschung)』에서 이 생각을 밝혔어요.'),
        Text('영어판 제목은 『The Logic of Scientific Discovery』(1959)예요.',34,th.soft,lh=1.45)]),Text('그럼 틀릴 위험이 큰 예측을 실제로 시험한 사례를 볼까요?',36,th.acc,True)])
# 6 위험한 예측
S.append([Pill('대표 사례 · 1919년 일식'),Head(['틀릴 위험이 큰 예측'],size=72),
  Card([Text('아인슈타인의 일반상대성이론은 태양 가까이를 지나는 별빛이 태양의 중력 때문에 1.75초각 휘어진다고 예측했어요.'),
        Text('1919년 일식 때 에딩턴 팀(프린시페)과 다이슨 팀(브라질 소브랄)이 이를 관측했고, 결과는 아인슈타인의 예측을 지지하는 것으로 발표됐어요.'),
        Text('출처: F. W. Dyson, A. S. Eddington, C. Davidson, Phil. Trans. R. Soc. A 220 (1920)',26,th.soft,lh=1.4)]),
  Card([AccText('예측이 틀렸다면 이론이 무너질 수 있었어요. 그래서 시험이 의미가 있었어요.',38,True,1.45),AccText('반대로 어떤 결과도 설명하는 이론은 어떨까요?',36,True,1.45)],accent=True)])
# 7 반증 불가능
S.append([Pill('반대 사례'),Head(['어떤 결과도 설명한다면?'],size=70),
  Card([Text('어떤 결과가 나와도 “이론대로다”라고 설명할 수 있는 이론은 틀릴 방법이 없어요.'),
        Text('포퍼는 이것이 강점이 아니라 약점이라고 보았어요. 그는 프로이트와 아들러의 심리 이론을 이런 예로 들었어요.')]),
  Card([AccText('모든 것을 설명하는 이론은 아무것도 알려 주지 않아요.',40,True,1.45),AccText('그럼 과학은 시험을 어떤 순서로 해 나갈까요?',36,True,1.45)],accent=True)])
# 8 구조
S.append([Pill('이렇게 굴러가요'),Head(['과학이 틀림을 다루는 길']),
  Flow([('가설','검증할 수 있는 주장을 세운다'),('예측','틀릴 위험이 있는 예측을 끌어낸다'),('시험','관찰과 실험으로 확인한다'),('결과','틀렸으면 고치거나 버리고, 맞았으면 다음 시험을 기다린다'),('성장','시험을 거칠수록 믿을 만한 지식이 쌓인다')]),Text('그런데 “반증 가능”은 “틀렸다”는 뜻일까요?',36,th.acc,True)])
# 9 오해
S.append([Pill('자주 하는 오해'),Head(['반증 가능 ≠ 틀렸다'],size=76),
  Card([Text('반증 가능하다는 말은 틀렸다는 뜻이 아니라, 틀렸는지 확인할 방법이 있다는 뜻이에요.'),
        Text('시험을 통과한 이론은 증명된 것이 아니라, 아직 틀렸다고 밝혀지지 않은 것이에요.')]),
  Card([AccText('틀릴 수 있다는 것은 과학의 약점이 아니라 점검받을 수 있다는 장점이에요.',40,True,1.45),AccText('그럼 틀림은 누가 어떻게 찾아낼까요?',36,True,1.45)],accent=True)])
# 10 재현과 검증
S.append([Pill('과학 공동체에서는'),Head(['틀림을 함께 찾아요'],size=76),
  Card([Text('한 연구자의 결과는 다른 연구자가 같은 방법으로 다시 해 보는 재현(replication)과 결과를 확인하는 검증(verification)을 거쳐요.'),
        Text('틀린 곳이 발견되면 고치고 보완하면서 지식이 쌓여요.')]),
  Card([AccText('과학은 한 사람의 승리가 아니라, 서로의 틀림을 찾는 과정이에요.',40,True,1.45),AccText('이 흐름은 수능 지문에서 어떻게 쓰였을까요?',36,True,1.45)],accent=True)])
# 11 수능 연결
S.append([Pill('수능 지문에서는'),Head([[('2024 · 2026 수능',True),(' 과학 지문',False)]],size=64),
  Card([Text('2024 수능 38번(문장 삽입): 과학 연구는 승자독식이 아니다',40,bold=True,lh=1.4),
        Text('2026 수능 37번(순서): 철학의 역할과 과학과의 협력',40,bold=True,lh=1.4),
        Text('반증 가능성을 알고 읽으면, 과학이 서로 확인하고 고치며 쌓인다는 흐름이 쉽게 보여요.',38)]),Text('그럼 이 지문들을 읽을 때 알아야 할 단어는?',36,th.acc,True)])
# 13 기출 단어 (CSV 2024-38, 2026-37 원문 확인 단어)
S.append([Pill('기출 단어 · 2024 38번 · 2026 37번'),Head([[('이 주제의 ',False),('핵심 단어',True)]]),
  Word('replication','재현','Replication helps scientists check a result.'),
  Word('verification','검증','Verification takes time and effort.'),
  Word('inaccurate','부정확한','Inaccurate results must be corrected.'),
  Word('empirical','경험적인','Science needs empirical evidence.'),
  Word('validate','입증하다, 검증하다','Other teams validate the findings.')])
# 14 한 줄 정리
S.append([Pill('한 줄 정리'),Head(['틀릴 수 있어야',[('시험',True),('할 수 있어요',False)]],size=80),
  Card([Text('더 읽어 보기',32,th.acc,True),
        Text('Karl Popper, The Logic of Scientific Discovery (Routledge, 영어판 1959)',34,bold=True,lh=1.4),
        Text('과학과 비과학을 가르는 기준으로 반증 가능성을 제안한 책이에요.',34,lh=1.45)]),
  Text('저장해 두고, 지문 읽기 전에 다시 보기',34,th.acc,True)])
# 15 퀴즈 ②
S.append([Pill('미니 퀴즈 · 읽고 나서 풀기'),Head(['반증 가능한 주장은?'],size=66),
  Card([AccText('다음 중 관찰이나 실험으로 틀렸음을 보일 수 있는 주장은?',38,True,1.45)],accent=True),
  Option('1','내 이론은 어떤 결과가 나와도 맞다'),
  Option('2','이 약을 먹으면 열이 내리거나 내리지 않는다'),
  Option('3','1기압에서 순수한 물은 100도에서 끓는다'),
  Option('4','언젠가는 좋은 일이 생길 것이다'),
  Text('댓글로 정답 번호를 남겨 보세요.',32,th.acc,True),Upside('정답 ③ 1기압에서 순수한 물은 100도에서 끓는다')])
render(th,S,'output/no05_glass/att','수능 빈출 배경지식',label=f'영어지문 세계관 {NO}')
