# [사고 기록] Odido (네덜란드)

> 한 줄 요약: 620만 명 신원·계좌번호·여권·면허 번호. 고객 접촉 시스템 무단 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0212-ODIDO |
| 대상 | Odido (네덜란드) |
| 구분 | 해외 |
| 발생일 | 2.7 |
| 공개일 | 2.12 |
| 유형 | 정보 유출 |
| 피해 | 620만 명 신원·계좌번호·여권·면허 번호 |
| 원인 | 고객 접촉 시스템 무단 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 네덜란드 최대 이동통신사 Odido의 고객 접촉 시스템이 뚫려 현재·과거 고객 약 620만 명의 정보가 나갔습니다 [공식]. 여권·운전면허 번호와 계좌번호까지 포함돼 신분증급 정보 유출입니다 [보도].

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다.
- 2월 7~8일 고객 접촉 시스템에 무단 접근이 있었다고 밝혔습니다. [보도] ([SecurityWeek, Dutch Carrier Odido Discloses Data Breach Impacting 6 Million (2026.2)](https://www.securityweek.com/dutch-carrier-odido-discloses-data-breach-impacting-6-million/amp/))
- 이름·주소·전화번호·이메일·생년월일·고객번호·계좌번호, 여권·운전면허 번호와 유효기간이 유출됐습니다. [공식] ([SecurityWeek, Dutch Carrier Odido Discloses Data Breach Impacting 6 Million (2026.2)](https://www.securityweek.com/dutch-carrier-odido-discloses-data-breach-impacting-6-million/amp/))
- 비밀번호·통화 기록·청구서 데이터는 유출되지 않았고 핵심 통신 서비스도 멈추지 않았다고 했습니다. [공식] ([Kaseya, The Week in Breach News 02/18/26 (2026.2)](https://www.kaseya.com/blog/the-week-in-breach-news-02-18-26/))
- 이후 ShinyHunters가 자료를 공개하며 하루 100만 건씩 풀겠다고 협박했다는 보도가 나왔습니다. [보도] ([SOCRadar, Major Cyber Attacks of February 2026 (2026.3)](https://socradar.io/blog/major-cyber-attacks-february-2026/))
- 찾아본 곳: SecurityWeek(회사 공지 인용), Kaseya 주간 정리, SOCRadar 2월 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 상담·CRM 시스템의 외부 접속 경로와 상담원 계정 인증부터 점검합니다.
- **최소 노출:** 상담 화면에서 여권·면허 번호 같은 식별번호는 기본 마스킹하고 대량 조회를 탐지합니다.

## 참고 자료

- SecurityWeek, Dutch Carrier Odido Discloses Data Breach Impacting 6 Million (2026.2): https://www.securityweek.com/dutch-carrier-odido-discloses-data-breach-impacting-6-million/amp/
- Kaseya, The Week in Breach News 02/18/26 (2026.2): https://www.kaseya.com/blog/the-week-in-breach-news-02-18-26/
- SOCRadar, Major Cyber Attacks of February 2026 (2026.3): https://socradar.io/blog/major-cyber-attacks-february-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
