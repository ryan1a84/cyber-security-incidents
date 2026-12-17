# [사고 기록] JERA (발전, 일본)

> 한 줄 요약: 400건 이상 반출, 메일주소·거래처 정보. 시스템 무단 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1129-JERA |
| 대상 | JERA (발전, 일본) |
| 구분 | 해외 |
| 발생일 | 미공개 (11.28경 탐지) |
| 공개일 | 11.29 |
| 유형 | 정보 유출 |
| 피해 | 400건 이상 반출, 메일주소·거래처 정보 |
| 원인 | 시스템 무단 접근, 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 일본 최대 발전사 JERA가 11월 29일 시스템 무단 접근에 따른 정보 유출을 공지했습니다 [공식].
- 400건 넘는 기록이 반출됐고 메일주소와 거래처 관련 정보가 포함됐을 수 있습니다 [보도].

## 2. 공격 기법

- 공지 전날 침입을 탐지했고 11월 30일 후속 공지를 냈습니다. [공식] ([SecurityWeek, Hackers Exfiltrate Data From Japanese Power Giant JERA (2026.12)](https://www.securityweek.com/hackers-exfiltrate-data-from-japanese-power-giant-jera/))
- 발전 설비와 전력 공급에는 영향이 없다고 했습니다. [공식] ([SecurityWeek, Hackers Exfiltrate Data From Japanese Power Giant JERA (2026.12)](https://www.securityweek.com/hackers-exfiltrate-data-from-japanese-power-giant-jera/))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: SecurityWeek.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 거래처 정보를 다루는 업무 시스템의 외부 접속 경로부터 점검합니다.
- **IT·OT 분리:** 업무망 침해가 발전 제어망으로 넘어가지 않게 경계를 다시 확인합니다.

## 참고 자료

- SecurityWeek, Hackers Exfiltrate Data From Japanese Power Giant JERA (2026.12.1): https://www.securityweek.com/hackers-exfiltrate-data-from-japanese-power-giant-jera/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
