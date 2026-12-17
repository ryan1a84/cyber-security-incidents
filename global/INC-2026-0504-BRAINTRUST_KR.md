# [사고 기록] 브레인트러스트 (AI 평가 플랫폼, 미국)

> 한 줄 요약: AWS 계정 무단 접근으로 고객 AI API 키 노출 우려, 전 고객에 키 교체 요청. 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0504-BRAINTRUST |
| 대상 | 브레인트러스트 (AI 평가 플랫폼, 미국) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 5.4 |
| 유형 | 정보 유출 |
| 피해 | 고객 AI 모델 API 키 노출 우려, 전 고객 키 교체 |
| 원인 | AWS 클라우드 계정 무단 접근, 경로 조사 중 |
| 피해 규모 | 중간 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- AI 평가 스타트업 브레인트러스트가 5월 4일 고객 메일, 5월 5일 홈페이지 공지로 AWS 계정 무단 접근을 알렸습니다 [공식]. 이 계정에는 고객이 외부 AI 모델을 부를 때 쓰는 API 키가 저장돼 있었습니다 [보도].

## 2. 공격 기법

- 브레인트러스트는 AWS 계정 하나에서 무단 접근을 확인했고, 해당 계정을 잠그고 관련 시스템 접근을 제한한 뒤 내부 비밀값을 교체했다고 밝혔습니다. [공식] ([TechCrunch, AI evaluation startup Braintrust confirms breach, tells every customer to rotate sensitive keys (2026.05)](https://techcrunch.com/2026/05/06/ai-evaluation-startup-braintrust-confirms-breach-tells-every-customer-to-rotate-sensitive-keys/))
- 영향을 받은 고객은 1곳으로 확인됐지만, 전 고객에게 저장된 API 키를 교체하라고 요청했습니다. [공식] ([TechCrunch, AI evaluation startup Braintrust confirms breach, tells every customer to rotate sensitive keys (2026.05)](https://techcrunch.com/2026/05/06/ai-evaluation-startup-braintrust-confirms-breach-tells-every-customer-to-rotate-sensitive-keys/))
- 회사 대변인은 사고는 확인했지만 현재까지 침해 증거는 없다고 했고, 원인은 조사 중이라고 했습니다. [보도] ([TechCrunch, AI evaluation startup Braintrust confirms breach, tells every customer to rotate sensitive keys (2026.05)](https://techcrunch.com/2026/05/06/ai-evaluation-startup-braintrust-confirms-breach-tells-every-customer-to-rotate-sensitive-keys/))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: TechCrunch, CM Alliance 5월 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 고객 비밀값을 담은 클라우드 계정의 접근 키·관리자 권한부터 점검합니다.
- **고객 키 보관:** 고객 API 키는 KMS로 암호화해 두고, 키 조회·복호화 호출을 경보로 받습니다.

## 참고 자료

- TechCrunch, AI evaluation startup Braintrust confirms breach, tells every customer to rotate sensitive keys (2026.05.06): https://techcrunch.com/2026/05/06/ai-evaluation-startup-braintrust-confirms-breach-tells-every-customer-to-rotate-sensitive-keys/
- CM Alliance, Biggest Cyber Attacks, Data Breaches & Ransomware Attacks of May 2026 (2026.06): https://cm-alliance.com/cybersecurity-blog/biggest-cyber-attacks-data-breaches-ransomware-attacks-of-may-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
