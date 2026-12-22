# [사고 기록] 세가·세가 페이브 (일본)

> 한 줄 요약: 이메일 약 220만 건. 메일 발송 위탁사 침해.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1109-SEGA-ARARA |
| 대상 | 세가·세가 페이브 (일본) |
| 구분 | 해외 게임사 |
| 발생일 | 11.9 |
| 공개일 | 11.9 |
| 유형 | - |
| 피해 | 이메일 약 220만 건 |
| 원인 | 메일 발송 위탁사 침해 |
| 피해 규모 | - |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [국외(공식)] |
| 기록 기준일 | 2026-12-15 |

## 1. 사건 개요

- 세가: 메일 발송사 아라라
- 공용 플랫폼 단일 장애 지점: 세가 페이브의 ALL.Net·Aime 서버 침해 하나로 세가뿐 아니라 반다이남코 태고의 달인 등 타사 아케이드 타이틀의 온라인 기능이 2주 넘게 멈췄습니다 [공식].

## 2. 공격 기법

- 아라라 메시지 서비스 서버의 SQL 인젝션(SQLi)이 근본 원인이었습니다. [보도] ([atsoho, 아라라 메시지 불법 접근 정리(12.4 보고 반영) (2026.12)](https://atsoho.com/blog/arara-message-unauthorized-access))
- SQLi로 얻은 서버 접속 정보로 고객사 서버 97대에 붙어 DB를 빼냈습니다. [보도] ([atsoho, 아라라 메시지 불법 접근 정리(12.4 보고 반영) (2026.12)](https://atsoho.com/blog/arara-message-unauthorized-access))
- 정상 자격증명을 써서 기존 방어를 통과했고, SQLi 탐지 후 대응이 늦었습니다. [보도] ([atsoho, 아라라 메시지 불법 접근 정리(12.4 보고 반영) (2026.12)](https://atsoho.com/blog/arara-message-unauthorized-access))
- 공용 환경은 관리 콘솔 로그인 후 내보내기(export) 기능으로 데이터를 가져갔습니다. [보도] ([atsoho, 아라라 메시지 불법 접근 정리(12.4 보고 반영) (2026.12)](https://atsoho.com/blog/arara-message-unauthorized-access))
- 10월 28~30일 서비스 환경을 악용해 카드사 사칭 피싱 메일을 최대 713만 통 보냈습니다. [보도] ([비즈니스+IT, 아라라 메시지 제2보 (2026.11)](https://www.sbbit.jp/article/cont1/188012))
- 세가 건은 ALL.Net·Aime 침해와 별개 사건입니다. [보도] ([GameBusiness.jp, 세가 메일 위탁사 219만 건 유출 (2026.11.9)](https://www.gamebusiness.jp/article/2026/11/09/28599.html))

## 3. 재발 방지 점검 포인트

- **발송 위탁사:** 메시지 서비스의 SQL 인젝션 점검 결과를 위탁 조건으로 받습니다.
- **DB 접속 정보:** 위탁사 서버에 우리 DB 접속 정보를 평문으로 두지 않습니다.
- **내보내기 기능:** 관리 콘솔의 대량 내보내기를 탐지해 바로 알립니다.

## 참고 자료

- GAME Watch, 세가 위탁사 불법 접근 (2026.11.9): https://game.watch.impress.co.jp/docs/news/2154846.html
- atsoho, 아라라 메시지 불법 접근 정리(12.4 보고 반영) (2026.12): https://atsoho.com/blog/arara-message-unauthorized-access
- 비즈니스+IT, 아라라 메시지 제2보 (2026.11): https://www.sbbit.jp/article/cont1/188012
- GameBusiness.jp, 세가 메일 위탁사 219만 건 유출 (2026.11.9): https://www.gamebusiness.jp/article/2026/11/09/28599.html

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 2장·3.8·4.5
