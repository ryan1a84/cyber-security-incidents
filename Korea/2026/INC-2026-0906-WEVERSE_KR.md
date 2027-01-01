# [사고 기록] 위버스컴퍼니 (위버스)

> 한 줄 요약: 42.3만 계정, 내부식별번호·결제내역. 외부 행위자 비정상 접근, 외부 제보로 인지, 취약점 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0906-WEVERSE |
| 대상 | 위버스컴퍼니 (위버스) |
| 구분 | 국내 |
| 발생일 | 미공개 |
| 공개일 | 9.6 |
| 유형 | 웹 서비스 침입 |
| 피해 | 42.3만 계정, 내부식별번호·결제내역 |
| 원인 | 외부 행위자 비정상 접근, 외부 제보로 인지, 취약점 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 인증·인가 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-15 |

## 1. 사건 개요

- 외부 행위자 비정상 접근, 외부 제보로 인지, 취약점 미공개
- 9.6 밤 대표 명의 공지, 계정 ID 기준 422,584건 유출 [공식]
- KISA 경유 외부 제보로 인지, 하이브는 대응 지연 인정 [보도]
- 외부 노출 API 전수 조사·접근 제어 강화, 공격자에 회수 요청 [공식]

## 2. 공격 기법

- 9월 3일 외부인의 취약점 제보를 받은 KISA가 위버스에 연락했습니다. [보도] ([Bitdefender, Weverse data breach affects 422,584 user accounts (2026.9.7)](https://www.bitdefender.com/en-us/blog/hotforsecurity/weverse-data-breach-422584-users))
- 공격 대상은 결제 정보를 처리하는 API였고, 사후 해당 API 접근 통제를 강화했습니다. [보도] ([Bitdefender, Weverse data breach affects 422,584 user accounts (2026.9.7)](https://www.bitdefender.com/en-us/blog/hotforsecurity/weverse-data-breach-422584-users))
- 해커가 결제 관련 API에 접근해 정보를 빼낸 것으로 보고 당국이 조사 중입니다. [보도] ([머니투데이(서플 게재), 무신사·강남언니·위버스 '이곳'이 뚫렸다 (2026.9.28)](https://supple.kr/news/cmul7y9r6000m50cgcziuqb0l))
- 외부 노출 데이터에서 내부 식별자를 빼고 배포 절차를 강화하겠다고 밝혔습니다. [공식] ([Bitdefender, Weverse data breach affects 422,584 user accounts (2026.9.7)](https://www.bitdefender.com/en-us/blog/hotforsecurity/weverse-data-breach-422584-users))
- 분류 변경(2026-12-15): 최초 침투 경로 웹·API 직접 공략 (추정) → 웹·API 직접 공략
- 심층 분석: [deep/INC-2026-0906-WEVERSE_DEEP_KR.md](../../deep/2026/INC-2026-0906-WEVERSE_DEEP_KR.md)

## 3. 재발 방지 점검 포인트

- **결제 API:** 결제내역 API가 요청 계정의 내역만 돌려주는지 서버에서 확인합니다. (추정 경로 기준)
- **결제 API 조회량:** 한 출처의 결제내역 대량 조회를 외부 제보 전에 탐지합니다.
- **내부식별번호:** 외부 API 응답에서 내부식별번호를 뺍니다.
- 개발·운영·경영별 권고: [심층 분석 6장](../../deep/2026/INC-2026-0906-WEVERSE_DEEP_KR.md#6-탐지재발-방지-권고)

## 참고 자료

- SBS Biz, 하이브 팬플랫폼 위버스 개인정보 42만건 유출 (2026.9.7): https://biz.sbs.co.kr/amp/article/20000333058
- 딜사이트, 하이브 위버스, 42만건 개인정보 유출…외부 제보로 뒤늦게 확인 (2026.9.13): https://dealsite.co.kr/articles/168756
- Bitdefender, Weverse data breach affects 422,584 user accounts (2026.9.7): https://www.bitdefender.com/en-us/blog/hotforsecurity/weverse-data-breach-422584-users
- 머니투데이(서플 게재), 무신사·강남언니·위버스 '이곳'이 뚫렸다 (2026.9.28): https://supple.kr/news/cmul7y9r6000m50cgcziuqb0l

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 2장·3.8·4.5
