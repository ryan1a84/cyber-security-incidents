# [사고 기록] 닛케이 (개발 시스템, 일본)

> 한 줄 요약: 한 달 새 세 번째 사고. 탈취 자격증명으로 개발 시스템에 들어가 183만 건 접근.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1019-NIKKEI-DEV-SYSTEM |
| 대상 | 닛케이 (개발 시스템, 일본) |
| 구분 | 해외 |
| 발생일 | 10.7 |
| 공개일 | 10.19 |
| 유형 | 정보 유출 |
| 피해 | 183만 건 접근, 그중 약 15만 건 식별정보 포함 |
| 원인 | 탈취 자격증명으로 개발 시스템·클라우드 데이터 접근 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 닛케이가 한 달 새 세 번째 침해를 공지했고, 10월 11일 개인정보보호위원회에 보고했습니다 [공식].
- 10월 7일 새벽 개발 시스템이 접근당해 183만 건이 노출됐고, 약 15만 건엔 이름·메일·주소·전화번호·생년월일 중 하나 이상이 있었습니다 [공식].
- 카드정보는 없었고, 10월 16일 기준 데이터 악용이나 온라인 공개 흔적은 없다고 했습니다 [공식].

## 2. 공격 기법

- 탈취한 자격증명으로 사내망의 개발 시스템에 접근했고, 개인정보는 클라우드에 저장돼 있었습니다. [공식] ([BleepingComputer, Nikkei discloses third data breach in a month, 1.8M records exposed (2026.10.19)](https://bleepingcomputer.com/news/security/nikkei-discloses-third-data-breach-in-a-month-18m-records-exposed))
- 자격증명은 폐기했지만 어떻게 탈취됐는지는 조사 중입니다. [보도] ([BleepingComputer, Nikkei discloses third data breach in a month, 1.8M records exposed (2026.10.19)](https://bleepingcomputer.com/news/security/nikkei-discloses-third-data-breach-in-a-month-18m-records-exposed))

## 3. 재발 방지 점검 포인트

- **개발 시스템 자격증명:** 개발 시스템 계정·키에 만료 기한과 MFA를 두고 운영 데이터 접근 권한을 떼어 냅니다.
- **테스트 데이터:** 개발 환경엔 실데이터 대신 가명·합성 데이터를 씁니다.
- **연쇄 사고:** 한 달 새 세 건이 이어진 만큼 직원 계정 탈취 원인(피싱·인포스틸러)을 묶어 조사합니다.

## 참고 자료

- BleepingComputer, Nikkei discloses third data breach in a month, 1.8M records exposed (2026.10.19): https://bleepingcomputer.com/news/security/nikkei-discloses-third-data-breach-in-a-month-18m-records-exposed

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
