# No.16 철학과 과학, 의식이라는 문제 — 새 양식. 컬러칩 29 (#0C0C0C #2F94DD #FF7350)
from newfmt import *
th=Theme(base='#0E1117',blobs=['#2F94DD','#FF7350','#12304A'],acc='#FF7350',acc_txt='#0E1117',soft='#DCEBF7',dim=0.5)
NO='No.16'
cover=[Card([Pill(f'{NO} · 철학·과학'),
  Gap(20),Head(['과학이 풀지 못하는',[('질문',True),('은 누구 몫일까?',False)]],size=96),Gap(10),
  Text('철학이 과학과\n손잡는 방식',46,bold=True,lh=1.45),
  Gap(24),Stamp('2026 수능 37번 연결',38),Gap(16),
  Text('오늘 읽을 개념\n의식의 문제 (consciousness)',34,th.soft,lh=1.45)],pad=64)]
PAGES=[
 ("뉴턴이 1687년에 낸 책의 제목은 《자연철학의 수학적 원리》였다. 지금 과학이라 부르는 일은 오랫동안 철학의 한 갈래인 ‘자연철학’으로 불렸다. ‘과학자(scientist)’라는 말도 1833년 휘웰이 영국 과학진흥협회 모임에서 제안한 뒤에야 생겼다.\n"
  "⟦과학은 철학에서 갈라져 나온 가지이다.⟧ 갈라져 나온 뒤 과학은 실험과 측정으로 답이 나오는 질문을 하나씩 가져갔다.\n"
  "그렇다면 철학에는 어떤 질문이 남았을까?",
  "출처: 휘웰의 ‘scientist’ 제안은 1833년 6월 영국 과학진흥협회 모임(역사 소개글 기준, 2차) · 《프린키피아》 출간 1687년"),
 ("남은 질문의 대표적인 예가 의식이다. 1990년 프랜시스 크릭과 크리스토프 코흐는 논문 〈의식의 신경생물학 이론을 향하여〉에서, 무언가를 의식할 때 활동하는 신경 과정이 무엇인지 찾자고 제안했다. 이 논문은 의식을 과학의 주제로 끌어올린 글로 평가받는다.\n"
  "그런데 1995년 철학자 데이비드 차머스는 의식의 문제를 둘로 나누었다. 자극을 구별하고 반응하는 것처럼 뇌의 작동으로 설명되는 ‘쉬운 문제’, 그리고 그 기능이 모두 설명된 뒤에도 남는 ‘경험’ 자체의 문제인 ‘어려운 문제’이다.\n"
  "⟦과학이 신경 활동을 찾아내는 동안, 철학은 그 발견이 무엇을 설명하고 무엇을 설명하지 못하는지 따진다.⟧ 그렇다면 둘은 서로 경쟁하는 사이일까?",
  "출처: Crick & Koch, Seminars in the Neurosciences 2 (1990) · Chalmers, Journal of Consciousness Studies 2(3) (1995) · ‘의식 연구를 정당화했다’는 평가는 후대 리뷰의 서술(2차)"),
 ("경쟁이 아니라 협력이다. 과학은 신경 활동 같은 경험적 증거를 쌓고, 철학은 의식이라는 개념을 가다듬으며 그 증거가 가리키는 바를 따져 묻는다.\n"
  "2026학년도 수능 37번 원문도 같은 구도이다. 철학은 실험이 아니라 논리와 논증으로 개념을 검증하는 비경험적 방식이라, 의식의 본성을 이해하려면 철학과 신경과학이 긴밀히 협력해야 한다고 말한다. empirical(경험적인), consciousness(의식), interdisciplinary(학제 간의), bridge(다리를 놓다)가 이 대목의 말이다.\n"
  "⟦철학은 과학을 대신하지 않고, 과학이 설명하는 범위와 뜻을 함께 묻는다.⟧",
  "출처: 2026학년도 수능 37번 원문 대조")]
wA=[Pill('기출 단어 · 2026 수능 37번'),Head([[('과학의 ',False),('언어',True)]]),
  Word('empirical','경험적인','Empirical evidence supports the idea.'),
  Word('consciousness','의식','Consciousness is hard to explain.'),
  Word('neuroscience','신경과학','Neuroscience studies the brain.'),
  Word('interdisciplinary','학제 간의','Interdisciplinary work joins fields.'),
  Word('concept','개념','A clear concept helps research.')]
wB=[Pill('기출 단어 · 2026 수능 37번'),Head([[('철학과 ',False),('협력',True)]]),
  Word('comprehensive','포괄적인','She gave a comprehensive answer.'),
  Word('pioneer','개척자','He was a pioneer in the field.'),
  Word('validate','입증하다','Tests can validate a theory.'),
  Word('supplemented','보충되었다','The data was supplemented by new tests.'),
  Word('bridge','다리를 놓다','Philosophy can bridge two fields.')]
make(th,NO,'철학과 과학','output/no16_glass',cover,[wA,wB],PAGES,HL='#FFD3C5')
