# [사고 기록] 덴마크 중앙주민등록부(CPR) (덴마크)

> 한 줄 요약: 약 880만 명 이름·주소·CPR 번호 조회. 조회 권한을 받은 민간 업체 접근 악용.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1005-DENMARK-CPR |
| 대상 | 덴마크 중앙주민등록부(CPR) (덴마크) |
| 구분 | 해외 |
| 발생일 | 9월 |
| 공개일 | 10.5 |
| 유형 | 정보 유출 |
| 피해 | 약 880만 명 이름·주소·CPR 번호 조회 |
| 원인 | 조회 권한을 받은 민간 업체 접근 악용, 대량 자동 조회 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 (추정) |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 (추정) |
| ATT&CK 초기 침투 | T1078 (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 덴마크 디지털부가 10월 5일 CPR 등록부에서 약 880만 명(생존·사망·출국자 포함) 정보가 무단 조회됐다고 발표했습니다 [공식].
- 이름·주소·CPR 번호가 포함됐고, 이름·주소 비공개 등록자는 이름·주소가 노출되지 않았습니다 [공식].
- 등록부 관리기관 직원이 10월 2일 이상 조회를 발견해 업체 접근을 끊었고 경찰이 수사 중입니다 [보도].

## 2. 공격 기법

- 공격자는 소규모 덴마크 민간 업체가 합법적으로 받은 CPR 조회 권한을 악용했습니다. [공식] ([The Hacker News, Denmark Says Attackers Accessed CPR Data for 8.8 Million People via Company Account (2026.10.6)](https://thehackernews.com/2026/10/denmark-says-attackers-accessed-cpr.html))
- 9월 약 10일 동안 유효한 CPR 번호를 찾는 대량 자동 조회가 이어졌습니다. [공식] ([The Hacker News, Denmark Says Attackers Accessed CPR Data for 8.8 Million People via Company Account (2026.10.6)](https://thehackernews.com/2026/10/denmark-says-attackers-accessed-cpr.html))
- 업체 시스템이나 계정에 어떻게 들어갔는지는 공개되지 않았습니다. 장관은 경보가 더 일찍 울렸어야 했다고 인정했습니다. [보도] ([The Hacker News, Denmark Says Attackers Accessed CPR Data for 8.8 Million People via Company Account (2026.10.6)](https://thehackernews.com/2026/10/denmark-says-attackers-accessed-cpr.html))

## 3. 재발 방지 점검 포인트

- **조회 권한 업체:** 외부 업체 조회 계정에 MFA와 접속 IP 제한을 겁니다. (추정 경로 기준)
- **대량 조회 탐지:** 업체별 평소 조회량 기준을 두고 급증하면 자동으로 멈춥니다.
- **권한 범위:** 업체 업무에 필요한 조회 건수·항목만 허용합니다.

## 참고 자료

- The Copenhagen Post, CPR data breach exposes personal details of 8.8 million people in Denmark (2026.10.5): https://cphpost.dk/2026-10-05/life-in-denmark/cpr-data-breach-exposes-personal-details-of-8-8-million-people-in-denmark/
- The Hacker News, Denmark Says Attackers Accessed CPR Data for 8.8 Million People via Company Account (2026.10.6): https://thehackernews.com/2026/10/denmark-says-attackers-accessed-cpr.html

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
