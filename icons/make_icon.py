# 프레이머 사이트 아이콘(초록 바탕 흰 고리)과 같은 모양을 크게 다시 그린다. 기준은 180px 원본 실측
import pathlib
from PIL import Image, ImageDraw
here = pathlib.Path(__file__).parent
G = (15, 107, 85, 255); Wt = (255, 255, 255, 255)
def draw(size, rounded):
    S = 4096; k = S / 180
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if rounded: d.rounded_rectangle([0, 0, S - 1, S - 1], radius=int(40 * k), fill=G)
    else: d.rectangle([0, 0, S, S], fill=G)
    c = 89.5 * k; ro = 50 * k; ri = 30 * k
    d.pieslice([c - ro, c - ro, c + ro, c + ro], 90, 360, fill=Wt)
    d.pieslice([c - ri, c - ri, c + ri, c + ri], 0, 360, fill=G)
    dr = 12.75 * k; dx = c + 40 * k; dy = c
    d.ellipse([dx - dr, dy - dr, dx + dr, dy + dr], fill=Wt)
    return im.resize((size, size), Image.LANCZOS)
draw(192, True).save(here / "icon-192.png")
draw(512, True).save(here / "icon-512.png")
draw(512, False).save(here / "maskable-512.png")
draw(180, False).save(here / "apple-touch-icon.png")
