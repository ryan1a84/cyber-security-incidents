# [사고 기록] Amplifin (자동이체 수납 대행, 남아프리카공화국)

> 한 줄 요약: Curro 등 고객사 전체, 신분증번호·계좌·자동이체 정보. 웹서버의 외부 업체 소프트웨어 취약점 악용.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1217-AMPLIFIN |
| 대상 | Amplifin (자동이체 수납 대행, 남아프리카공화국) |
| 구분 | 해외 |
| 발생일 | 12.6~12.10 |
| 공개일 | 12.17 |
| 유형 | 정보 유출 |
| 피해 | Curro 등 고객사 전체, 신분증번호·계좌·자동이체 정보 |
| 원인 | 웹서버의 외부 업체 소프트웨어 취약점 악용 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 자동이체 수납 대행사 Amplifin이 12.6~12.10 침해됐고 고객사인 사립학교 그룹 Curro가 12.17 학부모에게 알렸습니다. [보도]
- Curro뿐 아니라 Amplifin 고객사 전체가 영향을 받았습니다. 이름·신분증번호·연락처·계좌번호·지점코드와 자동이체 기록이 복사됐을 수 있습니다. [보도]
- 이미 해지한 자동이체까지 몇 년 치 기록이 포함됐습니다. [보도]

## 2. 공격 기법

- 공격자는 Amplifin 웹서버에서 돌던 외부 업체 소프트웨어의 취약점을 악용했습니다. 제품명은 밝히지 않았습니다. [보도] ([ITWeb, Curro parents' banking details exposed in Amplifin cyber-attack (2026.12)](https://www.itweb.co.za/article/curro-parents-banking-details-exposed-in-amplifin-cyber-attack/xA9POvNEBYZqo4J8))
- 회사는 해당 소프트웨어를 제거하고 시스템 키와 비밀번호를 교체했습니다. [보도] ([ITWeb, Curro parents' banking details exposed in Amplifin cyber-attack (2026.12)](https://www.itweb.co.za/article/curro-parents-banking-details-exposed-in-amplifin-cyber-attack/xA9POvNEBYZqo4J8))
- 찾아본 곳: ITWeb.

## 3. 재발 방지 점검 포인트

- **웹서버 외부 소프트웨어 정리:** 결제 웹서버에 깔린 외부 업체 소프트웨어를 목록으로 만들고 쓰지 않는 것은 지웁니다.
- **해지 고객 계좌 삭제:** 해지된 자동이체의 계좌정보는 법정 보관 기간이 지나면 지우고, 그 전에는 분리 보관합니다.
- **위탁사 통지 기한 단축:** 고객사는 수납 대행 계약에 24시간 안 통지 조항을 넣습니다. 이번에는 접근 차단 나흘 뒤에 통보됐습니다.

## 참고 자료

- ITWeb, Curro parents' banking details exposed in Amplifin cyber-attack (2026.12.18): https://www.itweb.co.za/article/curro-parents-banking-details-exposed-in-amplifin-cyber-attack/xA9POvNEBYZqo4J8

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
