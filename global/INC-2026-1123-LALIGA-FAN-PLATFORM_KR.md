# [사고 기록] 라리가 (팬 서비스 플랫폼, 스페인)

> 한 줄 요약: 디지털 서비스 등록 팬 개인정보 유출, 규모 미공개. 리그·구단 공용 팬 서비스 플랫폼 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1123-LALIGA-FAN-PLATFORM |
| 대상 | 라리가 (팬 서비스 플랫폼, 스페인) |
| 구분 | 해외 |
| 발생일 | 11.14~11.16 |
| 공개일 | 11.23 |
| 유형 | 정보 유출 |
| 피해 | 디지털 서비스 등록 팬 개인정보 유출, 규모 미공개 |
| 원인 | 리그·구단 공용 팬 서비스 플랫폼 접근, 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 스페인 프로축구 라리가가 리그와 일부 구단이 같이 쓰는 팬 서비스 플랫폼에서 등록 사용자 개인정보가 빠져나갔다고 발표했습니다 [공식].
- 유출 항목과 인원은 자세히 밝히지 않았습니다 [보도].

## 2. 공격 기법

- 11월 14~16일 공격이 있었고 보안팀이 16일 차단했습니다. [공식] ([BankInfoSecurity, Breach Roundup: OpenRouter Suspends AI Providers Over Leaks (2026.11)](https://www.bankinfosecurity.com/breach-roundup-openrouter-suspends-ai-providers-over-leaks-a-33535))
- 침해는 해당 플랫폼에 그쳤고 다른 시스템과 경기 운영은 영향이 없다고 했습니다. [공식] ([BankInfoSecurity, Breach Roundup: OpenRouter Suspends AI Providers Over Leaks (2026.11)](https://www.bankinfosecurity.com/breach-roundup-openrouter-suspends-ai-providers-over-leaks-a-33535))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: BankInfoSecurity 주간 정리, Cyber Management Alliance 11월 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 여러 구단이 함께 쓰는 플랫폼의 관리자 계정과 외부 API부터 점검합니다.
- **구단별 분리:** 구단별 팬 데이터를 다른 구단 권한으로 볼 수 없게 나눕니다.

## 참고 자료

- BankInfoSecurity, Breach Roundup: OpenRouter Suspends AI Providers Over Leaks (2026.11.26): https://www.bankinfosecurity.com/breach-roundup-openrouter-suspends-ai-providers-over-leaks-a-33535
- Cyber Management Alliance, November 2026: Major Cyber Attacks, Data Breaches, Ransomware Attacks (2026.12): https://www.cm-alliance.com/cybersecurity-blog/cyber-attacks-breaches-ransomware-november-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
