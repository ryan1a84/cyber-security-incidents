# [사고 기록] ServiceNow 고객 인스턴스 (무인증 API, 미국)

> 한 줄 요약: 무인증 API로 고객 인스턴스 테이블 조회. 6.5 조용히 패치 후 공개, 피해 고객 수 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0609-SERVICENOW-API |
| 대상 | ServiceNow 고객 인스턴스 (무인증 API, 미국) |
| 구분 | 해외 |
| 발생일 |  |
| 공개일 | 6.9 |
| 유형 | 정보 유출 |
| 피해 | 고객 인스턴스 테이블 조회, 고객 수 미공개 |
| 원인 | API 엔드포인트 인증 누락(무인증 접근) |
| 피해 규모 | 작음 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 인증·인가 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- ServiceNow API 엔드포인트 하나가 인증 없이 열려 있어 외부에서 고객 인스턴스 테이블을 조회했습니다 [공식].
- ServiceNow는 6월 5일 호스팅 인스턴스에 보안 업데이트를 넣은 뒤 지원 공지와 개별 케이스로 고객에게 알렸습니다 [공식].
- 6월 10일에는 관찰된 활동이 악의적 공격자보다 버그바운티 관련 연구자 활동일 가능성이 높다고 정정했습니다 [공식].

## 2. 공격 기법

- 공지는 "인증되지 않은 사용자가 특정 조건에서 의도보다 넓은 인스턴스 접근을 얻을 수 있는" 문제라고 설명했습니다. [공식] ([BleepingComputer, ServiceNow discloses security incident exposing customer data (2026.6)](https://www.bleepingcomputer.com/news/security/servicenow-discloses-security-incident-exposing-customer-data/))
- 수정은 해당 API 엔드포인트를 인증 사용자만 쓰도록 설정을 바꾼 것입니다. 대상은 Australia 릴리스 고객과 특정 설정을 바꾼 이전 릴리스 고객입니다. [공식] ([BleepingComputer, ServiceNow discloses security incident exposing customer data (2026.6)](https://www.bleepingcomputer.com/news/security/servicenow-discloses-security-incident-exposing-customer-data/))
- 관리자들은 `/api/now/related_list_edit/create` 엔드포인트가 `requires_authentication=false`였다고 주장했지만 확인되지 않았습니다. [주장] ([BleepingComputer, ServiceNow discloses security incident exposing customer data (2026.6)](https://www.bleepingcomputer.com/news/security/servicenow-discloses-security-incident-exposing-customer-data/))
- 4월 22일 비슷한 문제가 버그바운티로 들어왔고, 고객 인스턴스를 노린 활동은 6월 5일 패치보다 며칠 앞서 시작됐습니다. [공식] ([BleepingComputer, ServiceNow discloses security incident exposing customer data (2026.6)](https://www.bleepingcomputer.com/news/security/servicenow-discloses-security-incident-exposing-customer-data/))

## 3. 재발 방지 점검 포인트

- **API 인증 설정:** 새 릴리스마다 엔드포인트별 인증 필요 여부를 목록으로 뽑아 무인증 엔드포인트를 따로 검토합니다.
- **버그바운티 접수:** 제보 접수(4.22)에서 패치(6.5)까지 6주가 걸렸습니다. 무인증 데이터 접근 제보는 긴급 처리 기준을 둡니다.
- **고객 쪽 탐지:** SaaS 고객도 인스턴스 API 로그에서 비인증 요청과 낯선 IP의 대량 테이블 조회를 봅니다.

## 참고 자료

- BleepingComputer, ServiceNow discloses security incident exposing customer data (2026.6.9): https://www.bleepingcomputer.com/news/security/servicenow-discloses-security-incident-exposing-customer-data/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
