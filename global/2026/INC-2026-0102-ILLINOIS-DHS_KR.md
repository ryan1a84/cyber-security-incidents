# [사고 기록] 일리노이주 복지부 IDHS (미국)

> 한 줄 요약: 약 70만 명 수급자 정보가 지도 서비스에 최장 4년 공개. 공개 설정 오류.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0102-ILLINOIS-DHS |
| 대상 | 일리노이주 복지부 IDHS (미국) |
| 구분 | 해외 |
| 발생일 | 2021.4 |
| 공개일 | 1.2 |
| 유형 | 정보 노출 |
| 피해 | 수급자 약 70만 명 정보 공개 노출(최장 4년) |
| 원인 | 내부용 지도를 공개 설정으로 지도 사이트에 올림 |
| 피해 규모 | 중간 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 자산·데이터 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 일리노이주 복지부(IDHS)가 내부 계획용으로 만든 지도가 잘못된 공개 설정으로 지도 사이트에 올라가, 메디케이드 수급자 등 약 70만 명 정보가 2021~2025년 외부에 노출됐습니다 [공식]. 누가 열람했는지는 확인할 수 없다고 밝혔습니다.

## 2. 공격 기법

- 직원이 사무소 위치·자원 배분 계획용으로 만든 지도가 잘못된 공개 설정(privacy settings) 때문에 외부에서 열람 가능한 상태였습니다. [공식] ([NPR Illinois, Health care data breach affects 600,000 patients, Illinois agency says (2026.1)](https://www.nprillinois.org/illinois/2026-01-06/health-care-data-breach-affects-600-000-patients-illinois-agency-says))
- 메디케이드·MSP 수급자 672,616명(주소·사건번호·인구통계, 이름 제외)과 재활서비스 이용자 32,401명(이름·주소·사건번호·의뢰 경로)이 포함됐습니다. [보도] ([BleepingComputer, Illinois Department of Human Services data breach affects 700K people (2026.1)](https://www.bleepingcomputer.com/news/security/illinois-department-of-human-services-data-breach-affects-700k-people/amp/))
- 2025년 9월 22일 발견해 9월 26일까지 내부 직원만 보도록 막았고, 지도 사이트는 열람자를 식별하지 못했습니다. [보도] ([BleepingComputer, Illinois Department of Human Services data breach affects 700K people (2026.1)](https://www.bleepingcomputer.com/news/security/illinois-department-of-human-services-data-breach-affects-700k-people/amp/))
- 이후 식별 가능한 고객 정보를 공개 지도 플랫폼에 올리지 못하게 막았습니다. [공식] ([NPR Illinois, Health care data breach affects 600,000 patients, Illinois agency says (2026.1)](https://www.nprillinois.org/illinois/2026-01-06/health-care-data-breach-affects-600-000-patients-illinois-agency-says))

## 3. 재발 방지 점검 포인트

- **외부 SaaS 공유 설정:** 지도·문서·BI 등 외부 서비스에 올린 자료의 공개 범위를 주기적으로 점검합니다.
- **업로드 통제:** 개인정보가 든 파일이 공개형 플랫폼에 올라가지 않게 DLP 규칙을 겁니다.
- **열람 기록:** 열람 로그가 남지 않는 서비스엔 개인정보를 두지 않습니다.

## 참고 자료

- BleepingComputer, Illinois Department of Human Services data breach affects 700K people (2026.1): https://www.bleepingcomputer.com/news/security/illinois-department-of-human-services-data-breach-affects-700k-people/amp/
- NPR Illinois, Health care data breach affects 600,000 patients, Illinois agency says (2026.1): https://www.nprillinois.org/illinois/2026-01-06/health-care-data-breach-affects-600-000-patients-illinois-agency-says

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
