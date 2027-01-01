# [사고 기록] Resolv Labs (USR 스테이블코인, 글로벌)

> 한 줄 요약: 발행 승인 개인키가 탈취돼 무담보 스테이블코인 8천만 달러어치가 찍혀 나감.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0322-RESOLV-USR |
| 대상 | Resolv Labs (USR 스테이블코인, 글로벌) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 3.22 |
| 유형 | 가상자산 탈취 |
| 피해 | 무담보 USR 약 8천만 달러 발행, ETH 약 2,450만 달러 인출 |
| 원인 | 탈취된 개인키로 발행 승인, 발행 상한 검증 없음 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- DeFi 플랫폼 Resolv의 스테이블코인 USR이 무단 발행으로 페깅이 깨지고 약 26센트까지 떨어졌습니다 [보도].
- Resolv는 "탈취된 개인키"로 인프라에 무단 접근이 있었다고 밝히고 앱을 일시 중지했습니다 [공식].

## 2. 공격 기법

- 공격자는 USDC 10만~20만 달러를 넣고 USR 발행 기능을 써서 무담보 USR 약 8천만 달러어치를 만들었습니다. [보도] ([The Record, Resolv DeFi 플랫폼 2,450만 달러 탈취 (2026.3)](https://therecord.media/hacker-breaches-resolv-defi-25-million?web_view=true))
- Chainalysis는 발행량을 승인하는 별도 서비스의 개인키가 탈취됐고, 시스템이 발행 상한을 강제하지 않았다고 분석했습니다. [보도] ([The Record, Resolv DeFi 플랫폼 2,450만 달러 탈취 (2026.3)](https://therecord.media/hacker-breaches-resolv-defi-25-million?web_view=true))
- 공격자는 USR을 약 11,408 ETH(약 2,450만 달러)로 바꿨습니다. [보도] ([The Record, Resolv DeFi 플랫폼 2,450만 달러 탈취 (2026.3)](https://therecord.media/hacker-breaches-resolv-defi-25-million?web_view=true))
- Resolv는 나머지를 돌려주면 10%를 주겠다고 제안하고 거래소 동결·법적 대응을 예고했습니다. [공식] ([The Record, Resolv DeFi 플랫폼 2,450만 달러 탈취 (2026.3)](https://therecord.media/hacker-breaches-resolv-defi-25-million?web_view=true))

## 3. 재발 방지 점검 포인트

- **발행 승인 키:** 발행 승인 키는 HSM·다중 서명으로 보관해 키 하나로 승인되지 않게 합니다.
- **상한 검증:** 컨트랙트 쪽에서 담보 대비 발행 상한을 강제해 키가 털려도 무한 발행이 안 되게 합니다.
- **이상 발행 차단:** 평소보다 큰 발행·대량 스왑을 자동으로 멈추는 차단 장치를 둡니다.

## 참고 자료

- The Record, Resolv DeFi 플랫폼 2,450만 달러 탈취 (2026.3.24): https://therecord.media/hacker-breaches-resolv-defi-25-million?web_view=true

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
