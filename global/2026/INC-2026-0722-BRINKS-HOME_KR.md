# [사고 기록] 브링크스 홈 (Brinks Home, 미국)

> 한 줄 요약: 미국 홈 보안 업체 내부 시스템 일부 침해. 공격자가 데이터 공개 예고, 경로·규모 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0722-BRINKS-HOME |
| 대상 | 브링크스 홈 (Brinks Home, 미국) |
| 구분 | 해외 |
| 발생일 | 7.20 |
| 공개일 | 7.22 |
| 유형 | 정보 유출 |
| 피해 | 내부 시스템 일부 침해, 데이터 공개 협박 |
| 원인 | 내부 시스템 무단 접근, 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 댈러스의 홈 보안 업체 브링크스 홈이 7월 20일 내부 시스템 일부에 무단 접근이 있었다고 7월 22일(수) 공개했습니다 [공식].
- 경보 관제 등 핵심 보안 서비스는 영향이 없었다고 밝혔습니다. 유출 항목과 대상자는 조사 중입니다.

## 2. 공격 기법

- 7월 20일 무단 접근을 처음 탐지하고 대응 절차를 가동해 외부 전문가를 불렀습니다. [공식] ([teiss, Brinks Home discloses cyberattack, says attacker threatens to release stolen data (2026.07)](https://www.teiss.co.uk/news/brinks-home-discloses-cyberattack-says-attacker-threatens-to-release-stolen-data-17888))
- 침입자는 접근한 정보를 공개하겠다고 밝혔고, 회사도 자료가 공개될 수 있다고 알렸습니다. [공식] ([teiss, Brinks Home discloses cyberattack, says attacker threatens to release stolen data (2026.07)](https://www.teiss.co.uk/news/brinks-home-discloses-cyberattack-says-attacker-threatens-to-release-stolen-data-17888))
- ShinyHunters가 Salesforce 기록 490만 건을 가져갔다고 주장했다는 정리가 있으나 회사는 확인하지 않았습니다. [주장] ([BlackFog, The State of Ransomware July 2026 (2026.08)](https://www.blackfog.com/the-state-of-ransomware-july-2026/))
- 찾아본 곳: teiss, BlackFog 7월 정리. 침투 방법·취약점 종류는 미공개.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 고객 관리(CRM) 같은 SaaS에 연결된 계정·연동 앱 권한부터 점검합니다.
- **대량 조회:** SaaS 고객 기록 대량 조회·내보내기를 탐지하는 알림을 켭니다.

## 참고 자료

- teiss, Brinks Home discloses cyberattack, says attacker threatens to release stolen data (2026.7.24): https://www.teiss.co.uk/news/brinks-home-discloses-cyberattack-says-attacker-threatens-to-release-stolen-data-17888
- BlackFog, The State of Ransomware July 2026 (2026.8): https://www.blackfog.com/the-state-of-ransomware-july-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
