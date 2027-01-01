# [사고 기록] 수세인트마리시 (온타리오주, 캐나다)

> 한 줄 요약: 재산세 온라인 납부 중단, 과거 로그 속 개인정보 탈취. Microsoft 웹 서버 취약점 악용 뒤 로그 파일 암호화.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1222-SAULT-STE-MARIE |
| 대상 | 수세인트마리시 (온타리오주, 캐나다) |
| 구분 | 해외 |
| 발생일 | 12.21 탐지 |
| 공개일 | 12.22 |
| 유형 | 랜섬웨어 |
| 피해 | 재산세 온라인 납부 중단, 과거 로그 속 개인정보 탈취 |
| 원인 | Microsoft 웹 서버 취약점 악용 뒤 로그 파일 암호화 |
| 피해 규모 | 중간 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 온타리오주 수세인트마리시는 12월 21일 온라인 민원 서비스(Virtual City Hall) 서버가 랜섬웨어 공격을 받은 사실을 알고 다음 날 재산세 온라인 납부를 내렸습니다. [보도]
- 2019년, 2021년, 2022년, 2024년 웹 서버 로그에 남아 있던 일부 이용자의 개인정보가 빠져나갔습니다. 피해 인원은 확인 중입니다. [보도]
- 해당 서버는 시 핵심망 밖에 있어 다른 업무는 정상 운영됐습니다. [보도]

## 2. 공격 기법

- 외부인이 서비스를 돌리던 Microsoft 웹 서버의 취약점을 악용해 로그 파일을 빼내고 암호화한 뒤 협박 메시지를 남겼습니다. 취약점 번호는 공개되지 않았습니다. [보도] ([BNN Bloomberg, Ransomware attack forces City of Sault Ste. Marie to take online property tax service offline (2026.12)](https://www.bnnbloomberg.ca/business/technology/2026/12/23/ransomware-attack-forces-city-of-sault-ste-marie-to-take-online-property-tax-service-offline/))
- 찾아본 곳: BNN Bloomberg.

## 3. 재발 방지 점검 포인트

- **로그에 개인정보 남기지 않기:** 시험·업그레이드 때 켠 상세 로그는 작업 뒤 끄고, 개인정보가 든 로그는 바로 지웁니다.
- **웹 서버 패치:** 대민 서비스용 웹 서버는 치명 취약점 패치를 하루 안에 적용합니다.

## 참고 자료

- BNN Bloomberg, Ransomware attack forces City of Sault Ste. Marie to take online property tax service offline (2026.12.22): https://www.bnnbloomberg.ca/business/technology/2026/12/23/ransomware-attack-forces-city-of-sault-ste-marie-to-take-online-property-tax-service-offline/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
