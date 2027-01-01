# [사고 기록] 액센추어 (Accenture, 미국)

> 한 줄 요약: 해커가 소스코드·Azure 키 35GB 탈취를 주장하자 회사가 "고립된 사안, 원인 조치"라고 확인. 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0708-ACCENTURE |
| 대상 | 액센추어 (Accenture, 미국) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 7.8 |
| 유형 | 정보 유출 |
| 피해 | 내부 저장소 침해 확인, 35GB 탈취 주장 |
| 원인 | 내부 소스 저장소 무단 접근 주장, 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 해커가 PwnForums에 액센추어에서 35GB를 빼냈다며 판매 글을 올렸고, 회사는 SecurityWeek 문의에 사안을 인정했습니다 [공식].
- 회사는 "고립된 사안이며 원인을 조치했다", "운영과 서비스 제공엔 영향이 없다"고만 밝혔습니다.
- 탈취 내용은 공격자 주장이라 피해 규모를 작음으로 분류했습니다.

## 2. 공격 기법

- 액센추어는 "이 고립된 사안을 알고 있으며 그 원인을 조치했다"고 밝혔습니다. [공식] ([SecurityWeek, Accenture confirms data breach after hacker claims source code theft (2026.07)](https://www.securityweek.com/accenture-confirms-data-breach-after-hacker-claims-source-code-theft/))
- 공격자는 7월 초 Azure 접근 키·토큰, 설정 파일, RSA·SSH 키, 소스코드를 가져갔다고 주장하며, accenture.com 도메인으로 보이는 비공개 Azure DevOps 저장소 화면을 증거로 올렸습니다. [주장] ([SecurityWeek, Accenture confirms data breach after hacker claims source code theft (2026.07)](https://www.securityweek.com/accenture-confirms-data-breach-after-hacker-claims-source-code-theft/))
- 데이터를 어떻게 빼냈는지, 개인정보가 포함됐는지는 확인되지 않았습니다. [보도] ([SecurityWeek, Accenture confirms data breach after hacker claims source code theft (2026.07)](https://www.securityweek.com/accenture-confirms-data-breach-after-hacker-claims-source-code-theft/))
- 찾아본 곳: SecurityWeek, CM-Alliance 7월 정리. 침투 방법·취약점 종류는 미공개.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 소스 저장소와 CI/CD에 들어 있는 클라우드 키·토큰을 찾아 비밀 저장소(vault)로 옮기고 교체합니다.
- **저장소 접근:** 비공개 저장소 대량 복제(clone)·내보내기를 탐지하는 감사 로그 알림을 켭니다.

## 참고 자료

- SecurityWeek, Accenture confirms data breach after hacker claims source code theft (2026.7.8): https://www.securityweek.com/accenture-confirms-data-breach-after-hacker-claims-source-code-theft/
- CM-Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks in July 2026 (2026.8): https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-in-july-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
