# No.20 본성 vs 양육: 아기는 왜 따라 할까 — 새 양식. 컬러칩 25 (#FFB6B9 #FAE3D9 #BBDED6 #61C0BF)
from newfmt import *
th=Theme(base='#17383A',blobs=['#61C0BF','#FFB6B9','#BBDED6'],acc='#FFB6B9',acc_txt='#17383A',soft='#FAE3D9',dim=0.5)
NO='No.20'
cover=[Card([Pill(f'{NO} · 심리'),
  Gap(20),Head(['아기는 배우기 전에',[('따라',True),(' 할 수 있을까?',False)]],size=96),Gap(10),
  Text('타고난 능력과\n배우는 능력 사이',46,bold=True,lh=1.45),
  Gap(24),Stamp('2024 수능 29번 연결',38),Gap(16),
  Text('오늘 읽을 실험\n신생아 모방 (imitation)',34,th.soft,lh=1.45)],pad=64)]
PAGES=[
 ("1977년 앤드루 멜초프와 키스 무어는 《사이언스》에, 태어난 지 12~21일 된 아기가 어른의 얼굴 표정과 손동작을 따라 한다는 연구를 실었다. 이후 논문에서 이들은 아기가 혀 내밀기, 입 벌리기, 입술 내밀기, 손가락 움직임을 모방했다고 정리했다. 연구진은 조건형성이나 선천적 반사로는 이 결과를 설명하기 어렵다고 보았다.\n"
  "⟦갓 태어난 아기도 남의 몸짓에 맞춰 자기 몸을 움직인다는 보고였다.⟧ 그래서 모방은 타고난 능력이라는 증거로 널리 소개되었다.\n"
  "그렇다면 이 결과는 다시 해도 같게 나올까?",
  "출처: Meltzoff & Moore, Science 198 (1977) · 동작 목록은 1983년 후속 논문의 서술(2차 확인)"),
 ("2016년 오스텐브룩 연구진은 《커런트 바이올로지》에서 아기 106명을 생후 1, 3, 6, 9주에 걸쳐 추적했다. 아홉 가지 사회적 동작과 두 가지 비사회적 동작을 보여 주었더니, 아기들은 어느 동작도 따라 하지 않았다. 맞는 동작에도, 다른 동작에도 비슷한 빈도로 반응했다는 것이다.\n"
  "이에 멜초프와 머리 연구진은 2018년 재분석에서 연구 설계에 결함이 있다고 반박하고, 같은 자료에서 혀 내밀기 모방이 모든 연령에 나타난다고 주장했다.\n"
  "⟦같은 현상을 두고 두 연구가 서로 다른 결론을 낸 것이다.⟧ 그렇다면 어느 쪽 결과를 믿어야 할까?",
  "출처: Oostenbroek 외, Current Biology (2016) — 원문 대신 요약·보도 기준(2차) · 반박: Meltzoff 외, Developmental Science (2018)"),
 ("한쪽을 고르는 대신 두 연구의 조건을 나란히 놓고 읽는 것이 답이다. 증거가 엇갈리는 동안에는 ‘타고났다’와 ‘배웠다’를 서둘러 가르지 않는다.\n"
  "2024학년도 수능 29번의 주제는 ‘신생아의 사회적 자극 모방 본능’이다. 이 배경을 알고 읽으면 innate(선천적인), disposition(성향), stimulus(자극), imitate(모방하다), gesture(몸짓)가 한 줄로 이어진다. No.6 감정 전염 편에서 본 것처럼, 사람은 남의 표정과 감정에 쉽게 물든다.\n"
  "⟦타고난 것과 배우는 것을 가르는 일은, 증거를 비교해 읽는 데서 시작한다.⟧",
  "")]
wA=[Pill('기출 단어 · 2024 수능 29번'),Head([[('타고난 ',False),('성향',True)]]),
  Word('innate','선천적인','Some skills may be innate.'),
  Word('disposition','성향','Babies have a social disposition.'),
  Word('stimulus','자극','A face is a strong stimulus.'),
  Word('imitate','모방하다','Babies imitate what they see.')]
wB=[Pill('기출 단어 · 2024 수능 29번'),Head([[('아기의 ',False),('반응',True)]]),
  Word('gesture','몸짓','A small gesture can start imitation.'),
  Word('distress','고통, 괴로움','The baby cried in distress.'),
  Word('orient','향하다','Infants orient toward faces.')]
make(th,NO,'본성 vs 양육','output/no20_glass',cover,[wA,wB],PAGES,HL='#FFD6D8')
