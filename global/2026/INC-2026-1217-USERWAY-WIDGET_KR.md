# [사고 기록] UserWay (웹 접근성 위젯, 미국)

> 한 줄 요약: 위젯을 쓴 쇼핑몰 10곳 이상 결제 페이지 표적, 카드 피해 규모 미공개. 자사 CDN의 위젯 스크립트 변조, 변조 경위 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1217-USERWAY-WIDGET |
| 대상 | UserWay (웹 접근성 위젯, 미국) |
| 구분 | 해외 |
| 발생일 | 12.17 |
| 공개일 | 12.17 |
| 유형 | 공급망 |
| 피해 | 위젯을 쓴 쇼핑몰 10곳 이상 결제 페이지 표적, 카드 피해 규모 미공개 |
| 원인 | 자사 CDN의 위젯 스크립트 변조, 변조 경위 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 배포 무결성 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 12월 17일 웹 접근성 업체 UserWay의 CDN에서 내려주는 widget.js가 변조돼, 이 위젯을 넣은 사이트가 카드정보 탈취 코드를 불러왔습니다. 세계표준시 3시 37분에 바뀌어 14시 34분에 복구됐습니다. [보도]
- 공격자는 온라인 쇼핑몰 10곳을 노렸고, 뒤이은 버전에서는 대상이 16곳까지 늘었습니다. 카드정보를 빼앗긴 고객 수는 확인되지 않았고, 회사 입장은 원문에 없습니다. [보도]

## 2. 공격 기법

- 원래 파일 내용은 그대로 두고 뒤에 코드를 덧붙여, UserWay 저장소처럼 이름 지은 별도 S3 버킷에서 로더를 불러왔습니다. [보도] ([Report URI, Magecart Supply Chain Attack: UserWay Accessibility Widget Compromised (2026.12)](https://blog.report-uri.com/magecart-supply-chain-attack-userway-accessibility-widget-compromised/))
- 로더가 제어 서버에 접속하면 서버가 표적 쇼핑몰을 골라 맞춤 탈취 코드를 보냈고, 훔친 정보는 암호화해 WebRTC로 내보냈습니다. [보도] ([Report URI, Magecart Supply Chain Attack: UserWay Accessibility Widget Compromised (2026.12)](https://blog.report-uri.com/magecart-supply-chain-attack-userway-accessibility-widget-compromised/))
- 같은 공격자가 이틀 전 Lowe's 결제 페이지도 변조한 것으로 Report URI는 분석했습니다. UserWay에 침투한 방법은 미공개입니다. [보도] ([Report URI, Magecart Supply Chain Attack: UserWay Accessibility Widget Compromised (2026.12)](https://blog.report-uri.com/magecart-supply-chain-attack-userway-accessibility-widget-compromised/))
- 찾아본 곳: Report URI(UserWay 공식 입장은 찾지 못함).

## 3. 재발 방지 점검 포인트

- **결제 페이지 외부 위젯 제거:** 접근성·채팅·분석 위젯은 결제 페이지에서 빼고, 꼭 필요하면 샌드박스 iframe에 넣습니다.
- **버전 고정과 SRI:** 외부 스크립트는 버전이 고정된 주소와 SRI 해시로만 불러와 업체가 바꾼 파일이 바로 실행되지 않게 합니다.
- **위젯 업체 배포 감시:** 위젯 공급사는 CDN 파일이 배포 절차 밖에서 바뀌면 즉시 되돌리고 고객사에 알리는 절차를 둡니다.

## 참고 자료

- Report URI, Magecart Supply Chain Attack: UserWay Accessibility Widget Compromised (2026.12.17): https://blog.report-uri.com/magecart-supply-chain-attack-userway-accessibility-widget-compromised/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
