import sys; sys.path.insert(0,'.')
from engine import *
# 번외편 컬러: 컬러칩 20 (Color Hunt 민트·청록 #E3FDFD #CBF1F5 #A6E3E9 #71C9CE) 하늘·청록 계열. 배경은 같은 색상군의 어두운 톤.
th=Theme(base='#071F22',blobs=['#71C9CE','#3E9AA3','#1D6B73'],acc='#A6E3E9',acc_txt='#062428',soft='#CBF1F5',dim=0.5)
S=[]
# 1 표지
S.append([Card([Pill('번외 · 영어교육 이슈'),
  Gap(20),Head(['AI로 쓰면',[('영어 실력',True),('이 늘까?',False)]],size=104),Gap(10),
  Text('교육부 발표로 보는\n영어 작문과 AI',46,bold=True,lh=1.45),
  Gap(24),Stamp('교육부 발표 · 11월 26일',38),Gap(16),
  Text('오늘 읽을 개념\nAI가 대신 쓴 글 vs AI로 발전시킨 글',34,th.soft,lh=1.45)],pad=64)])
# 2 퀴즈 ① 읽기 전
S.append([Pill('미니 퀴즈 · 읽기 전에 맞혀 보기'),Head(['수행평가에서 AI,','교육부 입장은?'],size=66),
  Text('고등학교 수행평가에서 생성형 AI 사용을 전면 금지한다는 보도가 나왔어요. 교육부는 이에 대해 어떻게 밝혔을까요?',36,th.soft),
  Option('1','모든 수행평가에서 AI 사용을 전면 금지한다'),
  Option('2','자료 탐색과 수집 등 일부 과정에서는 AI를 활용할 수 있다'),
  Option('3','AI를 쓰면 점수와 상관없이 무조건 0점이다'),
  Option('4','AI가 만든 결과물은 확인 없이 모두 인정한다'),
  Text('정답과 이유는 이 캐러셀 안에 있어요.',32,th.acc,True),Upside('정답 ② 자료 탐색과 수집 등 일부 과정에서는 활용 가능')])
# 3 뉴스
S.append([Pill('뉴스 · 교육 정책'),Head(['전면 금지는 사실이 아니에요'],size=70),
  Card([Text('교육부는 고등학교 수행평가에서 생성형 AI 사용을 전면 금지한다는 보도가 사실이 아니라고 밝혔어요.'),
        Text('① 자료 탐색과 수집 등 일부 과정에서는 AI를 활용할 수 있어요. (앞 퀴즈의 답: ②)'),
        Text('② AI가 학생의 사고와 결과물 작성을 대신하는 문제는 따로 관리해요.'),
        Text('③ 연내 AI 활용 가이드를 보급하고 윤리교육을 늘릴 예정이에요.'),
        Text('출처: 연합뉴스, 11월 26일',26,th.soft,lh=1.4)]),Text('그럼 영어 작문에서 “AI를 쓴다”는 건 어떤 모습일까요?',36,th.acc,True)])
# 4 핵심 구분
S.append([Pill('핵심 개념'),Head([[('두 가지',True),(' 글',False)]],size=80),
  Card([Text('AI가 대신 쓴 글',38,th.acc,True),
        Text('질문만 던지고, AI가 써 준 결과물을 그대로 내요. 내 생각은 글에 들어 있지 않아요.'),
        Text('AI로 발전시킨 글',38,th.acc,True),
        Text('내가 먼저 쓰고, AI의 도움으로 고칠 곳을 찾아 내 말로 다시 써요.')]),
  Card([AccText('같은 AI를 써도, 생각을 하는 사람이 누구냐가 달라요.',40,True,1.45),AccText('영어 작문으로 두 학생을 비교해 볼까요?',36,True,1.45)],accent=True)])
# 5 영어 작문 예
S.append([Pill('영어 작문으로 보면'),Head(['같은 AI, 다른 사용'],size=72),
  Card([Text('학생 A',38,th.acc,True),
        Text('“영어 에세이 써 줘”라고 입력하고, 나온 글을 그대로 제출해요.'),
        Text('학생 B',38,th.acc,True),
        Text('직접 쓴 초안을 AI에게 보여 주고 어색한 문장을 짚게 해요. 이유를 이해한 뒤 자기 문장으로 고쳐 써요.')]),
  Card([AccText('두 글이 비슷해 보여도, 남는 실력은 달라요.',40,True,1.45),AccText('연구에서는 실제로 어땠을까요?',36,True,1.45)],accent=True)])
