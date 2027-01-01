# [사고 기록] 프라토시 홈페이지 (이탈리아)

> 한 줄 요약: 시 홈페이지 일시 접속 불가, 당일 복구, 정보 유출 없음. 대량 동시 요청을 보낸 DDoS 공격.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1224-PRATO-DDOS |
| 대상 | 프라토시 홈페이지 (이탈리아) |
| 구분 | 해외 |
| 발생일 | 12.24 |
| 공개일 | 12.24 |
| 유형 | 서비스 중단 |
| 피해 | 시 홈페이지 일시 접속 불가, 당일 복구, 정보 유출 없음 |
| 원인 | 대량 동시 요청을 보낸 DDoS 공격 |
| 피해 규모 | 작음 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 가용성 |
| ATT&CK 초기 침투 | T1498 Network Denial of Service |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 12.24: 시 홈페이지가 DDoS 공격으로 잠시 열리지 않았습니다. 이탈리아 국가사이버보안청 대응팀(CSIRT Italia)이 시에 알렸습니다. [보도]
- 시는 데이터 탈취나 훼손을 노린 공격은 아니었다고 했습니다. [보도]

## 2. 공격 기법

- 많은 요청을 한꺼번에 보내 도메인 접속을 막았습니다. 공격 주체는 공개되지 않았습니다. [보도] ([ANSA, Attacco hacker oscura temporaneamente il sito del Comune di Prato (2026.12.24)](https://www.ansa.it/toscana/notizie/2026/12/24/attacco-hacker-oscura-temporaneamente-il-sito-del-comune-di-prato_d50af1b1-517e-4231-86c9-0812599b1a5b.html))
- 찾아본 곳: ANSA, Firenze Post(제목 확인).

## 3. 재발 방지 점검 포인트

- **접속 필터:** 평소에 CDN·DDoS 방어를 앞단에 두고 필터 규칙을 미리 준비합니다.
- **대체 안내 경로:** 홈페이지가 막혀도 민원 안내를 올릴 다른 채널을 정해 둡니다.

## 참고 자료

- ANSA, Attacco hacker oscura temporaneamente il sito del Comune di Prato (2026.12.24): https://www.ansa.it/toscana/notizie/2026/12/24/attacco-hacker-oscura-temporaneamente-il-sito-del-comune-di-prato_d50af1b1-517e-4231-86c9-0812599b1a5b.html

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
