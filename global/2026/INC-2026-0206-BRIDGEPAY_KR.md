# [사고 기록] BridgePay Network Solutions (미국)

> 한 줄 요약: 결제 게이트웨이 전면 중단, 가맹점·지자체 카드결제 불가. 랜섬웨어, 침투 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0206-BRIDGEPAY |
| 대상 | BridgePay Network Solutions (미국) |
| 구분 | 해외 |
| 발생일 | 미상 |
| 공개일 | 2.6 |
| 유형 | 랜섬웨어 |
| 피해 | 결제 게이트웨이 전면 중단, 가맹점·지자체 카드결제 불가 |
| 원인 | 랜섬웨어, 침투 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 미국 결제 대행사 BridgePay가 랜섬웨어로 결제 게이트웨이 전체가 멈췄습니다 [공식]. 이 게이트웨이를 쓰던 식당·소매점과 지자체 납부 포털이 한꺼번에 카드결제를 받지 못해, 한 업체 장애가 여러 조직으로 번진 연쇄 사고입니다 [보도].

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다.
- 2월 6일 보안 공지에서 전사 서비스 장애의 원인이 랜섬웨어라고 확인하고, 완전 복구 시점은 약속할 수 없다고 밝혔습니다. [공식] ([Infosecurity Magazine, BridgePay, 장애 원인이 랜섬웨어라고 확인 (2026.2)](https://www.infosecurity-magazine.com/news/bridgepay-confirms-ransomware/))
- 초기 포렌식 결과 카드 정보 유출은 없고, 공격자가 접근했을 수 있는 데이터는 암호화돼 있었다고 했습니다. [공식] ([Infosecurity Magazine, BridgePay, 장애 원인이 랜섬웨어라고 확인 (2026.2)](https://www.infosecurity-magazine.com/news/bridgepay-confirms-ransomware/))
- 플로리다주 팜베이시는 온라인 요금 납부 포털이 이 장애로 멈췄다고 알렸고, 여러 가맹점이 현금 결제만 받았습니다. [보도] ([Infosecurity Magazine, BridgePay, 장애 원인이 랜섬웨어라고 확인 (2026.2)](https://www.infosecurity-magazine.com/news/bridgepay-confirms-ransomware/))
- FBI·비밀경호국(USSS)과 함께 조사 중이라고 밝혔습니다. [보도] ([Kaseya, The Week in Breach News 02/18/26 (2026.2)](https://www.kaseya.com/blog/the-week-in-breach-news-02-18-26/))
- 찾아본 곳: BridgePay 공지 인용 보도(Infosecurity Magazine), Kaseya 주간 정리, CM-Alliance 2월 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 결제 중계처럼 여러 고객사가 기대는 시스템은 외부 노출 지점과 관리자 계정부터 점검합니다.
- **고객사 연속성:** 결제 대행사 장애에 대비해 예비 PG·오프라인 승인 절차를 미리 마련합니다.

## 참고 자료

- Infosecurity Magazine, BridgePay, 장애 원인이 랜섬웨어라고 확인 (2026.2): https://www.infosecurity-magazine.com/news/bridgepay-confirms-ransomware/
- Kaseya, The Week in Breach News 02/18/26 (2026.2): https://www.kaseya.com/blog/the-week-in-breach-news-02-18-26/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
