# [사고 기록] LOT 폴란드항공 (폴란드)

> 한 줄 요약: 일부 데이터 다운로드(항목·규모 미공개). 클레임 처리 위탁사에서 얻은 로그인 정보 악용.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1212-LOT-POLISH-AIRLINES |
| 대상 | LOT 폴란드항공 (폴란드) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 12.12 |
| 유형 | 정보 유출 |
| 피해 | 일부 데이터 다운로드(항목·규모 미공개) |
| 원인 | 클레임 처리 위탁사에서 얻은 로그인 정보 악용 |
| 피해 규모 | 작음 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- LOT 모회사 PGL이 12월 12일(토) 클레임 처리 위탁사가 공격당해 LOT 데이터 일부가 나갔다고 발표했습니다 [공식].
- 다른 항공사 사고와는 무관하다고 했습니다 [공식].

## 2. 공격 기법

- 공격자는 클레임 처리 위탁사에서 얻은 로그인 정보로 LOT 데이터 일부에 접근했고, 차단 전 일부 데이터를 내려받았습니다. [공식] ([SecurityWeek, Five European Airlines Disclose Customer Data Breaches (2026.12)](https://www.securityweek.com/five-european-airlines-disclose-customer-data-breaches/))
- 유출 항목과 규모는 밝히지 않았습니다. 위탁사가 어떻게 뚫렸는지도 미공개입니다. [보도] ([SecurityWeek, Five European Airlines Disclose Customer Data Breaches (2026.12)](https://www.securityweek.com/five-european-airlines-disclose-customer-data-breaches/))

## 3. 재발 방지 점검 포인트

- **위탁사 계정:** 클레임 처리 위탁사 계정에 MFA와 접속 IP 제한을 걸고 조회 범위를 담당 건으로 묶습니다.
- **대량 다운로드:** 위탁사 계정의 대량 다운로드를 탐지해 바로 차단합니다.

## 참고 자료

- SecurityWeek, Five European Airlines Disclose Customer Data Breaches (2026.12.14): https://www.securityweek.com/five-european-airlines-disclose-customer-data-breaches/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
