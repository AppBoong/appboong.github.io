#!/usr/bin/env python3
"""App Store에 올라간 버전과 날짜를 사이트에 옮긴다. 앱을 출시한 뒤에 돌린다.

  python3 bin/update_versions.py           # 고친다
  python3 bin/update_versions.py --check   # 고치지 않고 다른 곳만 알린다 (다르면 종료 코드 1)

바꾸는 곳: 메인(작업노트, 앱 버전, DevelUp 표), 앱 소개 페이지, /develup/ 목록, llms.txt,
고친 페이지의 '마지막 업데이트'와 sitemap.xml의 lastmod. 첫 출시일은 사이트에 적힌 값을 그대로 둔다.
"""
import json
import re
import sys
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KST = timezone(timedelta(hours=9))
LOOKUP = "https://itunes.apple.com/lookup?id=1516136296&entity=software&country=kr&limit=200"
# App Store ID: (이름, 페이지, 아이콘)
APPS = {
    6818127558: ("PenTrip", "pentrip", "/assets/pentrip-icon.png"),
    6813750141: ("ParkShot", "parkshot", "/assets/parkshot-icon.png"),
    6841391355: ("언더포켓", "underpocket", "/assets/underpocket-icon.png"),
    6852449288: ("캠비넷", "cambinet", "/assets/cambinet-icon.png"),
    6840980829: ("백엔드", "develup/backend", "/assets/develup/icon-py.png"),
    6841515546: ("LLM", "develup/llm", "/assets/develup/icon-llm.png"),
    6842347266: ("서버", "develup/server", "/assets/develup/icon-java.png"),
    6842736523: ("프론트엔드", "develup/frontend", "/assets/develup/icon-js.png"),
    6839961903: ("모바일", "develup/ios", "/assets/develup/icon-swift.png"),
    6844862041: ("기본", "develup/cs", "/assets/develup/icon-cs.png"),
    6841912177: ("코테", "develup/codingtest", "/assets/develup/icon-ct.png"),
    6846869440: ("시스템", "develup/system", "/assets/develup/icon-rust.png"),
    6846905246: ("임베디드", "develup/embedded", "/assets/develup/icon-c.png"),
    6846916444: ("클라이언트", "develup/client", "/assets/develup/icon-csharp.png"),
    6847421824: ("코틀린", "develup/kotlin", "/assets/develup/icon-kotlin.png"),
}
VER = r"\d+\.\d+(?:\.\d+)?"
DATE = r"\d{4}-\d\d-\d\d"
LOG_ROWS = 7


def kst(stamp):
    return datetime.fromisoformat(stamp.replace("Z", "+00:00")).astimezone(KST).strftime("%Y-%m-%d")


def store():
    with urllib.request.urlopen(LOOKUP, timeout=30) as r:
        found = {a["trackId"]: a for a in json.load(r)["results"] if a.get("wrapperType") == "software"}
    for i in found.keys() - APPS.keys():
        print("표에 없는 앱: %s (%s). APPS에 추가하세요." % (found[i]["trackName"], i), file=sys.stderr)
    missing = [APPS[i][0] for i in APPS if i not in found]
    if missing:
        sys.exit("App Store에서 못 찾은 앱: %s. 아무것도 고치지 않았습니다." % ", ".join(missing))
    return {i: (found[i]["version"], kst(found[i]["currentVersionReleaseDate"])) for i in APPS}


def sub1(pattern, new, text, where):
    """정확히 한 곳만 바꾼다. 페이지 모양이 바뀌어 못 찾으면 멈춘다."""
    text, n = re.subn(pattern, new, text, flags=re.S)
    if n != 1:
        sys.exit("%s: 버전 자리를 %d곳 찾았습니다(1곳이어야 함). 아무것도 고치지 않았습니다." % (where, n))
    return text


def log_rows(live, first):
    """작업노트: 앱마다 지금 버전이 나온 날과 첫 출시일. 같은 날의 DevelUp 앱은 한 줄로 묶는다."""
    groups = {}
    for i, (name, page, icon) in APPS.items():
        ver, day = live[i]
        dev = page.startswith("develup/")
        events = [(first[i], "첫 출시", None)]
        if day > first[i]:
            events.append((day, "업데이트", ver))
        for d, kind, v in events:
            groups.setdefault((d, kind, "develup" if dev else page), []).append((name, v, icon))
    rows = []
    for (d, kind, family), apps in sorted(groups.items(), key=lambda g: (g[0][0], g[0][1] == "업데이트"), reverse=True):
        names = [a[0] for a in apps]
        title, icon = names[0], apps[0][2]
        if family == "develup":
            title = "DevelUp " + ("·".join(names) if len(names) < 3 else "앱 %d개" % len(names))
            icon = icon if len(names) == 1 else "/assets/develup-icon.svg"
        ver = apps[0][1] + " " if len(apps) == 1 and apps[0][1] else ""
        rows.append('      <li><time datetime="%s">%s</time><img src="%s" alt="" width="20" height="20">'
                    "<span><b>%s</b><i>%s%s</i></span></li>" % (d, d[5:], icon, title, ver, kind))
    return "\n".join(rows[:LOG_ROWS])


