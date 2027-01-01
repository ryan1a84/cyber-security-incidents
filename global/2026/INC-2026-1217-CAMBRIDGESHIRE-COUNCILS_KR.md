# [사고 기록] 헌팅던셔·케임브리지시·사우스케임브리지셔 의회 (지방정부, 영국)

> 한 줄 요약: 지방의회 3곳 건축 심사·주택·복지급여 처리 지연. 서버 1대 침해, Microsoft 보안 경보 뒤 차단.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1217-CAMBRIDGESHIRE-COUNCILS |
| 대상 | 헌팅던셔·케임브리지시·사우스케임브리지셔 의회 (지방정부, 영국) |
| 구분 | 해외 |
| 발생일 | 12.10 이전 |
| 공개일 | 12.17 |
| 유형 | 서비스 중단 |
| 피해 | 지방의회 3곳 건축 심사·주택·복지급여 처리 지연 |
| 원인 | 서버 1대 침해, Microsoft 보안 경보 뒤 차단 |
| 피해 규모 | 중간 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [공식] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 영국 헌팅던셔, 케임브리지시, 사우스케임브리지셔 의회가 함께 사이버 보안 사고를 겪었습니다. 세계적인 Microsoft 보안 경보와 국가사이버보안센터(NCSC) 권고에 따라 조치했습니다. [공식]
- 12.10~12.17 복지급여 처리가 멈췄고 12.14~12.16 회의 3건이 연기됐습니다. 12.24에도 건축 심사 문서 열람과 주택 신청 처리가 늦어지고 있습니다. [공식]
- 의회는 데이터가 없는 서버 1대에 그쳤고 개인정보 유출은 없다고 밝혔습니다. [공식]

## 2. 공격 기법

- 영향받은 서버는 1대이며 다른 서버로 번지지 않았습니다. [공식] ([Huntingdonshire District Council, Cyber-security incident affecting council services (2026.12)](https://www.huntingdonshire.gov.uk/news/cyber-security-incident-affecting-council-services/))
- 침투 방법·취약점 종류는 미공개입니다. [공식] ([Huntingdonshire District Council, Cyber-security incident affecting council services (2026.12)](https://www.huntingdonshire.gov.uk/news/cyber-security-incident-affecting-council-services/))
- 찾아본 곳: 헌팅던셔 의회 공지.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 경로가 나오기 전까지 Microsoft 긴급 경보에 나온 제품을 쓰는 서버를 찾아 패치하고 침해 흔적을 확인합니다.
- **공동 전산 분리:** 여러 기관이 전산을 함께 쓰면 기관별로 망과 계정을 나눠, 서버 1대 사고가 모두를 멈추지 않게 합니다.

## 참고 자료

- Huntingdonshire District Council, Cyber-security incident affecting council services (2026.12.17): https://www.huntingdonshire.gov.uk/news/cyber-security-incident-affecting-council-services/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
