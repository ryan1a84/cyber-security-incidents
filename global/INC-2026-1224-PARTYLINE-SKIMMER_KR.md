# [사고 기록] PartyLine 결제 페이지 카드 스키밍 (8개국)

> 한 줄 요약: 8개국 결제 페이지 300여 곳에 카드 탈취 코드 삽입. 공용 결제 스크립트 변조, WebRTC로 스키머 전송.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1224-PARTYLINE-SKIMMER |
| 대상 | PartyLine 결제 페이지 카드 스키밍 (8개국) |
| 구분 | 해외 |
| 발생일 | 2026.11~12 |
| 공개일 | 12.24 |
| 유형 | 공급망 |
| 피해 | 8개국 결제 페이지 300여 곳에 카드 탈취 코드 삽입 |
| 원인 | 공용 결제 스크립트 변조, WebRTC로 스키머 전송 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 (추정) |
| 무너진 통제 (실무 관점) | 배포 무결성 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 보안업체 Guardio Labs가 8개국 결제 페이지 300여 곳에서 카드 정보를 노리는 로더를 찾아 PartyLine으로 이름 붙였습니다. 과태료, 공과금, 재산세, 사회보장 납부 포털과 가구점 220여 곳이 쓰는 플랫폼이 포함됩니다. [보도]
- 11월에는 결제 대행사 Payway가 제공하는 공용 결제 양식이 변조돼 미국 신문사 사이트 약 80곳에 스키머가 퍼졌습니다. 실제 유출된 카드 수는 공개되지 않았습니다. [보도]

## 2. 공격 기법

- GitHub에 올린 로더를 jsDelivr로 불러오고, 스키머 본체는 WebRTC 데이터 채널로 받아 실행합니다. 웹 요청에 남지 않아 CSP와 트래픽 점검 도구를 피합니다. [보도] ([The Hacker News, Hackers Plant Card-Skimming Loaders on 300+ Payment Pages, Including Tax and Social Security Portals (2026.12)](https://thehackernews.com/2026/12/hackers-plant-card-skimming-loaders-on.html))
- 카드 입력란이 나타날 때까지 기다렸다가 카드번호, 유효기간, CVV와 이름·연락처·주소를 가로챕니다. [보도] ([The Hacker News, Hackers Plant Card-Skimming Loaders on 300+ Payment Pages, Including Tax and Social Security Portals (2026.12)](https://thehackernews.com/2026/12/hackers-plant-card-skimming-loaders-on.html))
- 찾아본 곳: The Hacker News, Guardio Labs·Sansec 분석 인용 보도.

## 3. 재발 방지 점검 포인트

- **결제 페이지 WebRTC 차단:** 결제 화면에서 WebRTC 연결이 생기면 사고로 보고, RTCPeerConnection 사용을 막거나 알림을 겁니다.
- **외부 스크립트 고정:** jsDelivr 등 공용 CDN 스크립트는 버전과 SRI 해시를 고정하고, CSP에서 CDN 전체를 허용하지 않습니다.

## 참고 자료

- The Hacker News, Hackers Plant Card-Skimming Loaders on 300+ Payment Pages, Including Tax and Social Security Portals (2026.12.24): https://thehackernews.com/2026/12/hackers-plant-card-skimming-loaders-on.html

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
