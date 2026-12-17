# [사고 기록] 텍사스주 공원·야생동물국 TPWD (미국)

> 한 줄 요약: 308만 명 운전면허·여권번호. 수렵·낚시 면허 판매 위탁업체 시스템 침해.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0618-TEXAS-TPWD |
| 대상 | 텍사스주 공원·야생동물국 TPWD (미국) |
| 구분 | 해외 |
| 발생일 | 5.13 |
| 공개일 | 6.18 |
| 유형 | 정보 유출 |
| 피해 | 308만 명 운전면허·여권번호 |
| 원인 | 수렵·낚시 면허 판매 위탁업체 시스템 침해 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 텍사스주 수렵·낚시 면허 판매를 맡은 위탁업체 시스템이 뚫려 면허 구매자 308만 명 정보가 나갔습니다 [공식].
- 주 정부 사이버사령부가 탐지했고, 위탁업체 이름은 공개하지 않았습니다 [공식].
- 공공기관이 위탁업체에 신분증 정보를 통째로 맡긴 구조입니다. 국내 공공 위탁 사고와 같은 유형입니다 [추정].

## 2. 공격 기법

- 텍사스 사이버사령부(Texas Cyber Command)가 5월 13일 사고를 탐지했습니다. [공식] ([TPWD, Notification of data security incident (2026.6)](https://tpwd.texas.gov/about/notification-of-data-security-incident))
- 뚫린 곳은 수렵·낚시 면허 판매를 처리하는 면허 시스템 위탁업체이고, 업체 이름은 밝히지 않았습니다. [공식] ([TPWD, Notification of data security incident (2026.6)](https://tpwd.texas.gov/about/notification-of-data-security-incident))
- 3,087,721명의 운전면허 정보·여권번호·이메일·전화번호·주소가 유출됐을 수 있습니다. [보도] ([BleepingComputer, Texas govt data breach exposes over 3 million driver's licenses (2026.6)](https://www.bleepingcomputer.com/news/security/texas-govt-data-breach-exposes-over-3-million-drivers-licenses/))
- SSN·생년월일·카드 정보는 빠졌고, 고객 프로필 데이터 접근 통제를 바로 강화했습니다. [공식] ([TPWD, Notification of data security incident (2026.6)](https://tpwd.texas.gov/about/notification-of-data-security-incident))
- 위탁업체 쪽 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: TPWD 공지, BleepingComputer, SC Media.

## 3. 재발 방지 점검 포인트

- **위탁 면허 시스템:** 위탁업체가 고객 프로필 전체를 조회하는 권한을 업무 단위로 쪼갭니다.
- **신분증 정보:** 면허 판매에 꼭 필요하지 않은 여권번호는 받지 않거나 토큰화합니다.
- **조회 감시:** 위탁업체 계정의 대량 조회를 기관 쪽에서도 따로 봅니다.

## 참고 자료

- TPWD, Notification of data security incident (2026.6.18): https://tpwd.texas.gov/about/notification-of-data-security-incident
- BleepingComputer, Texas govt data breach exposes over 3 million driver's licenses (2026.6.19): https://www.bleepingcomputer.com/news/security/texas-govt-data-breach-exposes-over-3-million-drivers-licenses/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