# 6 연구
S.append([Pill('연구로 보기 · 고등학교 수학 실험'),Head(['답만 받으면 남는 게 적어요'],size=64),
  Card([Text('터키의 한 고등학교에서 학생 약 1,000명이 수학을 공부할 때 생성형 AI를 쓰게 했어요.'),
        Text('① AI의 도움을 받으며 연습하는 동안: AI를 안 쓴 학생보다 점수가 48% 높았어요.'),
        Text('② AI 없이 본 시험: 17% 낮았어요.'),
        Text('답을 바로 알려 주지 않도록 설계한 AI 튜터를 쓴 학생은 이 부작용이 대부분 줄었어요.'),
        Text('출처: H. Bastani et al., PNAS 122(26), e2422633122 (2025)',26,th.soft,lh=1.4)]),Text('왜 이런 결과가 나왔을까요?',36,th.acc,True)])
# 7 해석
S.append([Pill('왜 이런 결과가 나올까'),Head(['연습한 건 AI였어요'],size=76),
  Card([Text('연습할 때는 AI가 풀어 줬으니, 점수는 올랐어도 내가 푸는 연습은 덜 했어요.'),
        Text('시험에서는 AI 없이 혼자 풀어야 하니, 그 차이가 그대로 드러나요.')]),
  Card([AccText('영어 작문도 마찬가지예요. 쓰는 연습을 AI가 대신하면 쓰는 힘은 늘지 않아요.',40,True,1.45),AccText('그럼 AI는 어떻게 써야 도움이 될까요?',36,True,1.45)],accent=True)])
# 8 방법
S.append([Pill('이렇게 써 보세요'),Head(['AI와 함께 쓰는 3단계']),
  Flow([('초안','AI 없이 내 힘으로 먼저 쓴다'),('피드백','AI에게 어색한 곳과 이유를 물어본다'),('수정','이유를 이해하고 내 문장으로 직접 고친다'),('기록','무엇을 바꿨고 왜 바꿨는지 짧게 적는다')]),Text('그럼 앞으로 평가에서는 무엇을 보게 될까요?',36,th.acc,True)])
# 9 평가
S.append([Pill('앞으로는'),Head(['묻는 말이 달라져요'],size=76),
  Card([Text('AI를 썼느냐보다, AI로 무엇을 배웠는지가 더 중요한 질문이 돼요.'),
        Text('그리고 그것을 자기 생각으로 어떻게 다시 구성했는지가 평가의 핵심이 될 수 있어요.')]),
  Card([AccText('“AI를 썼나요?”보다 “AI로 무엇을 배웠나요?”',40,True,1.45),AccText('그럼 AI에게 영어로 어떻게 물어보면 좋을까요?',36,True,1.45)],accent=True)])
# 10 표현
S.append([Pill('AI에게 이렇게 말해 보세요'),Head([[('피드백',True),(' 요청 영어',False)]]),
  Word('Give me feedback','피드백을 줘','Here is my draft. Give me feedback.'),
  Word('Explain my mistake','실수를 설명해 줘','Explain my mistake in this sentence.'),
  Word('Don\'t rewrite it','대신 고쳐 쓰지는 마','Point out problems, but don\'t rewrite it.'),
  Word('Why is it better?','왜 더 나은 거야?','Why is your version better than mine?')])
# 11 한 줄 정리
S.append([Pill('한 줄 정리'),Head(['AI가 대신 쓰면 글만 남고,',[('내가 고치면',True),(' 실력이 남아요',False)]],size=66),
  Card([Text('더 읽어 보기',32,th.acc,True),
        Text('Generative AI without guardrails can harm learning: Evidence from high school mathematics (PNAS, 2025)',34,bold=True,lh=1.4),
        Text('AI를 어떻게 쓰느냐에 따라 학습 결과가 달라진다는 것을 실험으로 보인 연구예요.',34,lh=1.45)]),
  Text('저장해 두고, 영어 작문 숙제 전에 다시 보기',34,th.acc,True)])
# 12 퀴즈 ② 읽고 나서
S.append([Pill('미니 퀴즈 · 읽고 나서 풀기'),Head(['AI로 발전시킨 글은?'],size=66),
  Card([AccText('다음 중 AI를 활용해 영어 작문 실력을 키우는 방법에 가장 가까운 것은?',38,True,1.45)],accent=True),
  Option('1','AI가 쓴 에세이를 그대로 제출한다'),
  Option('2','AI가 쓴 글에서 단어 몇 개만 바꿔 제출한다'),
  Option('3','내 초안에 AI 피드백을 받고, 이유를 이해해 직접 고친다'),
  Option('4','주제만 입력해 완성본을 받는다'),
  Text('댓글로 정답 번호를 남겨 보세요.',32,th.acc,True),Upside('정답 ③ 내 초안에 AI 피드백을 받고 직접 고친다')])
render(th,S,'output/bonus01_glass/att','영어교육 이슈',label='영어지문 세계관 번외')
