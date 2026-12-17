# [사고 기록] Mathspace (호주)

> 한 줄 요약: 수학 학습 플랫폼의 사내 BI 도구(Metabase)가 로그인 없이 뚫려 107만 명 정보 유출. 같은 시기 Metabase 공략 흐름과 겹침.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0905-MATHSPACE |
| 대상 | Mathspace (호주) |
| 구분 | 해외 |
| 발생일 | 8.10 |
| 공개일 | 9.5 |
| 유형 | 정보 유출 |
| 피해 | 호주·뉴질랜드 학생·교사·학부모 107만 명 정보 유출 |
| 원인 | 자체 설치 Metabase 취약점으로 관리자 권한 획득 |
| 피해 규모 | 큼 |
| 공격 비용 | 높음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 인증·인가 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- Mathspace는 호주·뉴질랜드·미국·영국 학교가 쓰는 온라인 수학 학습 플랫폼입니다. 9월 5일께 블로그로 침해를 공지했고, 호주·뉴질랜드 학생·교직원·학부모 1,079,819명이 영향을 받았습니다 [공식].

## 2. 공격 기법

- 회사는 자체 설치한 Metabase(내부 리포팅 도구)의 취약점으로 공격자가 정상 로그인 없이 관리자 권한을 얻었다고 밝혔습니다. [공식] ([BleepingComputer, Mathspace discloses data breach affecting over 1 million people (2026.9)](https://www.bleepingcomputer.com/news/security/mathspace-discloses-data-breach-affecting-over-1-million-people/))
- 8월 10일 시스템에 들어왔고, 8월 27일 호주 리포팅 DB에서 데이터를 내려받았으며, 회사는 9월 3일 무단 접근을 확인했습니다. [공식] ([BleepingComputer, Mathspace discloses data breach affecting over 1 million people (2026.9)](https://www.bleepingcomputer.com/news/security/mathspace-discloses-data-breach-affecting-over-1-million-people/))
- 성적·학습 기록·비밀번호 해시·인증 토큰·SSO·API 자격증명은 유출되지 않았다고 했습니다. [공식] ([BleepingComputer, Mathspace discloses data breach affecting over 1 million people (2026.9)](https://www.bleepingcomputer.com/news/security/mathspace-discloses-data-breach-affecting-over-1-million-people/))
- 같은 시기 Metabase SQL 인젝션 제로데이를 쓴 공격 흐름이 있었고 물류업체 ShipMonk도 Metabase 취약점으로 뚫렸다는 통지가 있었지만, 같은 결함인지는 확인되지 않았습니다. [보도] ([BleepingComputer, Trezor data breach impact now reaches 81,000 customers (2026.9)](https://www.bleepingcomputer.com/news/security/trezor-data-breach-impact-now-reaches-81-000-customers/))

## 3. 재발 방지 점검 포인트

- **내부 BI 도구:** Metabase 같은 리포팅 도구는 인터넷에 열지 말고 VPN·SSO 뒤에 둡니다.
- **리포팅 DB 연결:** BI 도구에 운영 DB 전체 읽기 권한 대신 필요한 뷰만 엽니다.
- **대량 추출 탐지:** BI 도구에서 평소 없던 대량 내보내기가 나가면 경보를 띄웁니다.

## 참고 자료

- BleepingComputer, Mathspace discloses data breach affecting over 1 million people (2026.9.7): https://www.bleepingcomputer.com/news/security/mathspace-discloses-data-breach-affecting-over-1-million-people/
- BleepingComputer, Trezor data breach impact now reaches 81,000 customers (2026.9.7): https://www.bleepingcomputer.com/news/security/trezor-data-breach-impact-now-reaches-81-000-customers/
- Privacy Guides, Data Breach Roundup (Sep 4 - 10, 2026) (2026.9.11): https://www.privacyguides.org/news/2026/09/11/data-breach-roundup-sep-4-10-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
