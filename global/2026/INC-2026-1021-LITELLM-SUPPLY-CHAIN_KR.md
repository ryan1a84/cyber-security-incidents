# [사고 기록] LiteLLM 공급망 PyPI·Docker (여러 나라)

> 한 줄 요약: 악성 1.107.0이 PyPI·Docker에 배포, 다운로드 수 미공개. 공개 저장소에 남은 관리자 키로 개발자 토큰을 훔쳐 릴리스 파이프라인 장악.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1021-LITELLM-SUPPLY-CHAIN |
| 대상 | LiteLLM 공급망 PyPI·Docker (여러 나라) |
| 구분 | 해외 |
| 발생일 | 10.21 |
| 공개일 | 10.21 |
| 유형 | 공급망 |
| 피해 | 악성 1.107.0 배포(PyPI 약 1시간 43분), 다운로드 수 미공개 |
| 원인 | 공개 저장소에 남은 관리자 키로 개발자 토큰 탈취, 릴리스 파이프라인 장악 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 배포 무결성 |
| ATT&CK 초기 침투 | T1199 (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-30 |

## 1. 사건 개요

- 10월 21일 LiteLLM 1.107.0 악성 버전이 PyPI와 Docker Hub·GHCR에 배포됐습니다 [공식].
- PyPI에는 약 1시간 43분, Docker Hub에는 약 2시간 34분 노출됐습니다. 다운로드 수는 공개되지 않았습니다 [공식].
- 엔터프라이즈 전용 레지스트리 고객은 영향이 없었습니다 [공식].

## 2. 공격 기법

- 공격자는 개발자 3명의 GitHub CLI 자격증명을 쥐고 있었고, 조직 소유자 토큰으로 브랜치 보호를 끈 뒤 릴리스 워크플로를 바꿨습니다. [공식] ([LiteLLM, Contained: Oct 21, 2026 LiteLLM release v1.107.0 Compromised (2026.10)](https://docs.litellm.ai/blog/security-incident-oct-21-2026))
- 시작은 5월 27일 공개 저장소에 올라간 내부 LiteLLM Agent Platform의 관리자 키였습니다. 공격자는 10월 10일 이 키로 조직 소유자의 GitHub CLI 토큰을 얻고, 이어 CI 비밀값과 다른 관리자 2명의 토큰까지 빼냈습니다. 토큰이 LiteLLM 로그에서 나왔다는 첫 추정은 회사가 10월 23일 바로잡았습니다. [공식] ([LiteLLM, The attack chain behind the v1.107.0 LiteLLM release (2026.10.23)](https://docs.litellm.ai/blog/security-incident-oct-21-2026-attack-chain))
- 빌드는 이름이 비슷한 공격자 저장소(Berri-AI/litellm)를 원천으로 돌았고, 이후 워크플로 기록이 지워졌습니다. [공식] ([LiteLLM, Contained: Oct 21, 2026 LiteLLM release v1.107.0 Compromised (2026.10)](https://docs.litellm.ai/blog/security-incident-oct-21-2026))
- 악성 패키지는 cook.pth·sitecustomize.py로 파이썬이 뜰 때마다 클라우드·AI 키를 훔치고 매시간 원격 코드를 받아 실행했습니다. [보도] ([BleepingComputer, LiteLLM release pipeline hacked to distribute info-stealer malware (2026.10.22)](https://www.bleepingcomputer.com/news/security/litellm-release-pipeline-hacked-to-distribute-info-stealer-malware/))

## 3. 재발 방지 점검 포인트

- **릴리스 권한:** 배포 권한을 최소로 두고, 브랜치 보호 해제·워크플로 변경에 별도 승인을 겁니다.
- **공개 저장소의 키:** 커밋에 들어간 키를 자동으로 찾아 바로 폐기하고, 내부 배포는 인터넷에서 뗍니다.
- **패키지 사용자:** 의존성 버전을 고정하고 새 버전은 늦춰 반영합니다. 감염 시 닿을 수 있던 키를 모두 바꿉니다.

## 참고 자료

- LiteLLM, Contained: Oct 21, 2026 LiteLLM release v1.107.0 Compromised (2026.10): https://docs.litellm.ai/blog/security-incident-oct-21-2026
- BleepingComputer, LiteLLM release pipeline hacked to distribute info-stealer malware (2026.10.22): https://www.bleepingcomputer.com/news/security/litellm-release-pipeline-hacked-to-distribute-info-stealer-malware/
- LiteLLM, The attack chain behind the v1.107.0 LiteLLM release (2026.10.23): https://docs.litellm.ai/blog/security-incident-oct-21-2026-attack-chain

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
