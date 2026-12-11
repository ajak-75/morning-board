# AjakHQ · 찐 대표님 아침 상황판

매일 아침 08:00에 폰으로 한눈에 보는 1페이지 상황판. 정적 사본이
[`ajak-75/morning-board`](https://github.com/ajak-75/morning-board) `main` 브랜치에 올라가 있습니다.
GitHub Pages를 켜면 `https://ajak-75.github.io/morning-board/`에서 열립니다.

- 공개 저장소이므로 `<meta name="robots" content="noindex, nofollow">`로 검색엔진 노출을 막아 두었습니다.

## 파일

| 파일 | 역할 |
|---|---|
| `index.html` | 화면 전체(HTML + CSS + JS 인라인). 외부 CDN·폰트·API 의존 0 |
| `data.json` | 화면에 들어가는 내용 전부. **매일 아침 이 파일만 갱신하면 화면이 바뀝니다** |
| `build_seed.py` | `data.json`을 `index.html` 안의 시드 블록에 복사 |
| `manifest.webmanifest` | 홈 화면에 추가할 때 쓰는 앱 정보(이름·시작 주소·아이콘·테마색) |
| `icon-192.png` · `icon-512.png` | 홈 화면 아이콘(호작도 까치호랑이 · 1254px 원본에서 리사이즈) |
| `apple-touch-icon.png` | iOS홈 화면 아이콘 180×180 |
| `capture.py` | 로컬 전용 · 로컬 서버를 잠깐 띄워 375px·1280px 캡처 후 서버 종료 (`.gitignore`) |
| `clip_shot.py` | 로컬 전용 · 특정 영역만 확대 캡처(검수용) (`.gitignore`) |
| `verify.py` | 로컬 전용 · data.json 갱신 반영·오프라인 시드·가로 넘침 검사 (`.gitignore`) |

## 보는 법

```bash
cd work/morning-board
python3 -m http.server 8791     # 그 다음 브라우저에서 http://127.0.0.1:8791/
```

`index.html`을 서버 없이 바로 열어도(`file://`) 화면은 나옵니다. 이때는 `index.html`에 심어 둔
시드 사본을 쓰므로, `data.json`을 고친 뒤에는 `python3 build_seed.py`로 시드를 맞춰 주세요.
(서버·배포 환경에서는 `data.json`만 고치면 됩니다.)

## 매일 갱신하는 법

`data.json`의 해당 칸만 바꿉니다.

```jsonc
{
  "meta":     { "date_label": "2026.11.29 (일)", "cutoff": "08:00 기준", "next_update": "..." },
  "summary":  [ { "label": "급한 알림", "value": "2건", "tone": "alert" } ],   // tone: alert | ok | neutral
  "weather":  { "temp": "6", "feels": "4", "cond": "흐림", "high": "9", "low": "1",
                "rain": "오후 이슬비 10%", "air": [ ... ] },                    // air tone: warn | ok
  "alerts":   [ { "tag": "D-10", "tag_tone": "warn", "source": "판로지원", "title": "...", "meta": ["...", "..."] } ],
  "agents":   [ { "name": "Perplexity", "status": "도착", "time": "06:53", "source": "Gmail",
                  "items": ["..."], "priority": ["HQJOB-2", "HQJOB-4"] } ],    // priority는 없으면 생략
  "agent_notes": ["..."],
  "sourcing": { "meta": "11/28 07:30 · 1~6위",
                "items": [ { "rank": 1, "name": "...", "price": "19,900원", "rating": "5.0",
                             "complaint": "오작동 · 고무패킹 미판매",
                             "url": "https://www.coupang.com/vp/products/9244233517",
                             "link_text": "쿠팡 참고 ↗",                                // 생략하면 "쿠팡 참고 ↗"
                             "match": { "name": "...", "supplier": "도매꾹 62105376",
                                        "cost": "32,960원", "shipping": "+3,000원", "note": "위탁 직배송 미확인",
                                        "url": "https://www.domeggook.com/62105376" } } ] },   // match.url 없으면 버튼 미표시
  "tasks":    { "priorities": [ { "rank": "1순위", "code": "HQJOB-2", "title": "...", "status": "검수 대기", "tone": "wait" } ],
                "calendar": "향후 7일 Google 캘린더 추가 일정 없음",
                "waiting":  [ { "label": "둘째 국가장학금 1차", "meta": "~1/7" } ] },
  "grants":   { "meta": "11/28 18:10 확인",
                "groups": [ { "label": "지금 접수 중", "tone": "now",   // now | plan (데스크톱에서 now는 3열)
                               "items": [ { "tag": "D-6", "tag_tone": "alert",   // alert | warn | plan
                                            "org": "충남테크노파크", "title": "...",
                                            "lines": ["접수 11.18~12.04 18:00", "..."],
                                            "foot": "041-589-0652",
                                            "link_text": "공고 원문", "url": "https://..." } ] } ],
                "portals": [ { "name": "K-Startup 창업넷", "note": "창업 공고·온라인 접수", "url": "https://..." } ] },
  "fairs":    { "meta": "11/28 18:10 확인",
                "items": [ { "tag": "D-11", "tag_tone": "alert", "org": "주최", "title": "...",
                             "lines": ["..."], "foot": "...", "link_text": "사전등록", "url": "https://..." } ],
                "note": "코엑스 공식 일정에만 확인된 것 — ..." }
}
```

- `grants`(05 창업 지원 공고)와 `fairs`(06 서울 맞춤 박람회)는 카드 모양이 같습니다: 배지·주최/접수처·제목·
  설명 줄·하단(연락처 또는 사이트 + 원문 링크). 원문 링크는 실제로 접속해 확인한 공식 URL만 넣습니다.
- `tag_tone: "alert"`인 카드는 붉은 테두리로 강조되고, `"warn"`은 앰버, `"plan"`은 회색 배지입니다.
- `grants.portals`는 섹션 아래 '맞춤 공고·모집 확인처' 칩 목록입니다.
- D-day 배지는 11/28을 기준으로 계산한 값이므로, 날짜가 바뀌면 함께 고쳐 주세요.

- `match`가 `null`이면 카드에 "도매 매칭 미확인"이 표시되고, 값이 있으면 골드 톤 강조 카드가 됩니다.
- 섹션 03 제목의 `후보 N종`은 `sourcing.items` 개수로 자동 계산됩니다(항목을 줄여도 숫자가 어긋나지 않음).
- `complaint`가 `null`이면 불만 줄을 그리지 않습니다.
- **`sourcing.items[].url`과 `match.url`은 매일 아침 갱신할 때 반드시 함께 채웁니다.** 있으면 카드
  가격 줄 오른쪽에 `쿠팡 참고 ↗`, 매칭 후보 띠에 `위탁 소싱처 ↗` 버튼이 생기고(같은 창·`rel="noopener noreferrer"`),
  없으면 버튼을 그리지 않습니다. 버튼 글자는 `link_text`로 바꿀 수 있고, 생략하면 각각 "쿠팡 참고 ↗"·"위탁 소싱처 ↗"입니다.
  (`쿠팡 참고`는 쿠팡에서 판매 중인 그 상품을, `위탁 소싱처`는 도매꾹 위탁 공급처를 여는 링크입니다.)
  링크는 실제 상품 페이지로 열린 것을 넣습니다(상품번호가 화면 제목과 맞는지 확인).
- 섹션 개수·순서는 고정이고, 항목 수는 늘고 줄어도 그리드가 알아서 맞춥니다.

## 디자인 기준

- 한지 크림 바탕 `#FAF7F2` · 흰 카드 `#FFFFFF` · 먹색 `#1C1917` · 낙관 레드 `#C83E31`
- 상태색: 좋음 `#15803D`, 주의 `#B45309`, 보조 `#6B7280`, 테두리 `#E7E2D8`
- 제목은 명조 계열, 본문은 시스템 산세리프. 웹폰트를 받지 않아 오프라인에서도 동일
- 모바일 375px 한 손 스크롤(가로 넘침 0px), PC 1280px 2열 그리드
