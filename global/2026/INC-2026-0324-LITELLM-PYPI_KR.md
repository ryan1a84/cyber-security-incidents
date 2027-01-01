# [사고 기록] LiteLLM PyPI 패키지 변조 (TeamPCP, 여러 나라)

> 한 줄 요약: 하루 340만 회 내려받는 AI 라이브러리에 인포스틸러가 심겨 배포. Trivy 침해의 연쇄 피해.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0324-LITELLM-PYPI |
| 대상 | LiteLLM PyPI 패키지 변조 (TeamPCP, 여러 나라) |
| 구분 | 해외 |
| 발생일 | 3.24 |
| 공개일 | 3.24 |
| 유형 | 공급망 |
| 피해 | 악성 1.82.7·1.82.8 배포, 클라우드·SSH·K8s 자격증명 탈취 |
| 원인 | TeamPCP 연쇄 침해로 PyPI 배포 권한 탈취 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 (추정) |
| 무너진 통제 (실무 관점) | 배포 무결성 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정) |
| 근거 | [국외(보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- AI 모델 게이트웨이 라이브러리 LiteLLM의 PyPI 패키지 1.82.7·1.82.8이 3월 24일 악성코드를 담아 배포됐다가 삭제됐습니다 [보도].
- TeamPCP의 Trivy 공급망 침해에서 이어진 연쇄 피해로 보도됐습니다 [보도].

## 2. 공격 기법

- 1.82.7은 import 시점에, 1.82.8은 litellm_init.pth 파일로 파이썬이 시작될 때마다 페이로드를 실행했습니다. [보도] ([BleepingComputer, Popular LiteLLM PyPI package backdoored to steal credentials, auth tokens (2026.3)](https://www.bleepingcomputer.com/news/security/popular-litellm-pypi-package-compromised-in-teampcp-supply-chain-attack/))
- 페이로드는 SSH 키, AWS·GCP·Azure 자격증명, Kubernetes 토큰, .env, CI/CD 비밀값, 지갑 정보를 모아 공격자 도메인으로 보냈습니다. [보도] ([BleepingComputer, Popular LiteLLM PyPI package backdoored to steal credentials, auth tokens (2026.3)](https://www.bleepingcomputer.com/news/security/popular-litellm-pypi-package-compromised-in-teampcp-supply-chain-attack/))
- Kubernetes 노드에 특권 파드를 띄워 옆으로 번지려 했고, "System Telemetry Service"로 위장한 systemd 서비스를 심었습니다. [보도] ([BleepingComputer, Popular LiteLLM PyPI package backdoored to steal credentials, auth tokens (2026.3)](https://www.bleepingcomputer.com/news/security/popular-litellm-pypi-package-compromised-in-teampcp-supply-chain-attack/))
- PyPI 배포 자격증명을 어떻게 얻었는지는 확인되지 않았고, 외부 출처는 데이터 유출 약 50만 건을 말했으나 검증되지 않았습니다. [보도] ([BleepingComputer, Popular LiteLLM PyPI package backdoored to steal credentials, auth tokens (2026.3)](https://www.bleepingcomputer.com/news/security/popular-litellm-pypi-package-compromised-in-teampcp-supply-chain-attack/))

## 3. 재발 방지 점검 포인트

- **배포 자격증명:** 패키지 배포는 오래 사는 API 토큰 대신 Trusted Publishing(OIDC)으로 바꾸고, 침해가 알려진 CI 도구와 연결된 토큰은 바로 폐기합니다. (추정 경로 기준)
- **의존성 고정:** 운영 환경은 해시 고정(lock) 버전만 설치하고, 새 버전은 지연 반영합니다.
- **피해 줄이기:** 감염 버전이 돈 서버의 모든 비밀값을 교체하고 kube-system 네임스페이스의 낯선 파드를 찾습니다.

## 참고 자료

- BleepingComputer, Popular LiteLLM PyPI package backdoored to steal credentials, auth tokens (2026.3.24): https://www.bleepingcomputer.com/news/security/popular-litellm-pypi-package-compromised-in-teampcp-supply-chain-attack/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
