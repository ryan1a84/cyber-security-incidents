# [사고 기록] REXT (WonderGOO·신세이도·JEANS MATE 운영 소매, 일본)

> 한 줄 요약: 소매 체인 REXT 사내망 랜섬웨어 감염. 여러 브랜드 매장 일부 휴업, 결제는 현금만.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0810-REXT |
| 대상 | REXT (WonderGOO·신세이도·JEANS MATE 운영 소매, 일본) |
| 구분 | 해외 |
| 발생일 | 8.9 |
| 공개일 | 8.10 |
| 유형 | 랜섬웨어 |
| 피해 | WonderGOO·新星堂 등 일부 매장 휴업·서비스 제한 |
| 원인 | 사내 네트워크 랜섬웨어 감염, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- REXT 홀딩스는 8월 10일 자회사 REXT의 사내 네트워크 일부가 랜섬웨어 피해를 입었다고 공표했습니다 [공식].
- WonderGOO·WonderREX·新星堂·HAPiNS·JEANS MATE 등 매장이 일부 휴업하거나 서비스를 제한했고, JEANS MATE 매장은 원칙상 현금 결제만 받았습니다 [보도].
- ScanNetSecurity는 RIZAP의 "APORITO" 사업에도 시스템 장애가 났다고 전했습니다 [보도].

## 2. 공격 기법

- 8월 9일 REXT 사내 네트워크 시스템 일부에서 랜섬웨어에 의한 불법 접근 피해를 확인했습니다. [공식] ([ScanNetSecurity, REXT 랜섬웨어 공격으로 일부 매장 영향 (2026.8)](https://scan.netsecurity.ne.jp/article/2026/08/18/55952.html))
- 정보 유출 여부와 공격 그룹은 기사 기준으로 밝혀지지 않았습니다. [보도] ([ScanNetSecurity, REXT 랜섬웨어 공격으로 일부 매장 영향 (2026.8)](https://scan.netsecurity.ne.jp/article/2026/08/18/55952.html))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: ScanNetSecurity(REXT 1·2보 인용), ScanNetSecurity 8월 랜섬웨어 목록.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 매장 POS·재고 시스템과 본사 사무망의 연결 지점, VPN 등 외부 접속 장비부터 점검합니다.
- **피해 줄이기:** 매장 결제·판매가 본사 시스템 없이도 돌아가는 비상 운영 절차를 준비합니다.

## 참고 자료

- ScanNetSecurity, REXTにランサムウェア攻撃、WonderGOOや新星堂などの一部店舗に影響 (2026.8.18): https://scan.netsecurity.ne.jp/article/2026/08/18/55952.html
- ScanNetSecurity, 2026年8月のランサムウェア 記事一覧 (2026.8): https://scan.netsecurity.ne.jp/special/3308/202608/%E3%83%A9%E3%83%B3%E3%82%B5%E3%83%A0%E3%82%A6%E3%82%A7%E3%82%A2

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
