# [사고 기록] NHG Health (공공 의료그룹 CRM, 싱가포르)

> 한 줄 요약: 약 110만 명 이름·연락처·NRIC·만성질환 코드. 인터넷에 열린 설문 앱 취약점과 세션 키 오용으로 CRM 접근.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1224-NHG-HEALTH |
| 대상 | NHG Health (공공 의료그룹 CRM, 싱가포르) |
| 구분 | 해외 |
| 발생일 | 2026.8~9 |
| 공개일 | 12.24 |
| 유형 | 정보 유출 |
| 피해 | 약 110만 명 이름·연락처·NRIC·만성질환 코드 |
| 원인 | 인터넷에 열린 설문 앱 취약점과 세션 키 오용으로 CRM 접근 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 공공 의료그룹 NHG Health의 고객관리(CRM) 시스템이 2026년 8~9월 세 차례 무단 접근됐습니다. 12.22 점검 중 발견해 12.24 공개했습니다. [보도]
- 약 110만 명의 이름·연락처·NRIC·나이와 만성질환 행정 코드가 노출됐습니다. 진료기록과 금융정보는 별도 시스템에 있어 영향이 없었습니다. [보도]
- 반출이나 변조 증거는 없고 금전 요구도 없었습니다. 사이버보안청·개인정보보호위원회·경찰에 신고했습니다. [보도]

## 2. 공격 기법

- 공격자는 환자 만족도 설문 앱의 취약점을 이용하고 세션 키를 오용해 외부 클라우드의 CRM에 접근했습니다. [보도] ([BleepingComputer, Singapore healthcare data breach impacts 1.1 million people (2026.12)](https://www.bleepingcomputer.com/news/security/singapore-healthcare-data-breach-impacts-11-million-people/))
- 정상 세션 키를 써서 승인된 접근과 구분하기 어려웠고, 약 석 달 뒤 점검에서 발견됐습니다. [보도] ([AsiaOne, NHG data breach (2026.12)](https://www.asiaone.com/singapore/nhg-data-breach))
- 10월 보안 업데이트 뒤에는 추가 침입이 확인되지 않았습니다. 보건장관은 AI 도구를 쓴 기회성 공격일 수 있다고 말했습니다. [보도] ([BleepingComputer, Singapore healthcare data breach impacts 1.1 million people (2026.12)](https://www.bleepingcomputer.com/news/security/singapore-healthcare-data-breach-impacts-11-million-people/))
- 찾아본 곳: BleepingComputer, AsiaOne.

## 3. 재발 방지 점검 포인트

- **설문 앱 권한 축소:** 외부에 열린 설문 앱은 CRM에 응답을 쓰기만 하게 하고 고객 조회 권한은 주지 않습니다.
- **세션 키 짧게·묶어 쓰기:** 서버 간 세션 키는 유효기간을 짧게 하고 발급받은 서버 IP에서만 쓰이게 합니다.
- **CRM 조회량 감시:** 한 세션이 평소보다 많은 고객을 조회하면 바로 알림을 보냅니다.

## 참고 자료

- BleepingComputer, Singapore healthcare data breach impacts 1.1 million people (2026.12): https://www.bleepingcomputer.com/news/security/singapore-healthcare-data-breach-impacts-11-million-people/
- AsiaOne, NHG data breach (2026.12.24): https://www.asiaone.com/singapore/nhg-data-breach

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
