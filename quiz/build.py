"""quiz/sets.json + quiz/src.html -> quiz/index.html (글꼴·병아리를 한 파일에 담는다)
실행: pip install fonttools brotli pillow numpy && python3 quiz/build.py"""
import base64, io, json, pathlib
import numpy as np
from PIL import Image
from fontTools import subset
from fontTools.ttLib import TTFont

Q = pathlib.Path(__file__).parent; A = Q.parent / 'assets'
src = (Q / 'src.html').read_text(); sets = json.loads((Q / 'sets.json').read_text())

for s in sets:
    for q in s['q']:
        assert q['en'].count('___') == 1 and len(q['opts']) == 3 and 0 <= q['ans'] < 3, (s['no'], q['en'])

chars = ''.join(sorted(set(src + json.dumps(sets, ensure_ascii=False)) | set(map(chr, range(32, 127)))))
def face(name, file, weight):
    f = TTFont(A / 'fonts' / file); o = subset.Options(); o.flavor = 'woff2'
    s = subset.Subsetter(o); s.populate(text=chars); s.subset(f)
    b = io.BytesIO(); f.flavor = 'woff2'; f.save(b)
    return f"@font-face{{font-family:{name};font-weight:{weight};src:url(data:font/woff2;base64,{base64.b64encode(b.getvalue()).decode()})}}"
fonts = '\n'.join([face('PL', 'Paperlogy-4Regular.ttf', 400), face('PL', 'Paperlogy-6SemiBold.ttf', 600),
                   face('PL', 'Paperlogy-8ExtraBold.ttf', 800), face('PF', 'pinkfong/Bold.ttf', 400),
                   face('NB', 'hakgyo/NadeuriB.ttf', 400)])

# 카드와 같은 타원 마스크로 배경을 부드럽게 지운다
im = Image.open(A / 'character/chick.png').convert('RGB'); w, h = im.size
y, x = np.mgrid[0:h, 0:w]; r = np.hypot((x - w / 2) / (w / 2), (y - h / 2) / (h / 2))
im.putalpha(Image.fromarray((np.clip((1 - r) / .38, 0, 1) * 255).astype('uint8')))
b = io.BytesIO(); im.save(b, 'WEBP', quality=88)
chick = 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()

out = src.replace('/*FONTS*/', fonts).replace('/*SETS*/', json.dumps(sets, ensure_ascii=False)).replace('/*CHICK*/', chick)
(Q / 'index.html').write_text(out); print('quiz/index.html', len(out) // 1024, 'KB')
