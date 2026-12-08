# 번외 4편 — 사람이 썼다는 걸 어떻게 증명해? (Human Authored 인증). 새 양식: 표지 + 지문 3쪽 + 단어 2장.
# 컬러: 인디고·앰버 계열(아직 안 쓴 색상군). 형광펜은 강조 색(앰버)과 같은 톤.
from newfmt import *
th=Theme(base='#0F1226',blobs=['#4C58C7','#F2B84B','#232A6B'],acc='#F2B84B',acc_txt='#0F1226',soft='#DCE0F5',dim=0.5)
NO='번외 4'
cover=[Card([Pill('번외 · AI와 창작'),
  Gap(20),Head(['사람이 썼다는 걸',[('어떻게',True),(' 증명해?',False)]],size=96),Gap(14),
  Text('책에 붙기 시작한\n“Human Authored” 마크',46,bold=True,lh=1.45),
  Gap(24),Stamp('2026 · 인간 저작 인증',38),Gap(16),
  Text('오늘 읽을 개념\n인간 저작 인증 (human authorship certification)',34,th.soft,lh=1.45)],pad=64)]
PAGES=[
 ("AI가 쓴 글이 책이 되는 시대가 되자, 반대로 ‘사람이 쓴 책’이라는 표시가 등장하고 있다. 미국 작가 단체 Authors Guild는 책에 붙이는 ‘Human Authored’ 인증 마크를 내놓았고, 2026년 3월에는 영국 작가협회(Society of Authors)도 같은 이름의 마크를 선보였다. 한국에서도 커뮤니케이션북스가 4월 10일부터 자사 도서에 ‘HAP’ 마크를 붙이기 시작했다.\n"
  "⟦이제는 글을 잘 쓰는 것만큼, 사람이 썼음을 보여 주는 일도 중요해지고 있다.⟧\n"
  "그런데 이 마크는 무엇을 근거로 붙을까?",
  "출처: Authors Guild, Publishers Weekly 보도 (2026)"),
 ("Authors Guild의 인증은 작가의 신원을 제3의 시스템으로 확인하고, 인간 저작의 조건을 지키겠다는 서명된 라이선스를 받는 방식이다. 인증받은 책에는 고유한 등록번호가 붙어 공개 데이터베이스에서 찾아볼 수 있고, 비회원은 한 권에 10달러를 낸다.\n"
  "⟦다만 원고 자체를 검사하지는 않는다. 작가의 말을 믿는 ‘자율 신뢰’ 방식이다.⟧\n"
  "한국의 HAP 마크는 작가가 집필 가이드라인 서약서를 내고, 원고 검토와 편집 승인을 거쳐야 받는다.\n"
  "그렇다면 ‘사람이 썼다’와 ‘AI를 썼다’의 경계는 어디일까?",
  "출처: Authors Guild, 디지털타임스, 한국독서교육신문 보도 (2026)"),
 ("경계는 기관마다 다르다. Authors Guild는 맞춤법·문법 검사 같은 아주 작은 AI 활용만 허용한다. 한국출판인회의는 보조적 활용은 인간 저작물로 보고, AI가 만든 글을 사람이 검토해 반영하면 ‘AI 보조 저작물’, 검증 없이 쓰면 ‘AI 생성 출판물’로 나누어 표시를 권고했다.\n"
  "검증 방법도 달라지고 있다. ‘휴먼디드’ 서비스는 타이핑 패턴과 수정 이력을 분석해 인증서를 내주고, 벨기에 출판계는 ‘AI 프리’ 인증을 검토하면서도 실제로 지켰는지 확인하기 어렵다는 점을 인정했다.\n"
  "⟦마크는 글의 질이 아니라, 글이 어떻게 만들어졌는지를 알려 주는 표시이다.⟧",
  "출처: 한국출판인회의 기준, 디지털투데이, 뉴스1 보도 (2026)")]
wA=[Pill('기출 단어 · 2025 수능 36번'),Head([[('증명과 ',False),('검증',True)]]),
  Word('enforcement','집행 (2025 36번)','Rule enforcement is hard without proof.'),
  Word('monitor','감시하다 (2025 36번)','No one can monitor every manuscript.'),
  Word('assessments','평가 (2025 36번)','Assessments of a writer rest on trust.'),
  Word('reputations','평판 (2025 36번)','Writers protect their reputations.'),
  Word('fairness','공정성 (2025 36번)','Labels are meant to ensure fairness.')]
wB=[Pill('기출 단어 · 2024·2026·2027 수능'),Head([[('창작의 ',False),('가치',True)]]),
  Word('creativity','창의성 (2024 18번)','Creativity comes from a person\'s own ideas.'),
  Word('acknowledgement','인정 (2026 20번)','Readers want acknowledgement of who wrote it.'),
  Word('contributions','기여 (2026 20번)','Each writer\'s contributions deserve credit.'),
  Word('evidence','증거 (2027 29번)','A label needs evidence behind it.'),
  Word('critically','비판적으로 (2027 29번)','Read labels critically.')]
make(th,NO,'인간 저작 인증','output/bonus04_human_authored',cover,[wA,wB],PAGES,HL='#F7DFA5',CHIP='AI와 창작')
