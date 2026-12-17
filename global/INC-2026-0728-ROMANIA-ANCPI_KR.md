# [사고 기록] 루마니아 지적·부동산등기청 (ANCPI, 루마니아)

> 한 줄 요약: 국가 지적·등기 기관 랜섬웨어. 가상화 인프라 일부 암호화·삭제, 복구 일정 미정.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0728-ROMANIA-ANCPI |
| 대상 | 루마니아 지적·부동산등기청 (ANCPI, 루마니아) |
| 구분 | 해외 |
| 발생일 | 7.14 |
| 공개일 | 7.28 |
| 유형 | 랜섬웨어 |
| 피해 | 가상화 인프라 일부 암호화·삭제, 등기 업무 차질 |
| 원인 | 랜섬웨어, 침투 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 루마니아 정부가 7월 28일 보도자료에서 국가 지적·부동산등기청(ANCPI)이 7월 14일 랜섬웨어 공격을 받았다고 확인했습니다 [공식].
- 애플리케이션을 돌리는 가상화 인프라 일부가 암호화·삭제됐고, 완전 복구 일정은 나오지 않았습니다.
- 공개일은 열어 본 정부 확인 보도 기준입니다. ANCPI의 첫 장애 공지는 이보다 이를 수 있습니다.

## 2. 공격 기법

- 7월 14일 랜섬웨어 공격으로 ANCPI 애플리케이션이 올라간 가상화 인프라 일부가 영향을 받았습니다. [공식] ([Romania Insider, Romanian cadastre agency hit by ransomware attack (2026.07)](https://www.romania-insider.com/romania-ransomware-attack-cadastre-agency-july-2026))
- 기관 IT 인프라 일부가 암호화되고 삭제됐습니다. [공식] ([Romania Insider, Romanian cadastre agency hit by ransomware attack (2026.07)](https://www.romania-insider.com/romania-ransomware-attack-cadastre-agency-july-2026))
- 부동산·물권 기록을 담은 중앙 지적 DB는 손상되지 않았다고 정부가 밝혔습니다. [공식] ([Romania Insider, Romanian cadastre agency hit by ransomware attack (2026.07)](https://www.romania-insider.com/romania-ransomware-attack-cadastre-agency-july-2026))
- 찾아본 곳: Romania Insider, BlackFog 7월 정리. 침투 방법·취약점 종류는 미공개.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 가상화 관리 콘솔(vCenter·ESXi 등)에 닿는 계정과 외부 접속 경로를 점검합니다.
- **백업 분리:** 가상화 인프라가 통째로 지워져도 살릴 수 있게 오프라인·불변 백업을 따로 둡니다.

## 참고 자료

- Romania Insider, Romanian cadastre agency hit by ransomware attack (2026.7.28): https://www.romania-insider.com/romania-ransomware-attack-cadastre-agency-july-2026
- BlackFog, The State of Ransomware July 2026 (2026.8): https://www.blackfog.com/the-state-of-ransomware-july-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
