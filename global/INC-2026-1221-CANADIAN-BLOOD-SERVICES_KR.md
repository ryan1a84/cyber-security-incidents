# [사고 기록] 캐나다 혈액원 Canadian Blood Services (캐나다)

> 한 줄 요약: 헌혈 예약 등 온라인 서비스 중단, 채혈은 정상. 내부망 무단 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1221-CANADIAN-BLOOD-SERVICES |
| 대상 | 캐나다 혈액원 Canadian Blood Services (캐나다) |
| 구분 | 해외 |
| 발생일 | 12.21 탐지 |
| 공개일 | 12.21 |
| 유형 | 무단 접근 |
| 피해 | 헌혈 예약 등 온라인 서비스 중단, 채혈은 정상 |
| 원인 | 내부망 무단 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 캐나다 혈액원은 12월 21일 전산 장애를 발견했고, 내부망 무단 접근이 원인이라고 밝혔습니다. [보도]
- 일부 시스템 접속을 막아 헌혈 예약 등 온라인 서비스가 중단됐습니다. 헌혈의 집은 문을 열었고 예약 없이 온 헌혈자도 받았습니다. [보도]
- 정보가 악용된 증거는 없다고 했으며 조사는 진행 중입니다. [보도]

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. [보도] ([The Canadian Press(Castanet), Canadian Blood Services responding to cybersecurity breach; donor centres still open (2026.12)](https://www.castanet.net/news/Canada/641989/Canadian-Blood-Services-responding-to-cybersecurity-breach-donor-centres-still-open))
- 찾아본 곳: The Canadian Press(Castanet).

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 혈액 재고·검사 시스템은 헌혈자 웹 서비스와 다른 망에 두어 한쪽 침해가 공급까지 번지지 않게 합니다.
- **현장 접수 절차:** 예약 시스템이 멈춰도 채혈을 이어 가도록 종이 접수와 헌혈자 확인 절차를 준비합니다.

## 참고 자료

- The Canadian Press(Castanet), Canadian Blood Services responding to cybersecurity breach; donor centres still open (2026.12.22): https://www.castanet.net/news/Canada/641989/Canadian-Blood-Services-responding-to-cybersecurity-breach-donor-centres-still-open

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
