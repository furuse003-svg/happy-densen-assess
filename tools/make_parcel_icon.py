"""宅配用の段ボール箱アイコン icon-parcel.png を作る（2026-12-01）。
icon-delivery.png の黄色い円枠と背景をそのまま使い、中のトラックを消して箱の絵を描く。"""
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
src = Image.open(ROOT / "assess/img/icon-delivery.png").convert("RGB")
S = 8  # 拡大して描いてから縮小（輪郭をなめらかにする）
W, H = src.size
big = src.resize((W * S, H * S), Image.LANCZOS)
d = ImageDraw.Draw(big)
bg = (9, 13, 24)
yellow = (236, 242, 88)
cx, cy = 30.5 * S, 31 * S
r = 24.5 * S
d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=bg)  # トラックを消す

# 箱（正面＋上面の斜め）
def p(x, y):
    return (x * S, y * S)
front = [p(17, 26), p(37, 26), p(37, 45), p(17, 45)]
top = [p(17, 26), p(23, 19), p(43, 19), p(37, 26)]
side = [p(37, 26), p(43, 19), p(43, 38), p(37, 45)]
for poly in (front, top, side):
    d.polygon(poly, fill=yellow)
lw = int(1.4 * S)
d.line([p(37, 26), p(37, 45)], fill=bg, width=lw)        # 正面と側面の境
d.line([p(17, 26), p(37, 26), p(43, 19)], fill=bg, width=lw)  # 上面との境
d.polygon([p(25, 26), p(31, 19), p(35, 19), p(29, 26)], fill=bg)  # 上面のテープ
d.rectangle((25 * S, 26 * S, 29 * S, 33 * S), fill=bg)            # 正面のテープ
d.rectangle((20 * S, 39 * S, 26 * S, 41.5 * S), fill=bg)          # 伝票

out = big.resize((W, H), Image.LANCZOS)
out.save(ROOT / "assess/img/icon-parcel.png", optimize=True)
print("wrote assess/img/icon-parcel.png", out.size)
