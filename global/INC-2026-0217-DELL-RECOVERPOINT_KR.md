# [사고 기록] Dell RecoverPoint for VMs 제로데이 악용 UNC6201 (여러 나라)

> 한 줄 요약: 백업·복구 장비 루트 권한 장악, 2024년부터 은닉. 하드코딩 자격증명 제로데이(CVE-2026-22769).

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0217-DELL-RECOVERPOINT |
| 대상 | Dell RecoverPoint for VMs 제로데이 악용 UNC6201 (여러 나라) |
| 구분 | 해외 |
| 발생일 | 미상 |
| 공개일 | 2.17 |
| 유형 | 취약점 악용 |
| 피해 | 백업·복구 장비 루트 권한 장악, 2024년부터 은닉 |
| 원인 | 하드코딩 자격증명 제로데이(CVE-2026-22769) |
| 피해 규모 | 중간 |
| 공격 비용 | 높음 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 구글 위협 인텔리전스(GTIG)·맨디언트가 중국 연계 조직 UNC6201이 Dell RecoverPoint for VMs의 하드코딩 자격증명 취약점을 2024년 중반부터 제로데이로 악용했다고 공개했습니다 [보도]. 가상화 백업·복구 장비에 루트 권한으로 상주한 장기 첩보 캠페인입니다 [보도].

## 2. 공격 기법

- CVE-2026-22769는 6.0.3.1 HF1 이전 버전에 박힌 하드코딩 자격증명으로, 이를 아는 공격자는 인증 없이 OS에 접근해 루트 권한으로 상주할 수 있습니다. [공식] ([SecurityWeek, Dell RecoverPoint Zero-Day Exploited by Chinese Cyberespionage Group (2026.2)](https://www.securityweek.com/dell-recoverpoint-zero-day-exploited-by-chinese-cyberespionage-group/amp/))
- 공격자는 이 취약점을 측면 이동·지속성 확보·악성코드 배포에 썼고, 최초 침투는 경계 장비로 추정됩니다. [보도] ([SecurityWeek, Dell RecoverPoint Zero-Day Exploited by Chinese Cyberespionage Group (2026.2)](https://www.securityweek.com/dell-recoverpoint-zero-day-exploited-by-chinese-cyberespionage-group/amp/))
- BRICKSTORM 백도어를 쓰다가 2025년 9월부터 C# 백도어 GRIMBOLT로 바꿨고, SlayStyle 웹셸도 썼습니다. [보도] ([SecurityWeek, Dell RecoverPoint Zero-Day Exploited by Chinese Cyberespionage Group (2026.2)](https://www.securityweek.com/dell-recoverpoint-zero-day-exploited-by-chinese-cyberespionage-group/amp/))
- VM에 임시 '유령 NIC'를 만들었다가 지워 탐지를 피했습니다. [보도] ([SecurityWeek, Dell RecoverPoint Zero-Day Exploited by Chinese Cyberespionage Group (2026.2)](https://www.securityweek.com/dell-recoverpoint-zero-day-exploited-by-chinese-cyberespionage-group/amp/))

## 3. 재발 방지 점검 포인트

- **백업 장비:** RecoverPoint 등 백업·복구 장비는 즉시 패치하고 관리 인터페이스를 관리망에서만 열어 둡니다.
- **더 일찍 잡기:** 백업 장비에서 나가는 외부 통신과 VM 네트워크 구성 변경(NIC 추가·삭제)을 감시합니다.
- **납품 검수:** 어플라이언스 도입 때 하드코딩 계정 여부를 제조사에 확인합니다.

## 참고 자료

- SecurityWeek, Dell RecoverPoint Zero-Day Exploited by Chinese Cyberespionage Group (2026.2): https://www.securityweek.com/dell-recoverpoint-zero-day-exploited-by-chinese-cyberespionage-group/amp/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
