# [사고 기록] Framework (노트북 제조사, Metabase 경유, 미국)

> 한 줄 요약: BI 업체 Metabase 클라우드가 제로데이로 뚫려 Framework 전체 고객 연락처 유출.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0806-FRAMEWORK-METABASE |
| 대상 | Framework (노트북 제조사, Metabase 경유, 미국) |
| 구분 | 해외 |
| 발생일 |  |
| 공개일 | 8.6 |
| 유형 | 공급망 |
| 피해 | 전체 고객 이름·이메일·전화번호·주소 |
| 원인 | BI 업체 Metabase 클라우드 제로데이 악용 |
| 피해 규모 | 큼 |
| 공격 비용 | 높음 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 수리 가능한 노트북으로 알려진 Framework가 8월 6일 "전체 고객"에게 침해 사실을 알렸습니다 [공식].
- 원인은 BI(비즈니스 인텔리전스) 업체 Metabase가 당한 상위 공격으로, 같은 경로로 물류업체 ShipMonk(Trezor 고객)도 피해를 봤습니다 [보도].
- 결제 정보는 포함되지 않았고, 피해 고객 수는 밝히지 않았습니다 [공식].

## 2. 공격 기법

- Metabase는 알려지지 않은 보안 결함, 즉 제로데이로 해킹당했다고 밝혔습니다. [보도] ([TechCrunch, Framework 전체 고객에 침해 통지 (2026.8)](https://techcrunch.com/2026/08/07/computer-maker-framework-notifies-all-customers-of-a-data-breach/))
- 공격자는 이 결함으로 Metabase 클라우드에 있는 고객사 DB에 접근했고, Framework 클라우드 인스턴스에도 들어갔습니다. [보도] ([TechCrunch, Framework 전체 고객에 침해 통지 (2026.8)](https://techcrunch.com/2026/08/07/computer-maker-framework-notifies-all-customers-of-a-data-breach/))
- 유출 항목은 고객 이름·이메일·전화번호·주소입니다. [공식] ([TechCrunch, Framework 전체 고객에 침해 통지 (2026.8)](https://techcrunch.com/2026/08/07/computer-maker-framework-notifies-all-customers-of-a-data-breach/))

## 3. 재발 방지 점검 포인트

- **BI·분석 SaaS:** 외부 BI 도구에 연결한 운영 DB 계정은 필요한 테이블만 읽게 줄이고, 고객 연락처는 가명화해 넘깁니다.
- **더 일찍 잡기:** BI 연동 계정의 대량 조회·내보내기를 탐지 규칙에 넣습니다.
- **피해 줄이기:** 위탁사 사고 통보를 받으면 연결 자격증명을 곧바로 폐기·재발급합니다.

## 참고 자료

- TechCrunch, Computer maker Framework notifies all customers of a data breach (2026.8.7): https://techcrunch.com/2026/08/07/computer-maker-framework-notifies-all-customers-of-a-data-breach/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
