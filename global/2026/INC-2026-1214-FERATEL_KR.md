# [사고 기록] feratel (관광 예약 시스템 Deskline, 오스트리아)

> 한 줄 요약: 관광지·숙소 예약 정보, 가짜 WhatsApp 결제 요청. Microsoft IIS 취약점 악용 후 악성코드 설치.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1214-FERATEL |
| 대상 | feratel (관광 예약 시스템 Deskline, 오스트리아) |
| 구분 | 해외 |
| 발생일 | 12.14 탐지 |
| 공개일 | 12.14 |
| 유형 | 공급망 |
| 피해 | 관광지·숙소 예약 정보, 가짜 WhatsApp 결제 요청 |
| 원인 | Microsoft IIS 취약점 악용 후 악성코드 설치 |
| 피해 규모 | 큼 |
| 공격 비용 | 높음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [공식] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 알프스 지역 관광청과 숙소가 쓰는 예약 시스템 업체 feratel이 12.14 침해를 확인하고 시스템을 분리했습니다. [공식]
- Deskline에 저장된 예약 정보가 유출된 것으로 봅니다. 카드와 계좌 정보는 저장하지 않습니다. [공식]
- 12.13부터 투숙 예정자에게 실제 예약을 언급하는 가짜 WhatsApp 메시지가 왔습니다. [공식]

## 2. 공격 기법

- 12.8 공개된 Microsoft IIS 취약점이 쓰였습니다. 회사는 당일 패치했지만 그 전에 이미 뚫린 것으로 설명합니다. [공식] ([feratel, Informationen zum Sicherheitsvorfall (안내) (2026.12)](https://www.feratel.at/sicherheitsvorfall/))
- 서버에서 악성코드가 발견됐고 보안 관제 솔루션은 처음에 침입을 잡지 못했습니다. 로그가 삭제됐을 가능성도 있습니다. [공식] ([feratel, Informationen zum Sicherheitsvorfall (안내) (2026.12)](https://www.feratel.at/sicherheitsvorfall/))
- 찾아본 곳: feratel 안내.

## 3. 재발 방지 점검 포인트

- **패치 뒤 침해 점검:** 긴급 패치를 적용했더라도 패치 전 기간의 웹 로그와 새로 생긴 파일을 확인해 웹셸을 찾습니다.
- **로그 원격 보관:** 서버 로그를 별도 저장소로 바로 보내 침입자가 지워도 남게 합니다.
- **후속 사칭 대비:** 유출된 예약·주문 정보로 사칭 메시지가 오므로, 결제는 공식 앱 밖에서 요구하지 않는다고 고객에게 먼저 알립니다.

## 참고 자료

- feratel, Informationen zum Sicherheitsvorfall (안내) (2026.12.18): https://www.feratel.at/sicherheitsvorfall/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
