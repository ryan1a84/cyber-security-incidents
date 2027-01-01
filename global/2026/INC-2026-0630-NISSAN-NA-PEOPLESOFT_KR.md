# [사고 기록] 닛산 북미법인 (PeopleSoft 급여 시스템, 미국)

> 한 줄 요약: 북미 등 4개국 임직원 급여·계좌·사회보장번호. Oracle PeopleSoft 미공개 취약점 악용 캠페인 피해.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0630-NISSAN-NA-PEOPLESOFT |
| 대상 | 닛산 북미법인 (PeopleSoft 급여 시스템, 미국) |
| 구분 | 해외 |
| 발생일 | 5.27 |
| 공개일 | 6.30 |
| 유형 | 정보 유출 |
| 피해 | 미국·캐나다·멕시코·브라질 임직원 계좌·사회보장번호 |
| 원인 | Oracle PeopleSoft 미공개 취약점 악용, 표적 공격 |
| 피해 규모 | 큼 |
| 공격 비용 | 높음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [국외(보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 닛산 북미법인 시스템이 5월 27일부터 6월 9일 사이 뚫려 전·현직 임직원 정보가 나갔습니다 [보도].
- Oracle이 먼저 닛산에 알렸고, 닛산은 자사가 표적이었다고 밝혔습니다 [보도].
- 같은 시기 ShinyHunters가 PeopleSoft 제로데이로 100여 곳을 턴 캠페인(INC-2026-0610-ORACLE-PEOPLESOFT)의 피해 기업 하나로 보입니다 [추정].

## 2. 공격 기법

- 닛산은 "Oracle로부터 사이버 사건을 통보받았고, 닛산이 이 공격의 표적이었다는 사실을 확인했다"고 임직원에게 알렸습니다. [보도] ([Cybernews, Nissan Oracle PeopleSoft employee data breach (2026.6)](https://cybernews.com/security/nissan-oracle-peoplesoft-employee-data-breach/))
- 닛산은 원인을 PeopleSoft의 "알 수 없는 취약점"이라고만 설명했습니다. [보도] ([Cybernews, Nissan Oracle PeopleSoft employee data breach (2026.6)](https://cybernews.com/security/nissan-oracle-peoplesoft-employee-data-breach/))
- 유출 가능 항목은 연락처, 은행 계좌, 사회보장번호 또는 그에 준하는 국가 식별번호, 재무·세무 기록, 부양가족·수익자 정보입니다. [보도] ([Cybernews, Nissan Oracle PeopleSoft employee data breach (2026.6)](https://cybernews.com/security/nissan-oracle-peoplesoft-employee-data-breach/))
- 사고 뒤 급여 조회와 급여 계좌 변경을 사내망이나 VPN에서만 하도록 막았습니다. [보도] ([Cybernews, Nissan Oracle PeopleSoft employee data breach (2026.6)](https://cybernews.com/security/nissan-oracle-peoplesoft-employee-data-breach/))
- 침투 기간(5.27~6.9)과 Mandiant가 밝힌 ShinyHunters 캠페인 시기가 겹쳐 같은 제로데이(CVE-2026-35273)로 보입니다. 기사에는 CVE 번호가 없습니다. [추정] ([Cybernews, Nissan Oracle PeopleSoft employee data breach (2026.6)](https://cybernews.com/security/nissan-oracle-peoplesoft-employee-data-breach/))

## 3. 재발 방지 점검 포인트

- **인터넷 노출 ERP·HR:** PeopleSoft 같은 인사·급여 시스템은 외부에서 바로 닿지 않게 사내망·VPN 뒤로 옮깁니다.
- **급여 계좌 변경:** 계좌 변경은 사내망과 추가 인증으로만 허용하고 변경 알림을 본인에게 보냅니다.
- **벤더 통보 대응:** 벤더가 알린 제로데이는 패치 전이라도 접근 기록부터 거꾸로 훑어 침해 여부를 확인합니다.

## 참고 자료

- Cybernews, Nissan Oracle PeopleSoft employee data breach (2026.6.30): https://cybernews.com/security/nissan-oracle-peoplesoft-employee-data-breach/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
