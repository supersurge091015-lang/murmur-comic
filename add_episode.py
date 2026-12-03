"""새 회차 이미지를 웹용으로 자르기.
사용: python3 add_episode.py <완성본.png> <epN>
→ viewer/ep/epN_01.webp ... + epN_thumb.webp 생성, 조각 수 출력.
그다음 murmur.html 의 EPISODES 배열에 한 줄 추가 (pages = 출력된 조각 수)."""
import sys, os
from PIL import Image
src, key = sys.argv[1], sys.argv[2]
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ep")
im = Image.open(src).convert("RGB"); w, h = im.size
if w != 1080: im = im.resize((1080, round(h * 1080 / w)), Image.LANCZOS); w, h = im.size
n = 0
for y in range(0, h, 1600):
    n += 1
    im.crop((0, y, w, min(h, y + 1600))).save(f"{out}/{key}_{n:02d}.webp", "WEBP", quality=84, method=6)
im.crop((0, 0, w, min(h, w))).resize((480, 480)).save(f"{out}/{key}_thumb.webp", "WEBP", quality=80)
print(f"{key}: pages={n}")
