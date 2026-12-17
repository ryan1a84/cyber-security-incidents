# [사고 기록] Rackspace Spot (쿠버네티스 플랫폼, 미국)

> 한 줄 요약: 고객 쿠버네티스 클러스터 접근·시크릿 열람, 플랫폼 종료. 탈취 자격증명으로 Spot 플랫폼 일부 접근.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1124-RACKSPACE-SPOT |
| 대상 | Rackspace Spot (쿠버네티스 플랫폼, 미국) |
| 구분 | 해외 |
| 발생일 | 11.17 (11.18 고객 제보로 확인) |
| 공개일 | 11.24 |
| 유형 | 클라우드 침해 |
| 피해 | 고객 쿠버네티스 클러스터 접근·시크릿 열람, 플랫폼 종료 |
| 원인 | 탈취 자격증명으로 Spot 플랫폼 일부 접근 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- Rackspace가 탈취 자격증명으로 Spot 플랫폼 일부와 고객 쿠버네티스 클러스터가 뚫렸다고 확인했습니다 [공식].
- 관리 콘솔 접근을 막았다가 복구했지만 Spot 서비스는 12월 8일 종료하기로 했습니다 [공식].

## 2. 공격 기법

- 공격자는 무단 워크로드를 만들고 쿠버네티스 Secret을 읽었으며 노드·스토리지 볼륨을 조회했습니다. [공식] ([BankInfoSecurity, Breach Roundup: OpenRouter Suspends AI Providers Over Leaks (2026.11)](https://www.bankinfosecurity.com/breach-roundup-openrouter-suspends-ai-providers-over-leaks-a-33535))
- 스토리지 볼륨 파일에도 접근했을 수 있어 고객에게 API·리프레시 토큰, kubeconfig, 저장 시크릿을 노출된 것으로 다루라고 안내했습니다. [공식] ([BankInfoSecurity, Breach Roundup: OpenRouter Suspends AI Providers Over Leaks (2026.11)](https://www.bankinfosecurity.com/breach-roundup-openrouter-suspends-ai-providers-over-leaks-a-33535))
- 11월 18일 고객 제보로 침입을 알았고, 핵심 인프라와는 분리된 환경이라고 했습니다. [공식] ([BankInfoSecurity, Breach Roundup: OpenRouter Suspends AI Providers Over Leaks (2026.11)](https://www.bankinfosecurity.com/breach-roundup-openrouter-suspends-ai-providers-over-leaks-a-33535))

## 3. 재발 방지 점검 포인트

- **플랫폼 자격증명:** 고객 클러스터를 관리하는 운영 자격증명에 MFA와 짧은 만료를 겁니다.
- **워크로드 감시:** 고객 클러스터에 새 워크로드나 Secret 대량 조회가 생기면 바로 경보합니다.
- **고객 키:** 침해 시 고객 토큰과 kubeconfig를 한 번에 무효화할 수 있게 합니다.

## 참고 자료

- BankInfoSecurity, Breach Roundup: OpenRouter Suspends AI Providers Over Leaks (2026.11.26): https://www.bankinfosecurity.com/breach-roundup-openrouter-suspends-ai-providers-over-leaks-a-33535
- Cyber Management Alliance, November 2026: Major Cyber Attacks, Data Breaches, Ransomware Attacks (2026.12): https://www.cm-alliance.com/cybersecurity-blog/cyber-attacks-breaches-ransomware-november-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
