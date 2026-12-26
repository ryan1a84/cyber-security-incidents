# [사고 기록] Gala Games (블록체인 게임 플랫폼, 미국)

> 한 줄 요약: GALA 1,880억 개 무단 발행, 약 450만 달러 탈취. 브리지 소유자·서명 키 유출 추정, 경위 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1218-GALA-GAMES-BRIDGE |
| 대상 | Gala Games (블록체인 게임 플랫폼, 미국) |
| 구분 | 해외 게임사 |
| 발생일 | 12.18 |
| 공개일 | 12.18 |
| 유형 | 가상자산 탈취 |
| 피해 | GALA 1,880억 개 무단 발행, 약 450만 달러 탈취 |
| 원인 | 브리지 소유자·서명 키 유출 추정, 경위 미공개 |
| 피해 규모 | 중간 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 (추정) |
| 무너진 통제 (실무 관점) | 계정·키·세션 (추정) |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 블록체인 게임 플랫폼 Gala Games의 솔라나·이더리움 브리지가 12월 18일 공격받아 GALA 약 1,880억 개가 무단 발행되고 다른 토큰도 빠져나갔습니다. 순이익은 약 450만 달러로 추산됩니다. [보도]
- 탈취 자금은 3시간 안에 대부분 Tornado Cash로 들어갔고 GALA 가격은 한때 22% 넘게 떨어졌습니다. 보도 시점까지 회사 설명은 없었습니다. [보도]

## 2. 공격 기법

- 이더리움 브리지가 멈춘 지 9분 뒤 같은 소유자 키로 다시 켜졌고, 유효한 서명이 붙은 출금 31건이 처리됐습니다. [보도] ([The Block, Gala Games hacker nets $4.5 million in exploit that researcher links to recent Fusionist attack (2026.12)](https://www.theblock.co/news/defi/2026-12-19-gala-games-hacker-nets-4-5-million-in-exploit-that-researcher-links-to-recent-fusionist-attack-456215))
- 온체인 분석가는 배포자 주소의 키가 유출된 것으로 보고 11월 Fusionist 브리지 공격과의 연관성을 제기했지만 확인되지는 않았습니다. [추정] ([The Block, Gala Games hacker nets $4.5 million in exploit that researcher links to recent Fusionist attack (2026.12)](https://www.theblock.co/news/defi/2026-12-19-gala-games-hacker-nets-4-5-million-in-exploit-that-researcher-links-to-recent-fusionist-attack-456215))
- 찾아본 곳: The Block, SlowMist 사고 목록.

## 3. 재발 방지 점검 포인트

- **정지 권한 분리:** 브리지 정지와 재가동 권한을 다른 키로 나눠, 키 하나가 유출돼도 다시 켜지 못하게 합니다.
- **다중 서명과 지연:** 발행과 대량 출금에 다중 서명과 시간 지연을 적용합니다.

## 참고 자료

- The Block, Gala Games hacker nets $4.5 million in exploit that researcher links to recent Fusionist attack (2026.12.19): https://www.theblock.co/news/defi/2026-12-19-gala-games-hacker-nets-4-5-million-in-exploit-that-researcher-links-to-recent-fusionist-attack-456215

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 2장 게임 표
