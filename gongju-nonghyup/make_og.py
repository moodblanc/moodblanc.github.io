#!/usr/bin/env python3
"""공주농협 공약집 공유 썸네일(og-image.png, 1200x630) 생성."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1200, 630
GREEN = (0, 135, 68)      # #008744
BLUE = (0, 84, 166)       # #0054A6
GOLD = (245, 158, 11)     # #F59E0B
INK = (17, 24, 39)        # #111827
MUTED = (55, 65, 81)      # #374151
WHITE = (255, 255, 255)

FONT = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"


def f(size):
    return ImageFont.truetype(FONT, size)


def bold_text(d, xy, s, font, fill, weight=2, anchor="lt"):
    """Noto Sans CJK KR Regular만 있어 stroke로 볼드 효과를 준다."""
    d.text(xy, s, font=font, fill=fill, anchor=anchor,
           stroke_width=weight, stroke_fill=fill)


img = Image.new("RGB", (W, H), WHITE)
d = ImageDraw.Draw(img)

# ---------------------------------------------------------------- 인물 (오른쪽)
portrait = Image.open("cover-clean.jpg").convert("RGB")
ph = 612
pw = round(portrait.width * ph / portrait.height)
portrait = portrait.resize((pw, ph), Image.LANCZOS)
portrait = portrait.filter(ImageFilter.UnsharpMask(radius=2, percent=90, threshold=2)).convert("RGBA")
# 왼쪽 가장자리를 흰 배경에 부드럽게 녹인다 (어깨가 칼같이 잘린 느낌 제거)
feather = 70
mask = Image.new("L", (pw, ph), 255)
md = ImageDraw.Draw(mask)
for x in range(feather):
    md.line([(x, 0), (x, ph)], fill=round(255 * (x / feather) ** 0.85))
portrait.putalpha(mask)
px = W - pw - 18
py = H - ph
img.paste(portrait, (px, py), portrait)

d = ImageDraw.Draw(img)

# ---------------------------------------------------------------- 텍스트 (왼쪽)
L = 82

# kicker
d.rounded_rectangle((L, 92, L + 7, 140), radius=3, fill=GOLD)
bold_text(d, (L + 26, 90), "오직 공주농협", f(44), GREEN, weight=1)

# main title
bold_text(d, (L - 4, 158), "공주농협", f(104), INK, weight=3)
bold_text(d, (L - 4, 276), "공약집", f(104), GREEN, weight=3)

# 후보 배지 (기호 1 정상혁)
badge_f = f(40)
parts = [("기호", 12), ("1", 14), ("정상혁", 0)]
stroke = 1
widths = [d.textbbox((0, 0), t, font=badge_f, stroke_width=stroke)[2] for t, _ in parts]
bw = sum(widths) + sum(g for _, g in parts)
pad_x, py0, ph0 = 30, 408, 70
d.rounded_rectangle((L, py0, L + bw + pad_x * 2, py0 + ph0), radius=ph0 // 2, fill=GREEN)
bb = d.textbbox((0, 0), "기호1정상혁", font=badge_f, stroke_width=stroke)
ty = py0 + (ph0 - (bb[3] - bb[1])) // 2 - bb[1]
bx = L + pad_x
for (t, gap), w in zip(parts, widths):
    bold_text(d, (bx, ty), t, badge_f, WHITE, weight=stroke)
    bx += w + gap

# caption
cap_f = f(31)
cap = "큰 글씨로 넘겨 보는 모바일 책자"
cb = d.textbbox((0, 0), cap, font=cap_f, stroke_width=1)
bold_text(d, (L + 2, 508), cap, cap_f, MUTED, weight=1)

# ---------------------------------------------------------------- 하단 컬러 바
bar_y = H - 14
bar_h = 14
bar = Image.new("RGB", (W, bar_h))
bd = ImageDraw.Draw(bar)
for x in range(W):
    t = x / (W - 1)
    if t < 0.72:
        u = t / 0.72
        c = tuple(round(GREEN[i] + (BLUE[i] - GREEN[i]) * u) for i in range(3))
    else:
        c = GOLD
    bd.line([(x, 0), (x, bar_h)], fill=c)
img.paste(bar, (0, bar_y))

# 하단 바 위 얇은 골드 라인 (왼쪽 강조)
d = ImageDraw.Draw(img)
d.rectangle((0, bar_y - 4, 210, bar_y - 2), fill=GOLD)

img.save("og-image.png", optimize=True)
print("saved", img.size)
