# [사고 기록] Quantum Systems (독일 군용 드론) (독일)

> 한 줄 요약: 지상통제 SW 업데이트에 악성코드, 연방군 드론 예방 운용 중지. 벤더 업데이트(QBase)에 악성코드 삽입, 침투 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1112-QUANTUM-SYSTEMS |
| 대상 | Quantum Systems (독일 군용 드론) (독일) |
| 구분 | 해외 |
| 발생일 | 10월 말 탐지 |
| 공개일 | 11.12 |
| 유형 | 공급망 |
| 피해 | 지상통제 SW 업데이트에 악성코드, 연방군 드론 예방 운용 중지 |
| 원인 | 벤더 업데이트(QBase)에 악성코드 삽입, 침투 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 배포 무결성 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 독일 드론 업체 Quantum Systems가 10월 말 공격을 탐지해 당국에 신고했다고 밝혔습니다 [공식].
- 지상통제 SW QBase 업데이트에 악성코드가 들어갔고, 연방군은 예방 차원에서 드론 운용을 멈췄다가 재개했습니다 [보도].

## 2. 공격 기법

- 슈피겔에 따르면 악성 업데이트가 연방군과 다른 고객의 서버까지 갔지만 드론 자체를 감염시키지는 않았습니다. [보도] ([The Register, Quantum Systems drones back in the air after malware scare (2026.11)](https://www.theregister.com/security/2026/11/13/quantum-systems-drones-back-in-the-air-after-malware-scare/5309658))
- 회사는 운용을 멈춘 고객은 연방군뿐이고 전 세계 기체가 정상 운용 중이라고 밝혔습니다. [공식] ([The Register, Quantum Systems drones back in the air after malware scare (2026.11)](https://www.theregister.com/security/2026/11/13/quantum-systems-drones-back-in-the-air-after-malware-scare/5309658))
- 업데이트 배포 과정에 어떻게 들어갔는지는 공개되지 않았습니다. [보도] ([The Register, Quantum Systems drones back in the air after malware scare (2026.11)](https://www.theregister.com/security/2026/11/13/quantum-systems-drones-back-in-the-air-after-malware-scare/5309658))

## 3. 재발 방지 점검 포인트

- **업데이트 서명:** 지상통제 SW 업데이트는 오프라인 키로 서명하고 고객 측에서 서명을 검증합니다.
- **배포 서버:** 빌드·배포 서버 접근 계정을 분리하고 배포 파일 해시를 빌드 결과와 대조합니다.
- **고객 측:** 군·공공 고객은 업데이트를 격리 환경에서 먼저 검사한 뒤 반영합니다.

## 참고 자료

- The Register, Quantum Systems drones back in the air after malware scare (2026.11.13): https://www.theregister.com/security/2026/11/13/quantum-systems-drones-back-in-the-air-after-malware-scare/5309658

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
