# appboong.github.io

AppBoong 앱들이 함께 쓰는 정적 사이트. 서버 코드는 없다.

- `/.well-known/apple-app-site-association`: iOS Universal Links. 앱마다 `details`에 항목 하나(`TEAMID.bundle.id` + 담당 경로)를 추가한다.
- `/.well-known/assetlinks.json`: Android App Links. 앱마다 패키지명과 Play 앱 서명 SHA-256 지문을 추가한다(Play Console 등록 후).
- `/<app>/`: 앱 소개, `privacy.html`(개인정보처리방침), `support.html`(지원·FAQ), 링크 랜딩 페이지. 정책·지원 페이지는 ko/en 두 블록이고 `assets/lang-switch.js`로 언어를 바꿔 볼 수 있다. ASC의 개인정보처리방침·지원 URL과 앱 안 링크가 이 주소를 가리킨다.
- `.nojekyll`: `.well-known` 폴더를 게시하기 위해 필요하다.
- `/assets/apps.css`·`apps.js`: 메인과 출시된 앱 소개 페이지(PenTrip·ParkShot·언더포켓·캠비넷)가 같이 쓰는 레이아웃(구성은 `/develup/`을 따름). 각 페이지는 `<style>`의 `:root`에 앱 색만 정한다. 스크린샷은 `/assets/<app>/shot-N.jpg`(App Store 스크린샷 600px).

- `bin/update_versions.py`: App Store의 버전과 날짜를 메인, 앱 소개, `llms.txt`, `sitemap.xml`에 옮긴다. 앱을 출시할 때마다 돌린다(`--check`는 확인만). 새 앱은 스크립트의 `APPS`에도 추가한다.
- `/assets/develup/from.js`: App Store 링크에 유입 표시(`pt`, `ct`)를 붙인다. 메인과 모든 앱 소개 페이지가 쓴다.

- `bin/og_images.py`: 링크를 공유할 때 나오는 1200×630 그림을 `assets/og/`에 만든다. 앱 이름, 한 줄 소개, `assets/screens/`의 화면을 바꾼 뒤 돌린다.
- `/assets/menu.js`, `/assets/menu.css`: 휴대폰 메뉴. 머리말에 `nav`가 있는 페이지는 둘 다 넣는다.

새 앱 추가: `/<app>/` 폴더를 만들고, 두 인증 파일에 경로를 겹치지 않게 등록한 뒤 `index.html` 목록에 카드를 추가한다.

| 앱 | 경로 | iOS appID | Android |
|---|---|---|---|
| PenTrip | `/pentrip/c/*` | `MU569YV3Y3.com.appboong.pentrip` | 출시 후 추가 |
| ParkShot | `/parkshot/` (유니버설 링크 없음 — 앱은 `parkshot://` 스킴만 사용, AASA 항목 없음) | `MU569YV3Y3.com.Appboong.ParkShot` | 없음(iOS 전용) |
| GreenCheck | `/greencheck/` (유니버설 링크 없음 — 앱은 `greencheck://` 스킴만 사용, AASA 항목 없음). 이용약관은 Apple 표준 EULA. 아이콘은 임시(최종 아트 승인 후 교체) | `MU569YV3Y3.com.appboong.greencheck` | 없음(iOS 전용) |
| 네일내일 | `/couplequest/` (저장소 이름은 CoupleQuest. 유니버설 링크 없음, 앱은 `couplequest://` 스킴만 사용). 이용약관은 자체 페이지 + iOS는 Apple 표준 EULA 우선. 앱 안의 약관·개인정보처리방침 링크가 이 주소를 가리킨다 | `MU569YV3Y3.com.appboong.couplequest` | 출시 후 추가 |
| 무해 Aloof | `/aloof/` (앱 저장소 이름은 NoCare. 유니버설 링크 없음, AASA 항목 없음). 지금은 `privacy.html`과 `support.html`만 있고, 소개 페이지와 `index.html` 카드, `sitemap.xml`은 출시할 때 추가. 이용약관은 Apple 표준 EULA. 앱에 개인정보를 수집하는 기능이 생기면 처리방침부터 고친다 | `MU569YV3Y3.com.appboong.nocare` | 출시 후 추가 |
| Cambinet | `/cambinet/` (앱 저장소 이름은 CameraFilter. 유니버설 링크 없음, AASA 항목 없음). 가로 화면 앱이라 화면 그림이 `/assets/cambinet/screen-N.jpg`(휴대폰 테두리까지 자른 것)와 `shot-N.jpg`(App Store 스크린샷)로 나뉜다. 이용약관은 Apple 표준 EULA. 모으는 정보가 달라지면 처리방침부터 고친다 | `MU569YV3Y3.com.Appboong.Cambinet` | 없음(iOS 전용) |
| 앱 외출증 App Hall Pass | `/apphallpass/` (앱 저장소 이름은 WriteLock. 유니버설 링크 없음, AASA 항목 없음). 지금은 `privacy.html`과 `support.html`만 있고, 소개 페이지와 `index.html` 카드, `sitemap.xml`은 출시할 때 추가. 이용약관은 Apple 표준 EULA. 앱에 개인정보를 수집하는 기능이 생기면 처리방침부터 고친다 | `MU569YV3Y3.com.appboong.apphallpass` | 없음(iOS 전용) |
| DevelUp (시리즈) | `/develup/` 하나를 시리즈의 모든 앱(iOS·Android, 분야별)이 같이 쓴다. 정책이 앱마다 달라지면 그 앱 내용을 같은 페이지에 따로 적고, 크게 다르면 `/develup/<앱>/`으로 나눈다. 유니버설 링크 없음(앱은 `develup-*://` 스킴만). 이용약관은 자체 페이지 + iOS는 Apple 표준 EULA 우선 | 없음 | 출시 후 추가 |
