"""viewer/murmur.html → 공개 사이트 폴더(index.html + ep/) 만들기.
사용: python3 build_site.py <출력폴더>"""
import sys, os, shutil, re
here = os.path.dirname(os.path.abspath(__file__)); viewer = os.path.join(here, "..")
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
SITE = "https://supersurge091015-lang.github.io/murmur-comic/"
body = open(os.path.join(viewer, "murmur.html"), encoding="utf-8").read()
body = re.sub(r'<meta name="claude:viewport-fit-sides"[^>]*>\n?', "", body)
desc = "무르무르 세계의 악마들과 보내는 평범한 하루. 세로로 스크롤해서 읽는 만화."
ep = sorted(f for f in os.listdir(os.path.join(viewer, "ep")) if f.endswith("_thumb.webp"))[-1]
head = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="description" content="{desc}">
<meta property="og:title" content="무르무르 일상 만화">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}">
<meta property="og:image" content="{SITE}ep/og.jpg">
<meta name="twitter:card" content="summary">
<style>:root{{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}}body{{margin:0}}img{{max-width:100%}}[hidden]{{display:none!important}}</style>
'''
html = head + body.replace("<title>", "<title>", 1)
# move everything up to the first <div into head, rest into body
i = html.index('<div id="library"')
html = html[:i] + "</head>\n<body>\n" + html[i:] + "\n</body>\n</html>\n"
open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(html)
shutil.copytree(os.path.join(viewer, "ep"), os.path.join(out, "ep"), dirs_exist_ok=True)
from PIL import Image
Image.open(os.path.join(viewer, "ep", ep)).convert("RGB").save(os.path.join(out, "ep", "og.jpg"), quality=85)
open(os.path.join(out, ".nojekyll"), "w").close()
print("built", out)
