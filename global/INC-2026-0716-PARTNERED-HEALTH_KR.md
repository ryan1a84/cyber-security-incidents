# [사고 기록] 파트너드 헬스 (Partnered Health, 호주)

> 한 줄 요약: 호주 1차 의료 체인 네트워크 일부 침해로 환자 정보 접근. INC Ransom이 게시, 법원 금지명령 확보.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0716-PARTNERED-HEALTH |
| 대상 | 파트너드 헬스 (Partnered Health, 호주) |
| 구분 | 해외 |
| 발생일 | 6.23 |
| 공개일 | 7.16 |
| 유형 | 랜섬웨어 |
| 피해 | 여러 클리닉 환자 개인정보 접근, 11개 파일 공개 |
| 원인 | 네트워크 일부 침해(INC Ransom 주장), 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 60곳이 넘는 클리닉을 운영하는 호주 파트너드 헬스가 6월 23일 공격을 7월 16일 처음 공개했습니다 [공식].
- 이후 피해 환자가 더 확인돼 직접 통지하고 있고, 탈취 데이터 접근을 막는 법원 금지명령을 받았습니다.

## 2. 공격 기법

- 회사는 "네트워크 일부"에 영향을 준 사고라고 밝혔고, 침투 방법은 공개하지 않았습니다. [공식] ([Cyber Daily, Partnered Health responds to INC Ransom data breach claims (2026.08)](https://www.cyberdaily.au/security/13986-exclusive-partnered-health-responds-to-inc-ransom-data-breach-claims))
- 공격자가 개인정보가 담겼다는 파일 11개를 온라인에 올렸고, 회사는 진위와 내용을 확인 중입니다. [공식] ([Cyber Daily, Partnered Health responds to INC Ransom data breach claims (2026.08)](https://www.cyberdaily.au/security/13986-exclusive-partnered-health-responds-to-inc-ransom-data-breach-claims))
- INC Ransom이 7월 30일 유출 사이트에 회사를 올렸습니다. 최소 21개 클리닉이 노출됐을 수 있다고 보도됐습니다. [주장] ([Cyber Daily, Partnered Health responds to INC Ransom data breach claims (2026.08)](https://www.cyberdaily.au/security/13986-exclusive-partnered-health-responds-to-inc-ransom-data-breach-claims))
- 찾아본 곳: Cyber Daily, BlackFog 7월 정리. 침투 방법·취약점 종류는 미공개.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 클리닉과 본사를 잇는 원격 접속 경로와 공용 계정부터 점검합니다.
- **클리닉 분리:** 한 곳이 뚫려도 다른 클리닉 환자 데이터로 번지지 않게 접근 범위를 나눕니다.

## 참고 자료

- Cyber Daily, Partnered Health responds to INC Ransom data breach claims (2026.8.3): https://www.cyberdaily.au/security/13986-exclusive-partnered-health-responds-to-inc-ransom-data-breach-claims
- BlackFog, The State of Ransomware July 2026 (2026.8): https://www.blackfog.com/the-state-of-ransomware-july-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
