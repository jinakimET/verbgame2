# No.24 인간 손의 정밀 쥐기 — 새 양식. 컬러칩 38 (#BC164D #FFD0DF #FFE164)
from newfmt import *
th=Theme(base='#4A0A22',blobs=['#BC164D','#FFE164','#2A0613'],acc='#FFE164',acc_txt='#4A0A22',soft='#FFD0DF',dim=0.5)
NO='No.24'
cover=[Card([Pill(f'{NO} · 과학·신체'),
  Gap(20),Head(['엄지와 검지로',[('집는',True),(' 힘의 비밀',False)]],size=100),Gap(10),
  Text('인간 손의\n정밀 쥐기',46,bold=True,lh=1.45),
  Gap(24),Stamp('2025 수능 41번 연결',38),Gap(16),
  Text('오늘 읽을 개념\n정밀 쥐기 (precision grip)',34,th.soft,lh=1.45)],pad=64)]
PAGES=[
 ("1956년 존 네이피어는 《뼈·관절 외과 저널》에 사람 손의 쥐기를 두 가지로 나눈 논문을 실었다. 정밀 쥐기는 엄지와 손가락 끝 사이에 물건을 집는 쥐기이고, 힘 쥐기는 굽힌 손가락과 손바닥 사이에 물건을 움켜쥐는 쥐기이다. 그는 이 두 가지가 손의 쥐기 동작 전체를 포괄한다고 보았다.\n"
  "또 쥐기는 겉모양이 아니라 쓰임에 따라 먼저 나누어야 한다고 제안했다.\n"
  "⟦힘 쥐기는 세게 붙잡는 일에, 정밀 쥐기는 섬세하게 다루는 일에 쓰인다.⟧ 그렇다면 정밀 쥐기는 사람에게만 있는 능력일까?",
  "출처: J. R. Napier, Journal of Bone and Joint Surgery 38-B (1956), 902–913 · 초록과 해설 기준(2차)"),
 ("2013년 메리 마르즈케는 《왕립학회 철학회보 B》 논문에서 사람 손이 돌 도구를 만들고 쓰기에 알맞은 쥐기와 움직임 능력을 갖고 있다는 가설을 검토했다. 그에 따르면 침팬지는 야생이든 사육 상태이든 한 손으로 물건을 세게 정밀하게 쥐는 일이 나타나지 않는다.\n"
  "2015년 연구는 아우스트랄로피테쿠스 아파렌시스가 최초의 석기보다 약 100만 년 앞서 사람과 비슷한 정밀 조작을 했을 수 있다고 추정했다. 다만 이는 논쟁 중인 주장이다.\n"
  "⟦사람 손의 정밀 쥐기는 엄지가 손가락과 마주 닿는 구조 위에서 가능하다.⟧ 그렇다면 이 손은 인류에게 무엇을 가능하게 했을까?",
  "출처: M. Marzke, Phil. Trans. R. Soc. B 368 (2013) 초록 · 2015년 추정 연구는 PubMed 초록 기준(2차)"),
 ("정밀 쥐기가 있으면 작은 물건을 정확하게 집어 정교하게 다룰 수 있다. 돌을 깨고 다듬어 도구를 만드는 일이 그 대표적인 예이다.\n"
  "2025학년도 수능 41번의 주제는 ‘인간 손의 정밀 쥐기’이다. 이 배경을 알고 읽으면 precision(정밀), opposition(맞닿음), fingertip(손끝), primates(영장류), anatomical(해부학적인) 같은 단어가 한 줄로 이어진다.\n"
  "⟦사람의 손끝은 손의 모양보다 손이 할 수 있는 일을 바꾸었다.⟧",
  "")]
wA=[Pill('기출 단어 · 2025 수능 41번'),Head([[('손끝의 ',False),('정밀함',True)]]),
  Word('precision','정밀, 정확','Precision grip needs the thumb.'),
  Word('opposition','맞닿음, 대립','Thumb opposition helps us pinch.'),
  Word('efficient','효율적인','This grip is efficient for small tools.'),
  Word('displacements','이동, 변위','Small displacements are easy to control.'),
  Word('fingertip','손끝','Hold it between the fingertip and thumb.')]
wB=[Pill('기출 단어 · 2025 수능 41번'),Head([[('손의 ',False),('진화',True)]]),
  Word('keystone','핵심, 쐐기돌','The thumb is a keystone of the hand.'),
  Word('subsistence','생계','Tools supported subsistence.'),
  Word('primates','영장류','Primates use their hands to grasp.'),
  Word('anatomical','해부학적인','Anatomical features shape movement.'),
  Word('claws','발톱','Many animals have claws, not fingertips.')]
make(th,NO,'인간 손의 정밀 쥐기','output/no24_glass',cover,[wA,wB],PAGES,HL='#FFE9A0')
