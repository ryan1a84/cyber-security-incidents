# [사고 기록] 미국 우정청 (USPS, 미국)

> 한 줄 요약: 내부 시스템 침입 확인, 유출 항목·규모는 미확인. 시스템에서 의심 활동 탐지, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1222-USPS |
| 대상 | 미국 우정청 (USPS, 미국) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 12.22 |
| 유형 | 무단 접근 |
| 피해 | 내부 시스템 침입 확인, 유출 항목·규모는 미확인 |
| 원인 | 시스템에서 의심 활동 탐지, 경로 미공개 |
| 피해 규모 | 중간 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 미국 우정청이 시스템에서 의심 활동을 발견해 사이버 공격을 조사하고 차단했다고 밝혔습니다. 침입 시점은 답하지 않았습니다. [보도]
- 조직 전체로 번진 흔적은 없고, 연말 배송과 시스템은 정상이라고 설명했습니다. [보도]
- 갈취 조직 The Cabal은 고객·직원·재무 데이터를 훔쳤다며 대량 발송 업체 기록, 주소, 직원 명부, 우편요금 결제 기록이 담긴 샘플을 올렸습니다. 우정청은 이 주장이 맞는지 밝히지 않았습니다. [주장]

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. [보도] ([The Record, USPS contained cyberattack after suspicious activity (2026.12)](https://therecord.media/usps-contained-cyberattack-after-suspicious-activity))
- 찾아본 곳: CyberScoop, The Record.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 경로가 나오기 전까지 외부에 열린 업무 시스템의 패치와 관리자 계정 접속 기록을 먼저 확인합니다.
- **데이터베이스 반출 감시:** 고객·직원·정산 데이터베이스에서 표 단위 대량 내려받기를 탐지하고 차단합니다.
- **데이터 분리:** 대량 발송 고객, 직원 명부, 결제 기록을 서로 다른 계정과 망에 두어 한 번에 빠져나가지 않게 합니다.

## 참고 자료

- CyberScoop, USPS confirms cyberattack, The Cabal extortion group claims data theft (2026.12.22): https://cyberscoop.com/usps-confirms-cyberattack-the-cabal-extortion-group-data-theft/
- The Record, USPS contained cyberattack after suspicious activity (2026.12.22): https://therecord.media/usps-contained-cyberattack-after-suspicious-activity

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