def main():
    check = "--check" in sys.argv[1:]
    today = datetime.now(KST).strftime("%Y-%m-%d")
    live = store()
    old, new = {}, {}

    def load(rel):
        old[rel] = new[rel] = (ROOT / rel).read_text(encoding="utf-8")

    for rel in ["index.html", "develup/index.html", "llms.txt"] + [a[1] + "/index.html" for a in APPS.values()]:
        load(rel)

    first = {}
    for i, (name, page, _) in APPS.items():
        ver, day = live[i]
        rel = page + "/index.html"
        own = r'(<p class="ver[^>]*>v)' + VER
        first[i] = re.search(r'<p class="ver.*?첫 출시 (?:<time[^>]*>)?(%s)' % DATE, new[rel], re.S)[1]
        if page.startswith("develup/"):
            new[rel] = sub1(own, r"\g<1>" + ver, new[rel], rel)
            new[rel] = re.sub(r'("softwareVersion": ")%s' % VER, r"\g<1>" + ver, new[rel])
            new[rel] = re.sub(r"(<td>)%s( \(%s 출시\))" % (VER, DATE), r"\g<1>%s\g<2>" % ver, new[rel])
            new["develup/index.html"] = sub1(
                own + r'((?:(?!</article>).)*?/id%d\b)' % i, r"\g<1>%s\g<2>" % ver, new["develup/index.html"], "develup/index.html " + name)
            new["index.html"] = sub1(
                r'(<a href="/%s/">(?:(?!</tr>).)*?<td class="v">)%s' % (page, VER), r"\g<1>" + ver, new["index.html"], "index.html " + name)
        else:
            dated = own + r" · %s( 업데이트" % DATE
            new[rel] = sub1(dated + ")", r"\g<1>%s · %s\g<2>" % (ver, day), new[rel], rel)
            new["index.html"] = sub1(
                dated + r"(?:(?!</article>).)*?/id%d\b)" % i, r"\g<1>%s · %s\g<2>" % (ver, day), new["index.html"], "index.html " + name)
        new["llms.txt"] = re.sub(r"(?m)^(.*?출시, )%s(,.*/id%d\b)" % (VER, i), r"\g<1>%s\g<2>" % ver, new["llms.txt"])

    dev_day = max(live[i][1] for i in APPS if APPS[i][1].startswith("develup/"))
    home = sub1(r"(앱 \d+개 · )%s( 업데이트)" % DATE, r"\g<1>%s\g<2>" % dev_day, new["index.html"], "index.html DevelUp")
    new["index.html"] = sub1(r"(<!-- log -->\n).*?(\n\s*<!-- /log -->)",
                             lambda m: m[1] + log_rows(live, first) + m[2], home, "index.html 작업노트")

    changed = [r for r in new if new[r] != old[r]]
    if check:
        print("다른 곳: " + ", ".join(changed) if changed else "사이트와 App Store가 같습니다.")
        return 1 if changed else 0

    sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    for rel in changed:
        new[rel] = re.sub(r"(마지막 업데이트:? (?:<time datetime=\")?|Last updated: )%s(\">%s)?" % (DATE, DATE),
                          lambda m: m[1] + today + ('">' + today if m[2] else ""), new[rel])
        url = "https://appboong.github.io/" + rel.replace("index.html", "")
        sitemap = re.sub(r"(<loc>%s</loc><lastmod>)%s" % (re.escape(url), DATE), r"\g<1>" + today, sitemap)
    new["index.html"] = sub1(r"(App Store 기준 · )%s" % DATE, r"\g<1>" + today, new["index.html"], "index.html 기준일")

    for rel in new:
        if new[rel] != old[rel]:
            (ROOT / rel).write_text(new[rel], encoding="utf-8")
    (ROOT / "sitemap.xml").write_text(sitemap, encoding="utf-8")
    print("고친 파일 %d개: %s" % (len(changed), ", ".join(changed)) if changed else "사이트와 App Store가 같습니다.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
