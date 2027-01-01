# [사고 기록] TanStack·Nx Console 공급망 연쇄 공격 (TeamPCP, 여러 나라)

> 한 줄 요약: npm 패키지 84개 버전 감염에서 GitHub·Grafana 내부 코드 유출로 번진 연쇄 공격.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0511-TANSTACK-SUPPLY-CHAIN |
| 대상 | TanStack·Nx Console 공급망 연쇄 공격 (TeamPCP, 여러 나라) |
| 구분 | 해외 |
| 발생일 | 5.11 전후 |
| 공개일 | 5.11 |
| 유형 | 공급망 |
| 피해 | npm 42개 패키지 감염, GitHub 내부 저장소 약 3,800개 유출 |
| 원인 | CI 캐시 오염으로 배포 토큰 탈취, 개발자 토큰 연쇄 악용 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 배포 무결성 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- TeamPCP가 5월 11일 전후 TanStack npm 패키지를 오염시키며 시작한 'Mini Shai-Hulud' 공격이 개발자 토큰을 타고 Nx Console 확장, GitHub, Grafana Labs로 번졌습니다 [보도]. 미스트랄 AI·UiPath·OpenSearch 패키지도 감염됐습니다 [보도].
- 연쇄 피해: 미스트랄 AI는 5.11~5.12 몇 시간 동안 변조된 SDK가 npm과 PyPI에 올라갔고 개발자 PC 한 대가 관련됐다고 밝혔습니다. 서비스 인프라 영향은 없다고 했습니다. [공식] ([Mistral AI, MAI-2026-002 (2026.05.14)](https://docs.mistral.ai/resources/security-advisories/MAI-2026-002.md))

## 2. 공격 기법

- 공격자는 TanStack 저장소를 포크해 PR을 열고, pull_request_target으로 도는 워크플로를 통해 릴리스용 pnpm 캐시를 오염시켰습니다. [보도] ([ThreatLocker, How Mini Shai-Hulud worm moved through supply chain (2026.05)](https://www.threatlocker.com/blog/how-mini-shai-hulud-worm-moved-through-supply-chain-impacting-github-nx-console-tanstack))
- 러너 메모리에서 GitHub Actions OIDC 토큰을 빼내 신뢰 게시자(trusted publisher) 관계로 42개 패키지 84개 버전을 올렸고, npm 토큰은 필요 없었습니다. [보도] ([ThreatLocker, How Mini Shai-Hulud worm moved through supply chain (2026.05)](https://www.threatlocker.com/blog/how-mini-shai-hulud-worm-moved-through-supply-chain-impacting-github-nx-console-tanstack))
- 여기서 탈취한 Nx 개발자 토큰으로 Nx Console VS Code 확장 18.95.0을 올렸고, 약 39분 만에 내려졌습니다. [보도] ([ThreatLocker, How Mini Shai-Hulud worm moved through supply chain (2026.05)](https://www.threatlocker.com/blog/how-mini-shai-hulud-worm-moved-through-supply-chain-impacting-github-nx-console-tanstack))
- GitHub 직원 PC가 이 확장을 실행해 내부 저장소 약 3,800개가 유출됐다고 GitHub가 확인했습니다. [공식] ([ThreatLocker, How Mini Shai-Hulud worm moved through supply chain (2026.05)](https://www.threatlocker.com/blog/how-mini-shai-hulud-worm-moved-through-supply-chain-impacting-github-nx-console-tanstack))
- Grafana는 5월 11일 토큰을 대거 교체했지만 하나를 놓쳐 코드가 유출됐고, 5월 16일 협박을 받았지만 거부했습니다. [공식] ([Cybersecurity Dive, Grafana Labs links GitHub environment breach to TanStack npm supply chain attack (2026.05.21)](https://www.cybersecuritydive.com/news/grafana-labs-github-environment-breach-tanstack-npm-supply-chain/820866/))
- 고객 운영 시스템과 저장소는 영향이 없었다고 Grafana가 밝혔습니다. [공식] ([Cybersecurity Dive, Grafana Labs links GitHub environment breach to TanStack npm supply chain attack (2026.05.21)](https://www.cybersecuritydive.com/news/grafana-labs-github-environment-breach-tanstack-npm-supply-chain/820866/))

## 3. 재발 방지 점검 포인트

- **CI 워크플로:** pull_request_target 워크플로에서 외부 PR 코드를 돌리지 않고, 릴리스 작업과 캐시를 공유하지 않습니다.
- **토큰 교체:** 침해 의심 시 저장소·CI 토큰을 목록으로 관리해 빠짐없이 바꾸고 교체 후 사용 이력을 확인합니다.
- **개발자 PC:** IDE 확장 설치를 허용 목록으로 묶고 새 버전 반영을 늦춥니다.

## 참고 자료

- Cybersecurity Dive, Grafana Labs links GitHub environment breach to TanStack npm supply chain attack (2026.05.21): https://www.cybersecuritydive.com/news/grafana-labs-github-environment-breach-tanstack-npm-supply-chain/820866/
- ThreatLocker, How Mini Shai-Hulud worm moved through supply chain (2026.05): https://www.threatlocker.com/blog/how-mini-shai-hulud-worm-moved-through-supply-chain-impacting-github-nx-console-tanstack
- CERT-EU, Cyber Brief 26-06 - May 2026 (2026.06): https://cert.europa.eu/publications/threat-intelligence/cb26-06/
- Mistral AI, TanStack 공급망 공격 권고 MAI-2026-002 (2026.05.14): https://docs.mistral.ai/resources/security-advisories/MAI-2026-002.md

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
