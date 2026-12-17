# [사고 기록] 아날로그 디바이스 (Analog Devices, 미국)

> 한 줄 요약: 미국 반도체 기업 SEC 8-K 공시. 6월 무단 접근으로 파일 반출, 7월 별도 사안도 조사.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0729-ANALOG-DEVICES |
| 대상 | 아날로그 디바이스 (Analog Devices, 미국) |
| 구분 | 해외 |
| 발생일 | 6.23 |
| 공개일 | 7.29 |
| 유형 | 정보 유출 |
| 피해 | 일부 파일 반출, 범위 미확정 |
| 원인 | 일부 시스템 무단 접근, 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 아날로그 디바이스가 SEC 8-K에서 6월 23일 일부 시스템 무단 접근을 확인했고 파일이 반출됐다고 공시했습니다 [공식].
- 7월 26일엔 이와 무관한 별도 보안 사안을 알게 돼 진위와 범위를 따지는 중이라고 밝혔습니다.
- 공개일은 공시일(7.29 추정, 기사 7.30의 "수요일") 기준입니다.

## 2. 공격 기법

- 6월 23일 일부 시스템 무단 접근을 확인하고 외부 전문가·수사기관과 대응했습니다. 조사 중 "일부 파일"이 반출된 사실을 찾았습니다. [공식] ([The Record, Analog Devices discloses data breach (2026.07)](https://therecord.media/analog-devices-semiconductor-company-data-breach))
- 회사가 아는 한 데이터가 공개되거나 사기에 쓰이진 않았고, 사업에 중대한 영향은 없을 것으로 봤습니다. [공식] ([The Record, Analog Devices discloses data breach (2026.07)](https://therecord.media/analog-devices-semiconductor-company-data-breach))
- ExfilSquad가 고객 관련 기록 57만 건을 가져갔다고 주장했습니다. 회사는 이 주장에 답하지 않았습니다. [주장] ([The Record, Analog Devices discloses data breach (2026.07)](https://therecord.media/analog-devices-semiconductor-company-data-breach))
- 찾아본 곳: The Record, BlackFog 7월 정리. 침투 방법·취약점 종류는 미공개.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 외부에 노출된 시스템과 고객 데이터 저장소 접근 계정부터 점검합니다.
- **반출 탐지:** 조사 중에야 반출을 찾은 만큼, 대용량 외부 전송을 실시간으로 잡는 기준을 둡니다.

## 참고 자료

- The Record, Analog Devices discloses data breach (2026.7.30): https://therecord.media/analog-devices-semiconductor-company-data-breach
- BlackFog, The State of Ransomware July 2026 (2026.8): https://www.blackfog.com/the-state-of-ransomware-july-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
