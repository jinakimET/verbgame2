#!/usr/bin/env python3
"""지나쌤 발행물 리더보드 PDF 생성기.

python3 readerboard/build.py            새로 꽉 찬 장만 PDF로 추가
python3 readerboard/build.py --no-fetch 원격을 새로 받지 않고 실행
python3 readerboard/build.py --rebuild  장부 순서는 그대로, 모든 PDF를 다시 그림
"""
import argparse, io, json, os, re, subprocess, sys
from PIL import Image, ImageChops, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_BG = os.path.dirname(HERE)
REPO_NEWS = os.environ.get("VERBGAME_DIR") or os.path.join(os.path.dirname(REPO_BG), "verbgame")
NEWS_URL = "https://github.com/jinakimET/verbgame"
DPI = 300
FONT_DIR = "/usr/share/fonts/opentype/noto/"


def mm(v):
    return round(v * DPI / 25.4)


def git(repo, *args, binary=False):
    out = subprocess.run(["git", "-C", repo, "-c", "core.quotepath=off", *args],
                         check=True, capture_output=True).stdout
    return out if binary else out.decode()


def branches(repo):
    refs = git(repo, "for-each-ref", "--format=%(refname:short)", "refs/remotes/origin").split()
    return [r for r in refs if r not in ("origin", "origin/HEAD", "origin/readerboard")]


def ls(repo, ref, path):
    return git(repo, "ls-tree", "-r", "--name-only", ref, "--", path).splitlines()


def slide_no(path):
    nums = re.findall(r"\d+", os.path.basename(path))
    return int(nums[-1]) if nums else 0


def keep_newest(found, key, repo, ref, folder, files, sig_paths):
    """같은 편이 여러 브랜치에 있으면 그 폴더를 가장 최근에 고친 것을 쓴다."""
    when = int(git(repo, "log", "-1", "--format=%ct", ref, "--", *sig_paths).strip() or 0)
    if key not in found or when > found[key]["when"]:
        sig = " ".join(git(repo, "rev-parse", f"{ref}:{p}").strip()[:10] for p in sig_paths)
        found[key] = dict(key=key, when=when, repo=repo, ref=ref, folder=folder, files=files, sig=sig)


# 폴더 이름 -> (정렬 순서, 키, 표시 번호). 새 형식의 폴더가 생기면 여기에 한 줄 추가한다.
BG_RULES = [
    (r"output/no(\d+)_glass", 0, "no{:02d}", "No.{}"),
    (r"final/(\d+)-[A-Z]+", 0, "no{:02d}", "No.{}"),
    (r"output/bonus(\d+)_(?:glass|critic_page|human_authored)", 1, "bonus{}", "번외 {}"),
    (r"output/gaenyeom_bonus(\d+)_\w+", 2, "gae{}", "개념 번외 {}"),
    (r"output/C(\d+)-[A-Z]+", 3, "c{:02d}", "개념어 {}"),
    (r"output/no(\d+)_neo", 4, "neo{:02d}", "수준별 No.{}"),
]


def find_background():
    found = {}
    for ref in branches(REPO_BG):
        folders = {}
        for p in ls(REPO_BG, ref, "jina-carousel"):
            if p.lower().endswith(".png"):
                folders.setdefault(os.path.dirname(p), []).append(p)
        for folder, files in folders.items():
            short = folder.removeprefix("jina-carousel/")
            for pattern, group, key, label in BG_RULES:
                m = re.fullmatch(pattern, short)
                if m:
                    n = int(m.group(1))
                    k = key.format(n)
                    keep_newest(found, k, REPO_BG, ref, folder, sorted(files, key=slide_no), [folder])
                    if found[k]["folder"] == folder:
                        found[k].update(order=[group, n], label=label.format(n))
                    break
            else:
                if not short.startswith("output/bonus03_critic"):
                    print("주의: 분류 규칙에 없는 폴더", ref, folder, file=sys.stderr)
    return found


