# 추상 개념어 편 C01 justification — 영어지문 세계관 새 양식(표지 + 책 쪽 3 + 키워드 카드)을 개념어용 고정 포맷으로 씀
# 고정 포맷: 표지(글라스) → 책1 막히는 기출 문장과 장면 → 책2 실험과 뜻 → 책3 지문으로 돌아가기 → 키워드 카드(글라스)
# 컬러칩 41 Galactic Blue #04183B · True Blue #2C92E5 · Magenta Pink #ED1F9E
import os,glob
from newfmt import *
th=Theme(base='#04183B',blobs=['#2C92E5','#ED1F9E','#0A2A5C'],acc='#ED1F9E',acc_txt='#FFFFFF',soft='#BFDDF7',dim=0.5)
NO='개념어 01'; CODE='C01-JUST'; OUT=f'output/{CODE}'
cover=[Card([Pill('추상 개념어 01 · 기출 문장에서'),
  Gap(20),Head([[('justification',True)]],size=104),Gap(6),
  Text('단어는 아는데\n왜 뜻이 안 잡힐까?',50,bold=True,lh=1.4),
  Gap(24),Stamp('2026 6월 고1 학평 21번',36),Gap(18),
  Text('오늘 읽을 문장\nWe are in a market for justifications.',34,th.soft,lh=1.45)],pad=64)]
PAGES=[
 ("2026년 6월 고1 학평 21번의 문장이다. ⟦We are in a market for justifications.⟧ ‘우리는 정당화의 시장에 있다.’ 옮길 수는 있는데, 머릿속에 아무 장면도 떠오르지 않는다.\n"
  "장면부터 만들어 보자. 새 휴대폰이 갖고 싶어진 날, 지금 휴대폰의 흠이 갑자기 눈에 들어온다. 앱은 느린 것 같고 배터리는 반나절도 못 가는 것 같다. 저녁이면 부모님께 드릴 말이 정리돼 있다. 인터넷 강의를 들으려면 바꿔야 한다고.\n"
  "거짓말은 아니다. 다만 ⟦마음은 이미 정해졌고, 사실들은 그 마음을 편들도록 골라져 줄을 섰다.⟧ 설마 사람이 정말 이유를 나중에 지어낼까?",
  "출처: 2026년 6월 고1 학평 21번 · 지나쌤 「영어 모의고사 지문 서랍」 개념 글 1번"),
 ("2005년 스웨덴 룬드대학교의 요한손과 홀 연구진이 발표한 ‘선택맹(choice blindness)’ 실험이 있다. 참가자는 두 얼굴 사진 중 더 매력적인 쪽을 골랐다. 연구진은 몰래 사진을 바꿔, 고르지 않은 쪽을 건네며 왜 골랐는지 물었다.\n"
  "대부분은 바뀐 줄 몰랐고, 고르지 않은 얼굴을 보며 이유를 댔다. 바뀐 사진 속 사람만 귀걸이를 했는데 귀걸이가 마음에 들었다고 답하는 식이었다. 일부러 속인 것은 아니다. 내가 골랐다고 믿는 순간 이유가 따라 나온 것이다.\n"
  "⟦이유를 말할 수 있다고 해서, 그 이유 때문에 골랐다고 장담할 수는 없다.⟧ 그렇다면 justification은 나쁜 말일까?",
  "출처: Johansson, Hall 외, Science 310 (2005) · Scientific American, When Free Choice Is an Illusion"),
 ("그렇지 않다. justification은 본래 ‘옳거나 그럴 만하다고 보여 주는 이유’다. 지각한 학생에게 버스 고장은 정당한 justification이다. 다만 결론을 먼저 정하고 받침대를 뒤에서 끼우면 ‘합리화’에 가까워진다.\n"
  "지문도 이 순서로 두 시장을 나눈다. 생각을 견주어(evaluate) 사실에 맞는 것을 믿음의 바탕으로 삼는(form the basis of) 곳이 ‘생각의 시장’이다. 실제의 우리는 이미 믿는 것을 받쳐 줄 말을 골라 담는 ‘정당화의 시장’에 있을 때가 많다.\n"
  "⟦생각의 시장에서는 따져 본 뒤에 믿고, 정당화의 시장에서는 믿은 뒤에 말을 고른다.⟧ 휴대폰을 바꾸고 싶던 그날 저녁, 우리가 서 있던 곳이 정당화의 시장이다.",
  "지문 흐름은 「지문 서랍」 개념 글 기준 · 다음 장에서 키워드 정리")]
words=[[Pill('이 지문의 키워드 · 2026 6월 고1 21번'),Head([[('두 시장',False),(' 읽는 단어',True)]]),
  Word('market for ideas','생각을 견주어 고르는 곳','Science works like a market for ideas.'),
  Word('evaluate','따져 보다','Evaluate the facts before you decide.'),
  Word('form the basis of','~의 바탕이 되다','Facts should form the basis of beliefs.'),
  Word('justification','이미 정한 것을 받쳐 주는 이유','He found a justification after deciding.'),
  Word('shop for','골라 담다, 찾아다니다','We shop for words that agree with us.')]]
for f in glob.glob(OUT+'/*.png'): os.remove(f)
make(th,NO,'추상 개념어 justification',OUT,cover,words,PAGES,HL='#F9C4E4',CHIP='수능 추상 개념어')
# 4-5 파일명 규칙으로 바꾸기: 표지·키워드 gl, 책 쪽 tx
n=len(PAGES)
for p in glob.glob(OUT+'/*att_*.png'):
    k=int(p.rsplit('_',1)[1].split('.')[0])
    kind='tx' if 2<=k<=n+1 else 'gl'
    os.replace(p,f'{OUT}/{CODE}_{kind}_{k:02d}.png')
print(sorted(os.listdir(OUT)))
