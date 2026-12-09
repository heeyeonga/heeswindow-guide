# Hee's window · 수원역 게스트 가이드북

수원역 앞 숙소 **Hee's window** 의 게스트 가이드북입니다.
4개 언어(한국어 · English · 中文 · 日本語)로 제공됩니다.

- 한국어 — https://heeyeonga.github.io/heeswindow-guide/
- English — https://heeyeonga.github.io/heeswindow-guide/en/
- 中文 — https://heeyeonga.github.io/heeswindow-guide/zh/
- 日本語 — https://heeyeonga.github.io/heeswindow-guide/ja/

## 문구 수정 방법

모든 내용은 `build/content.py` 한 파일에 있습니다.
문구를 고친 뒤 `build/` 폴더에서 아래를 실행하면 네 개 언어 페이지가 다시 만들어집니다.

```bash
cd build
python3 build.py
```

- `content.py` — 언어별 문구, 맛집·명소 목록, 네이버 지도 링크, Wi-Fi 이름
- `build.py` — HTML/CSS 생성기 (디자인을 바꿀 때만 수정)

## 배포 방법

GitHub Pages는 **`gh-pages` 브랜치**에서 배포됩니다(주소: https://heeyeonga.github.io/heeswindow-guide/).
수정 후에는 `main`과 `gh-pages` 두 브랜치에 모두 올려 주세요.

```bash
python3 build/build.py          # 문구를 고쳤다면 먼저 실행
cd build && python3 build.py && cd ..
git add -A && git commit -m "문구 수정"
git push origin main
git branch -f gh-pages main && git push origin gh-pages
```

푸시하고 1~2분 뒤 사이트에 반영됩니다.

## 폴더 구조

```
index.html          한국어 (기본)
en/index.html       English
zh/index.html       中文
ja/index.html       日本語
assets/             사진 (hero, 객실 6컷, Wi-Fi QR, 주차 안내 3장)
assets/guide/{en,zh,ja}/   가전·시설 안내 이미지 (언어별)
build/              페이지 생성기
```

안내 이미지(에어컨·세탁기 등)는 언어별로 제작된 그림이라 한국어판이 없습니다.
한국어 페이지에서는 영문 안내판 이미지를 사용하며, 문구로 같은 내용을 설명합니다.