def find_bento():
    """줌인 영상(mp4)까지 만들어진 벤토 카드만 센다."""
    found = {}
    for ref in branches(REPO_NEWS):
        paths = set(ls(REPO_NEWS, ref, "content"))
        for p in paths:
            m = re.fullmatch(r"(content/([^/]+))/04_zoom_reels/zoom_card_(\d+)\.mp4", p)
            if not m:
                continue
            base, episode, n = m.group(1), m.group(2), int(m.group(3))
            card = f"{base}/02_bento/card_{n:02d}.png"
            if card not in paths:
                print("주의: 카드 PNG 없음", ref, p, file=sys.stderr)
                continue
            key = f"{episode}#{n:02d}"
            keep_newest(found, key, REPO_NEWS, ref, base, [card], [card])
            if found[key]["ref"] == ref:
                found[key].update(order=[episode, n], label=f"{episode[5:10]}  #{n:02d}")
    return found


def font(size_pt, bold=False):
    name = "NotoSansCJK-Bold.ttc" if bold else "NotoSansCJK-Regular.ttc"
    return ImageFont.truetype(FONT_DIR + name, round(size_pt * DPI / 72), index=1)


def load(item, path):
    return Image.open(io.BytesIO(git(item["repo"], "show", f"{item['ref']}:{path}", binary=True))).convert("RGB")


def trim(im):
    """세로 9:16 카드의 위아래 빈 바탕을 잘라 크게 보이게 한다."""
    diff = ImageChops.difference(im, Image.new("RGB", im.size, im.getpixel((2, 2)))).convert("L")
    box = diff.point(lambda v: 255 if v > 12 else 0).getbbox()
    if not box:
        return im
    pad = 24
    return im.crop((max(box[0] - pad, 0), max(box[1] - pad, 0),
                    min(box[2] + pad, im.width), min(box[3] + pad, im.height)))


