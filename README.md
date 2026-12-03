# 무르무르 일상 만화

무르무르 세계의 악마들과 보내는 평범한 하루. 세로로 스크롤해서 읽는 만화.

보러 가기: https://supersurge091015-lang.github.io/murmur-comic/

## 새 회차 올리기
1. `python3 tools/add_episode.py <완성본.png> epN` 으로 `ep/`에 조각 webp와 썸네일 만들기
2. `tools/murmur.html`의 `EPISODES` 배열에 한 줄 추가
3. `python3 tools/build_site.py .` 로 `index.html` 다시 만들기
4. 커밋하고 push하면 1~2분 뒤 사이트에 반영됨
