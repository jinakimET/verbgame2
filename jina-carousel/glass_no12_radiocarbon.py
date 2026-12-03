# No.12 시계란 무엇인가: 반복과 방사성 연대 측정 — 새 양식. 컬러칩 36 (#CDCCCD #58457C #B9A07A) 보라·골드
from newfmt import *
th=Theme(base='#16101F',blobs=['#58457C','#7A64A6','#B9A07A'],acc='#D9C4A0',acc_txt='#16101F',soft='#E7E2EF',dim=0.5)
NO='No.12'
cover=[Card([Pill(f'{NO} · 과학·기술'),
  Gap(20),Head(['수천 년 전 나무는',[('시계',True),('가 될 수 있을까?',False)]],size=92),Gap(10),
  Text('되풀이되는 과정이\n시간이 되는 이유',46,bold=True,lh=1.45),
  Gap(24),Stamp('2026 수능 36번 연결',38),Gap(16),
  Text('오늘 읽을 개념\n방사성 탄소 연대 측정 (radiocarbon dating)',34,th.soft,lh=1.45)],pad=64)]
PAGES=[
 ("시계는 무엇일까? 추가 흔들리든 분자가 진동하든, 같은 속도로 되풀이되는 과정을 세면 시계가 된다. 시간을 재는 일은 얼마나 일정하게 반복되는 과정을 찾느냐에 달려 있다.\n"
  "그렇다면 시계가 없던 먼 옛날의 시간은 어떻게 알 수 있을까? 자연 속에서 일정한 속도로 일어나는 과정, 곧 방사성 붕괴가 그 답이 되었다.\n"
  "⟦불안정한 원자가 일정한 속도로 변해 가는 과정을 세면, 그 물질이 얼마나 오래되었는지 셀 수 있다.⟧",
  ""),
 ("탄소의 한 종류인 탄소-14는 대기 중에서 계속 만들어지고, 살아 있는 생물은 이것을 몸에 받아들인다. 생물이 죽으면 더 이상 받아들이지 못하고, 몸속의 탄소-14는 일정한 속도로 줄어든다.\n"
  "⟦남은 탄소-14의 양을 재면 그 생물이 죽은 지 얼마나 되었는지 알 수 있다. 윌러드 리비는 이 방법을 1940년대 말에 내놓았다.⟧\n"
  "그렇다면 이 시계가 정말 맞는지는 어떻게 확인했을까?",
  "출처: W. F. Libby 외, Science, 1949 (이차 자료 요약 기준)"),
 ("리비는 나이테를 세어 나이를 이미 아는 레드우드와 전나무 같은 시료에 이 방법을 써 보았다. 1949년 논문에서 비교한 열한 개의 시료는 알려진 나이와 10퍼센트 안에서 맞았다. 리비는 이 업적으로 1960년 노벨 화학상을 받았다.\n"
  "2026학년도 수능 36번은 ‘시계는 반복되는 과정’이라는 주제를 다룬다. 이 방법을 알고 읽으면 repetitive(반복적인), decay(붕괴), radiocarbon(방사성 탄소) 같은 단어가 한 줄로 이어진다.\n"
  "⟦같은 속도로 되풀이되는 과정을 찾아 세는 것, 이것이 시계이고 연대 측정이다.⟧",
  "출처: W. F. Libby 외, Science, 1949 · 노벨상 위원회 1960 (이차 자료 요약 기준)")]
wA=[Pill('기출 단어 · 2026 수능 36번'),Head([[('시계와 ',False),('반복',True)]]),
  Word('repetitive','반복적인','A clock follows a repetitive process.'),
  Word('iteration','반복','Each iteration takes the same time.'),
  Word('steady','일정한','The pendulum keeps a steady beat.'),
  Word('vibrate','진동하다','Molecules vibrate at a fixed rate.'),
  Word('cycle','주기, 순환','The cycle repeats every second.')]
wB=[Pill('기출 단어 · 2026 수능 36번'),Head([[('연대 ',False),('측정',True)]]),
  Word('radiocarbon','방사성 탄소','Radiocarbon helps date old wood.'),
  Word('decay','붕괴하다','Atoms decay at a steady rate.'),
  Word('molecules','분자들','Molecules are made of atoms.'),
  Word('continuous','계속되는','Decay is a continuous process.'),
  Word('process','과정','Time is measured by a process.')]
make(th,NO,'시계란 무엇인가','output/no12_glass',cover,[wA,wB],PAGES,HL='#DCD2EC')