def paste_fit(page, im, x, y, w, h):
    s = min(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    px, py = x + (w - im.width) // 2, y + (h - im.height) // 2
    page.paste(im, (px, py))
    ImageDraw.Draw(page).rectangle([px, py, px + im.width, py + im.height], outline="#999999")


def wrap(draw, text, f, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=f) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    return lines + [cur]


def header(draw, width, title, page_no):
    draw.text((mm(6), mm(4)), title, font=font(11, True), fill="#1a1a1a")
    draw.text((width - mm(6), mm(4)), f"{page_no}쪽  ·  지나쌤영어 @jina.ssam_english",
              font=font(9), fill="#444444", anchor="ra")
    draw.line([mm(6), mm(11), width - mm(6), mm(11)], fill="#1a1a1a", width=3)


def page_background(items, titles, page_no):
    """A4 가로. 한 줄 = 한 편(앞 5장), 4줄."""
    W, H = mm(297), mm(210)
    page = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(page)
    header(d, W, "영어 배경지식 캐러셀 리더보드", page_no)
    rows, cols, gap, label_w = 4, 5, mm(2), mm(48)
    row_h = (H - mm(13) - mm(5) - gap * (rows - 1)) // rows
    cell_w = row_h * 3 // 4
    x0 = (W - (label_w + cols * cell_w + (cols - 1) * gap)) // 2
    for r, it in enumerate(items):
        y = mm(13) + r * (row_h + gap)
        d.text((x0, y + mm(2)), it["label"], font=font(16, True), fill="#1a1a1a")
        for i, line in enumerate(wrap(d, titles.get(it["key"], ""), font(10), label_w - mm(4))):
            d.text((x0, y + mm(11) + i * mm(5)), line, font=font(10), fill="#333333")
        d.text((x0, y + row_h - mm(6)), f"전체 {len(it['files'])}장", font=font(8), fill="#666666")
        for c, path in enumerate(it["files"][:cols]):
            paste_fit(page, load(it, path), x0 + label_w + c * (cell_w + gap), y, cell_w, row_h)
    return page


def page_bento(items, titles, page_no):
    """A4 세로. 가로 4 x 세로 5 = 20장."""
    W, H = mm(210), mm(297)
    page = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(page)
    header(d, W, "뉴스 표현 벤토 줌 리더보드", page_no)
    cols, rows, gap, cap = 4, 5, mm(2.5), mm(4)
    cw = (W - mm(12) - gap * (cols - 1)) // cols
    ch = (H - mm(13) - mm(5) - gap * (rows - 1)) // rows
    for i, it in enumerate(items):
        x = mm(6) + (i % cols) * (cw + gap)
        y = mm(13) + (i // cols) * (ch + gap)
        d.text((x + cw // 2, y), it["label"], font=font(8, True), fill="#1a1a1a", anchor="ma")
        paste_fit(page, trim(load(it, it["files"][0])), x, y + cap, cw, ch - cap)
    return page


BOARDS = {
    "background": dict(find=find_background, per_page=4, draw=page_background, unit="편"),
    "bento": dict(find=find_bento, per_page=20, draw=page_bento, unit="장"),
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-fetch", action="store_true")
    ap.add_argument("--rebuild", action="store_true")
    args = ap.parse_args()
    if not os.path.isdir(REPO_NEWS):
        subprocess.run(["git", "clone", "-q", NEWS_URL, REPO_NEWS], check=True)
    if not args.no_fetch:
        for repo in (REPO_BG, REPO_NEWS):
            git(repo, "fetch", "-q", "--prune", "origin")

    titles = json.load(open(os.path.join(HERE, "titles.json"), encoding="utf-8"))
    ledger_path = os.path.join(HERE, "ledger.json")
    ledger = json.load(open(ledger_path, encoding="utf-8")) if os.path.exists(ledger_path) else {}
    report = ["# 리더보드 현황", ""]

    for name, board in BOARDS.items():
        found = board["find"]()
        n = board["per_page"]
        pages = ledger.setdefault(name, [])  # 이미 인쇄한 장은 순서를 바꾸지 않는다
        placed = {e["key"] for p in pages for e in p}
        new = sorted((v for k, v in found.items() if k not in placed), key=lambda v: v["order"])
        first_new = len(pages)
        while len(new) >= n:
            pages.append([dict(key=v["key"], sig=v["sig"]) for v in new[:n]])
            new = new[n:]

        out = os.path.join(HERE, "pdf", name)
        os.makedirs(out, exist_ok=True)
        changed, made = [], []
        for i, entries in enumerate(pages):
            path = os.path.join(out, f"{name}_{i + 1:03d}.pdf")
            missing = [e["key"] for e in entries if e["key"] not in found]
            changed += [f"{e['key']} ({i + 1}쪽)" for e in entries
                        if e["key"] in found and found[e["key"]]["sig"] != e["sig"]]
            if os.path.exists(path) and not args.rebuild:
                continue
            if missing:
                print("주의: 원본이 사라져 건너뜀", path, missing, file=sys.stderr)
                continue
            img = board["draw"]([found[e["key"]] for e in entries], titles, i + 1)
            img.save(path, "PDF", resolution=DPI, quality=88)
            for e in entries:
                e["sig"] = found[e["key"]]["sig"]
            made.append(os.path.basename(path))
        if args.rebuild:
            changed = []

        unit = board["unit"]
        report += [f"## {name}",
                   f"- 모은 것: {len(found)}{unit} / 완성된 장: {len(pages)}쪽",
                   f"- 이번에 새로 만든 PDF: {', '.join(made) or '없음'}",
                   f"- 다음 장 대기: {len(new)}{unit} (장이 차려면 {n - len(new)}{unit} 더)",
                   "  - " + (", ".join(v["label"] for v in new) or "없음"),
                   f"- 인쇄한 뒤에 원본이 수정된 것: {', '.join(changed) or '없음'}", ""]
        print(name, len(found), "pages", len(pages), "new", len(pages) - first_new, "pending", len(new))

    json.dump(ledger, open(ledger_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(os.path.join(HERE, "STATUS.md"), "w", encoding="utf-8").write("\n".join(report))


if __name__ == "__main__":
    main()
