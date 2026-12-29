#!/usr/bin/env python3
"""링크를 공유할 때 나오는 1200×630 그림을 assets/og/에 만든다. macOS와 Google Chrome이 필요하다.

  python3 bin/og_images.py            # 모두
  python3 bin/og_images.py backend    # 하나만

이름과 한 줄 소개는 각 페이지의 h1과 .promise에서 읽지 않고 아래 표에 적는다(그림은 줄바꿈이 중요하다).
화면은 assets/screens/<이름>.jpg를 쓴다. 표나 화면을 바꾼 뒤 다시 돌린다.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PAPER = "#F4F3EF"
WIDE = {"cambinet"}  # 가로 화면 앱. 그림에 휴대폰 테두리가 이미 들어 있다
# 이름: (제목, 한 줄, 아이콘, 화면들, 배경)
ITEMS = {
    "home": ("AppBoong", "여행지 뽑기부터 지하주차장까지,<br>불편 하나에 앱 하나", "", ["pentrip", "parkshot", "underpocket", "frontend"], PAPER),
    "pentrip": ("PenTrip", "어디 갈지 모를 땐,<br>펜을 던져요", "/assets/pentrip-icon.png", ["pentrip"], "#FFF1E6"),
    "parkshot": ("ParkShot", "지하주차장에서도<br>사진 한 장으로 내 차 찾기", "/assets/parkshot-icon.png", ["parkshot"], "#EAE9E1"),
    "underpocket": ("언더포켓", "남이 보면 메모장,<br>나만 여는 금고", "/assets/underpocket-icon.png", ["underpocket"], "#DDE9E4"),
    "cambinet": ("캠비넷", "그 시절 카메라 50대를 아이폰에", "/assets/cambinet-icon.png", ["../cambinet/screen-1"], "#F0E4D6"),
    "develup": ("DevelUp", "AI가 쓴 코드도 판단하는<br>개발 기본기", "/assets/develup-icon.svg", ["develup"], PAPER),
}
for _n, _t, _p, _i in [
    ("backend", "백엔드", "Python 객체 모델부터<br>asyncio, 배포까지", "py"),
    ("server", "서버", "JVM과 Spring,<br>트랜잭션을 순서대로", "java"),
    ("frontend", "프론트엔드", "이벤트 루프와 브라우저를<br>알고 쓰는 React", "js"),
    ("ios", "모바일", "Swift 기본기 위에<br>동시성과 SwiftUI", "swift"),
    ("kotlin", "코틀린", "널 안전성, 코루틴,<br>Compose를 차례로", "kotlin"),
    ("client", "클라이언트", "C#의 GC부터 Unity 렌더링과<br>네트워크 동기화까지", "csharp"),
    ("llm", "AI", "토큰 하나부터 도구 호출,<br>RAG, MCP까지", "llm"),
    ("system", "시스템", "소유권과 수명부터<br>푸는 Rust", "rust"),
    ("embedded", "임베디드", "포인터에서 인터럽트,<br>RTOS, 부트로더까지", "c"),
    ("cs", "기본", "어느 직군에서나 묻는<br>운영체제·네트워크·DB", "cs"),
    ("codingtest", "코테", "투 포인터부터 BFS·DFS,<br>동적 계획법까지", "ct"),
]:
    ITEMS[_n] = ("DevelUp " + _t, _p, "/assets/develup/icon-%s.png" % _i, [_n], PAPER)

CSS = """*{box-sizing:border-box;margin:0}body{width:1200px;height:630px;overflow:hidden;position:relative;
font-family:-apple-system,"Apple SD Gothic Neo",sans-serif;color:#151513;word-break:keep-all;-webkit-font-smoothing:antialiased}
.t{position:absolute;left:72px;top:72px;width:680px}.t img{width:104px;height:104px;border-radius:24px;display:block;margin-bottom:40px}
h1{font-size:76px;line-height:1.1;letter-spacing:-.035em;font-weight:600}p{font-size:42px;line-height:1.35;letter-spacing:-.02em;margin-top:24px;color:#4B4A45}
.p{position:absolute;right:88px;top:64px;width:344px;border:9px solid #151513;border-bottom:0;border-radius:54px 54px 0 0}
/* 가로 화면 앱 */.wide .t{top:56px;width:1056px;display:grid;grid-template-columns:104px 1fr;gap:0 32px;align-items:center}.wide .t img{margin:0}.wide p{grid-column:1/-1;margin-top:20px}.wide .p{right:72px;top:auto;bottom:-96px;width:800px;border:0;border-radius:7%/15%}
.home .t{top:56px;width:1056px}.home h1{font-size:34px;letter-spacing:-.02em}.home p{font-size:58px;line-height:1.2;color:#151513;font-weight:600;letter-spacing:-.035em;margin-top:12px}
.home .r{position:absolute;left:72px;right:72px;top:288px;display:grid;grid-template-columns:repeat(4,1fr);gap:32px}
.home .r img{width:100%;border:7px solid #151513;border-bottom:0;border-radius:42px 42px 0 0}"""


def page(name):
    title, line, icon, screens, bg = ITEMS[name]
    src = lambda p: (ROOT / p.lstrip("/")).as_uri()
    shots = [src("assets/screens/%s.jpg" % s) for s in screens]
    art = '<div class="r">%s</div>' % "".join('<img src="%s">' % s for s in shots) if len(shots) > 1 else '<img class="p" src="%s">' % shots[0]
    head = '<img src="%s">' % src(icon) if icon else ""
    return '<!doctype html><meta charset="utf-8"><style>%s</style><body class="%s" style="background:%s"><div class="t">%s<h1>%s</h1><p>%s</p></div>%s' % (
        CSS, "home" if name == "home" else "wide" if name in WIDE else "", bg, head, title, line, art)


def main():
    names = sys.argv[1:] or list(ITEMS)
    out = ROOT / "assets/og"
    out.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        for name in names:
            html, png = Path(tmp, name + ".html"), Path(tmp, name + ".png")
            html.write_text(page(name), encoding="utf-8")
            subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                            "--user-data-dir=" + tmp + "/profile", "--window-size=1200,630", "--screenshot=" + str(png), html.as_uri()],
                           check=True, stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL, timeout=60)
            subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "82", str(png), "--out", str(out / (name + ".jpg"))],
                           check=True, stdout=subprocess.DEVNULL)
            print(name)


if __name__ == "__main__":
    main()
