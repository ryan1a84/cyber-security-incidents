# [사고 기록] Circle Health Group (민간 병원 그룹, 영국)

> 한 줄 요약: 전산 일부 차단·전화 연결 차질, 환자 정보 접근 여부 미확인. 사이버 공격, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1231-CIRCLE-HEALTH |
| 대상 | Circle Health Group (민간 병원 그룹, 영국) |
| 구분 | 해외 |
| 발생일 | 12.26 확인 |
| 공개일 | 12.31 |
| 유형 | 서비스 중단 |
| 피해 | 전산 일부 차단·전화 연결 차질, 환자 정보 접근 여부 미확인 |
| 원인 | 사이버 공격, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2027-01-02 |

## 1. 사건 개요

- 12.26: 공격을 알고 전산 일부를 내렸습니다. 병원은 계속 엽니다. [보도]
- 12.31: 사고가 알려졌습니다. 잉글랜드·스코틀랜드·웨일스에 병원을 둔 그룹입니다. [보도]
- 랜섬웨어 조직 Wasp가 12.27 유출 사이트에 올렸습니다. 회사는 공격자를 밝히지 않았습니다. [주장]

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. [보도] ([BritBrief, Circle Health Group shuts systems after cyber attack (2026.12.31)](https://britbrief.co.uk/crime/cybercrime/circle-health-group-shuts-systems-after-cyber-attack.html))
- 찾아본 곳: BritBrief, UKNIP, Hacked.com, Cybersixt.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 원격 접속 계정과 협력 업체 연결부터 끊고 점검합니다.
- **진료 연속성:** 예약 명단을 매일 오프라인으로 뽑아 둡니다.

## 참고 자료

- BritBrief, Circle Health Group shuts systems after cyber attack (2026.12.31): https://britbrief.co.uk/crime/cybercrime/circle-health-group-shuts-systems-after-cyber-attack.html
- UKNIP, Circle Health Group cyber incident (2027.1.1): https://uknip.co.uk/news/uk/uk-news/circle-health-group-cyber-incident-hospital-appointments/
- Hacked.com, Wasp extortion claims (2026.12.28): https://hacked.com/news/wasp-extortion-claims-lausanne-circle-health-january-deadline/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
