# [사고 기록] 미네소타주 복지부 MnCHOICES (미국)

> 한 줄 요약: 약 30.4만 명 기록 조회. 협력 의료기관 사용자의 과다 조회.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0116-MINNESOTA-DHS |
| 대상 | 미네소타주 복지부 MnCHOICES (미국) |
| 구분 | 해외 |
| 발생일 | 2025.8 |
| 공개일 | 1.16 |
| 유형 | 정보 유출 |
| 피해 | 약 30.4만 명 인구통계 정보, 1,206명은 상세정보 |
| 원인 | 협력 의료기관 사용자가 업무 범위 넘게 조회 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 인증·인가 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 미네소타주 복지부(DHS)의 장기요양 평가 시스템 MnCHOICES에서 협력 의료기관 소속 사용자가 업무에 필요한 범위를 넘어 약 30.4만 명 기록을 조회했습니다 [공식]. 시스템 운영사는 FEI Systems입니다.

## 2. 공격 기법

- MnCHOICES는 카운티·부족 정부·관리의료기관이 함께 쓰는 시스템이고, 운영사 FEI Systems가 관리합니다. [공식] ([Minnesota DHS, Details: FEI data breach - January 2026 (2026.1)](https://mn.gov/dhs/data-breach-jan26/breach-details))
- 의료기관 소속 사용자가 일부 데이터에 정당한 권한이 있었지만, 업무에 '합리적으로 필요한 범위'보다 많이 조회했습니다. [보도] ([StateScoop, Data breach compromised records of 300K people at Minnesota human services department (2026.1)](https://statescoop.com/minnesota-human-services-data-breach/))
- 조회는 2025년 8월 말부터 약 한 달 이어졌고, 11월 18일 FEI가 탐지해 DHS에 알렸습니다. [보도] ([StateScoop, Data breach compromised records of 300K people at Minnesota human services department (2026.1)](https://statescoop.com/minnesota-human-services-data-breach/))
- 1,206명은 이름·생년월일·주소·메디케이드 ID·사회보장번호(SSN) 일부까지 노출됐습니다. [보도] ([StateScoop, Data breach compromised records of 300K people at Minnesota human services department (2026.1)](https://statescoop.com/minnesota-human-services-data-breach/))
- DHS는 2026년 1월 16일 통지문을 보냈고, 해당 사용자의 접근은 끊었다고 밝혔습니다. [공식] ([Minnesota DHS, Details: FEI data breach - January 2026 (2026.1)](https://mn.gov/dhs/data-breach-jan26/breach-details))

## 3. 재발 방지 점검 포인트

- **업무 범위 권한:** 외부 기관 사용자의 조회 권한을 담당 대상자 단위로 좁힙니다.
- **조회량 이상 탐지:** 한 계정의 조회 건수·대상 범위가 평소를 넘으면 바로 경보를 띄웁니다.
- **외부 사용자 점검:** 협력 기관 계정을 정기적으로 재인증하고 계약 종료 시 즉시 회수합니다.

## 참고 자료

- Minnesota DHS, Details: FEI data breach - January 2026 (2026.1): https://mn.gov/dhs/data-breach-jan26/breach-details
- StateScoop, Data breach compromised records of 300K people at Minnesota human services department (2026.1): https://statescoop.com/minnesota-human-services-data-breach/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
