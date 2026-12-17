# [사고 기록] 유니버시티시티 (미주리주, 미국)

> 한 줄 요약: 세인트루이스 근교 시 "서버 문제"라던 장애가 사이버 공격으로 확인. 요금·카드 결제·건축 허가 한 달 넘게 차질.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0722-UNIVERSITY-CITY-MO |
| 대상 | 유니버시티시티 (미주리주, 미국) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 7.22 |
| 유형 | 서비스 중단 |
| 피해 | 요금·카드 결제·건축 허가 등 온라인 행정 장기 중단 |
| 원인 | 시 네트워크 공격, 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 미주리주 유니버시티시티가 몇 주 동안 "서버 문제"라고 하던 장애가 사이버 공격이었다고 7월 22일(수) 확인했습니다 [공식].
- 요금 납부와 모든 카드 결제(주차 위반·쓰레기 수거 등), 건축 허가가 수작업으로 돌아갔고 완전 복구 일정은 없습니다. 치안 업무는 영향이 없었습니다.

## 2. 공격 기법

- 시는 네트워크가 "악의적 의도"로 공격받아 네트워크 연결이 끊기고 여러 핵심 시스템·온라인 서비스 접근이 막혔다고 밝혔습니다. [공식] ([GovTech, Cyber attack behind monthlong outage in St. Louis suburb (2026.07)](https://www.govtech.com/security/cyber-attack-behind-monthlong-outage-in-st-louis-suburb))
- 개인정보가 빠져나가기 전에 악성 활동을 멈췄고, 개인정보 접근 증거는 없다고 했습니다. [공식] ([GovTech, Cyber attack behind monthlong outage in St. Louis suburb (2026.07)](https://www.govtech.com/security/cyber-attack-behind-monthlong-outage-in-st-louis-suburb))
- 시 공지는 6월 17일부터 올라왔고, 봄부터 온라인 납부 장애를 겪었다는 주민 증언도 있습니다. [보도] ([GovTech, Cyber attack behind monthlong outage in St. Louis suburb (2026.07)](https://www.govtech.com/security/cyber-attack-behind-monthlong-outage-in-st-louis-suburb))
- 찾아본 곳: GovTech(St. Louis Post-Dispatch), BlackFog 7월 정리. 침투 방법·취약점 종류는 미공개.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 외부 노출 서버 패치 상태와 원격 접속 계정부터 점검합니다.
- **공지:** 장애 원인이 공격일 가능성이 보이면 확인 전이라도 주민에게 사칭·결제 사기 주의를 먼저 알립니다.

## 참고 자료

- GovTech, Cyber attack behind monthlong outage in St. Louis suburb (2026.7.23): https://www.govtech.com/security/cyber-attack-behind-monthlong-outage-in-st-louis-suburb
- BlackFog, The State of Ransomware July 2026 (2026.8): https://www.blackfog.com/the-state-of-ransomware-july-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
