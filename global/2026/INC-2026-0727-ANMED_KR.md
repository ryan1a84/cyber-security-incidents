# [사고 기록] 앤메드 (AnMed, 미국)

> 한 줄 요약: 사우스캐롤라이나 의료 체인 악성코드 감염. 종양·영상 진료 중단, 예정 시술 취소, 72시간 협박 보도.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0727-ANMED |
| 대상 | 앤메드 (AnMed, 미국) |
| 구분 | 해외 |
| 발생일 | 7.26 |
| 공개일 | 7.27 |
| 유형 | 랜섬웨어 |
| 피해 | 종양·영상 등 외래 진료 중단, 예정 시술 취소 |
| 원인 | 네트워크 악성코드 감염, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 미국 사우스캐롤라이나의 의료 체인 앤메드가 7월 26일(일) 악성코드로 네트워크 장애가 났다고 밝혔습니다 [공식].
- 다음 날 종양·방사선 진료와 영상 검사, 외래 진료가 닫히고 예정 시술이 취소됐습니다. 응급실·검사실 등은 운영했습니다.

## 2. 공격 기법

- 회사는 "네트워크에 영향을 주는 악성코드 관련 사이버보안 장애"를 겪고 있다고 밝혔습니다. [공식] ([Healthcare IT News, AnMed given 72 hours to respond to demands in ransomware incident (2026.07)](https://www.healthcareitnews.com/news/anmed-given-72-hours-respond-demands-ransomware-incident))
- 병원 PC에 블루스크린이 떴다는 환자 증언이 있었고, IT 시스템과 인터넷 접속이 끊겼습니다. [보도] ([Healthcare IT News, AnMed given 72 hours to respond to demands in ransomware incident (2026.07)](https://www.healthcareitnews.com/news/anmed-given-72-hours-respond-demands-ransomware-incident))
- "72시간 안에 돈을 내지 않으면 정보를 공개한다"는 요구가 있었다는 증언이 보도됐습니다. 회사는 확인하지 않았습니다. [보도] ([Healthcare IT News, AnMed given 72 hours to respond to demands in ransomware incident (2026.07)](https://www.healthcareitnews.com/news/anmed-given-72-hours-respond-demands-ransomware-incident))
- 찾아본 곳: Healthcare IT News, BlackFog 7월 정리. 침투 방법·취약점 종류는 미공개.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 원격 접속 장비와 외부 노출 서버 패치 상태, 관리자 계정 다중 인증부터 확인합니다.
- **진료 연속성:** 전산이 멈춰도 응급·필수 진료를 이어 갈 종이 기반 절차를 미리 훈련합니다.

## 참고 자료

- Healthcare IT News, AnMed given 72 hours to respond to demands in ransomware incident (2026.7.27): https://www.healthcareitnews.com/news/anmed-given-72-hours-respond-demands-ransomware-incident
- BlackFog, The State of Ransomware July 2026 (2026.8): https://www.blackfog.com/the-state-of-ransomware-july-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
