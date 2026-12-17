# [사고 기록] 티알프 빙상경기장 (Thialf, 네덜란드)

> 한 줄 요약: 네덜란드 대표 빙상경기장 랜섬웨어. 내부 문서·직원 정보 탈취 주장, The Gentlemen 소행 보도.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0724-THIALF |
| 대상 | 티알프 빙상경기장 (Thialf, 네덜란드) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 7.24 |
| 유형 | 랜섬웨어 |
| 피해 | 전산 잠김, 직원 정보·계약서 탈취 주장 |
| 원인 | 랜섬웨어(The Gentlemen 추정), 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 헤이렌베인의 빙상경기장 티알프가 랜섬웨어 공격을 받았다고 RTL Nieuws에 확인했습니다 [보도].
- 공격자는 전산 복구와 데이터 비공개를 조건으로 돈을 요구했고, 티알프는 협상 중이라고 밝혔습니다. 예정 행사는 그대로 진행합니다.

## 2. 공격 기법

- 공격자는 경기장 전산 접근을 되돌려 주고 탈취 데이터를 공개하지 않는 대가로 돈을 요구했습니다. [보도] ([NL Times, Thialf ice skating stadium hit by ransomware attack (2026.07)](https://nltimes.nl/2026/07/24/thialf-ice-skating-stadium-hit-ransomware-attack))
- 공격자는 내부 문서·직원 정보·재무 계약서를 가져갔다고 주장합니다. [주장] ([NL Times, Thialf ice skating stadium hit by ransomware attack (2026.07)](https://nltimes.nl/2026/07/24/thialf-ice-skating-stadium-hit-ransomware-attack))
- RTL Nieuws 조사로는 2025년 여름부터 활동한 The Gentlemen 소행이며, 네덜란드 피해 기관으로는 여덟 번째입니다. [보도] ([NL Times, Thialf ice skating stadium hit by ransomware attack (2026.07)](https://nltimes.nl/2026/07/24/thialf-ice-skating-stadium-hit-ransomware-attack))
- 찾아본 곳: NL Times, BlackFog 7월 정리. 침투 방법·취약점 종류는 미공개.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 외부에 노출된 원격 접속(VPN·RDP)과 관리자 계정 다중 인증부터 확인합니다.
- **백업:** 전산이 잠겨도 행사·예약 업무를 살릴 수 있게 오프라인 백업을 둡니다.

## 참고 자료

- NL Times, Thialf ice skating stadium hit by ransomware attack (2026.7.24): https://nltimes.nl/2026/07/24/thialf-ice-skating-stadium-hit-ransomware-attack
- BlackFog, The State of Ransomware July 2026 (2026.8): https://www.blackfog.com/the-state-of-ransomware-july-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
