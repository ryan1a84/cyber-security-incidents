# [사고 기록] 앨버타주 정부 (캐나다)

> 한 줄 요약: 최대 35만 명 건강보험번호·사회보험번호, 약 500GB. 실제 개인정보를 둔 개발·시험 시스템 침입, 상세 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1216-ALBERTA-GOVERNMENT |
| 대상 | 앨버타주 정부 (캐나다) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 12.16 |
| 유형 | 정보 유출 |
| 피해 | 최대 35만 명 건강보험번호·사회보험번호, 약 500GB |
| 원인 | 실제 개인정보를 둔 개발·시험 시스템 침입, 상세 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 (추정) |
| 무너진 통제 (실무 관점) | 자산·데이터 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 앨버타주 정부는 12월 16일 저녁 주 정부 시스템이 침해됐고 일부 주민의 개인정보가 접근됐다고 알렸습니다. 12월 12일 캐나다 사이버보안센터의 통보로 사고를 알았습니다. [보도]
- 12월 19일 주 정부는 최대 35만 명이 영향을 받을 수 있다고 추산했습니다. 약 500GB가 빠져나갔고 이름, 생년월일, 주소, 건강보험번호, 사회보험번호가 포함됩니다. [보도]
- Azur라는 해킹 그룹은 523GB를 가져갔고 이 가운데 415GB는 Azure 저장소 계정 26개에서 나왔다고 주장했습니다. [주장]

## 2. 공격 기법

- 침해된 곳은 실제 개인정보와 가상 기록이 섞여 있던 정부 개발·시험 시스템입니다. 주 정부 검토에서 개발·시험 환경의 로그인 정보 관리가 취약점으로 지적됐습니다. [보도] ([PPC Land, Alberta's 500GB breach came from a test system holding real people's data (2026.12)](https://ppc.land/albertas-500gb-breach-came-from-a-test-system-holding-real-peoples-data/))
- 공격자가 로그인 정보를 어떻게 얻었는지는 공개되지 않았습니다. [보도] ([PPC Land, Alberta's 500GB breach came from a test system holding real people's data (2026.12)](https://ppc.land/albertas-500gb-breach-came-from-a-test-system-holding-real-peoples-data/))
- 찾아본 곳: The Record, MobileSyrup(Daily Hive), PPC Land.

## 3. 재발 방지 점검 포인트

- **시험 환경에 실데이터 금지:** 개발·시험 시스템에는 가명 처리하거나 만들어 낸 데이터만 넣고, 남은 실제 개인정보를 찾아 지웁니다.
- **시험 환경 계정 관리:** 개발·시험 환경의 비밀번호와 저장소 키도 운영 환경처럼 비밀 저장소에서 관리하고 주기적으로 바꿉니다. (추정 경로 기준)
- **대량 반출 탐지:** 클라우드 저장소에서 수백 GB가 나갈 때 경보와 차단이 작동하게 합니다.

## 참고 자료

- The Record, Canada's Alberta province says citizen data stolen during cyberattack (2026.12.17): https://therecord.media/canada-alberta-cyberattack-data
- MobileSyrup(Daily Hive), Estimated 350,000 people impacted by Alberta cyber breach (2026.12.21): https://mobilesyrup.com/2026/12/21/alberta-cyber-breach-potential-impact-350000-people/
- PPC Land, Alberta's 500GB breach came from a test system holding real people's data (2026.12): https://ppc.land/albertas-500gb-breach-came-from-a-test-system-holding-real-peoples-data/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
