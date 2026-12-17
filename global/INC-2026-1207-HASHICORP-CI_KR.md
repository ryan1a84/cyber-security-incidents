# [사고 기록] HashiCorp CI 봇 계정 (미국)

> 한 줄 요약: 릴리스 서명키·토큰 다수 유출, 악성 릴리스 미확인. CI 봇 계정 2개 탈취, 경위 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1207-HASHICORP-CI |
| 대상 | HashiCorp CI 봇 계정 (미국) |
| 구분 | 해외 |
| 발생일 | 12.5 |
| 공개일 | 12.7 |
| 유형 | 공급망 |
| 피해 | 릴리스 서명키·토큰 다수 유출, 악성 릴리스 미확인 |
| 원인 | CI 봇 계정 2개 탈취, 경위 미공개 |
| 피해 규모 | 중간 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 (추정) |
| 무너진 통제 (실무 관점) | 배포 무결성 |
| ATT&CK 초기 침투 | T1078 (추정) |
| 근거 | [국외(보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 12월 5일 HashiCorp GitHub 봇 계정 2개가 12개 저장소에 비밀 탈취용 워크플로를 담은 브랜치를 올렸습니다 [보도].
- Aikido Security가 12월 7일 보고했고, 공격자가 운영·스테이징 릴리스 키, 서명 서비스 자격증명, Artifactory·Terraform Registry·GitHub·Vercel 토큰을 얻었다고 봤습니다 [보도].
- 기본 브랜치·릴리스·배포 사이트로 악성 코드가 나간 흔적은 없었습니다 [보도].

## 2. 공격 기법

- 임시 브랜치에 악성 워크플로를 넣고 PR로 테스트 작업을 돌려 CI 비밀을 빼냈습니다. 이후 브랜치를 지우고 PR을 닫았습니다. [보도] ([BleepingComputer, HashiCorp GitHub breach exposes keys used to publish software (2026.12.7)](https://bleepingcomputer.com/news/security/hashicorp-github-breach-exposes-keys-used-to-publish-software))
- 비밀은 인코딩해 공개 작업 로그에 남겨 GitHub 비밀 마스킹을 피했습니다. [보도] ([BleepingComputer, HashiCorp GitHub breach exposes keys used to publish software (2026.12.7)](https://bleepingcomputer.com/news/security/hashicorp-github-breach-exposes-keys-used-to-publish-software))
- 봇 계정을 어떻게 장악했는지는 공개되지 않았고, 기사 시점까지 HashiCorp·IBM 공식 발표는 없었습니다. [보도] ([BleepingComputer, HashiCorp GitHub breach exposes keys used to publish software (2026.12.7)](https://bleepingcomputer.com/news/security/hashicorp-github-breach-exposes-keys-used-to-publish-software))

## 3. 재발 방지 점검 포인트

- **봇 계정:** CI 봇 계정 토큰을 짧은 수명으로 바꾸고 PR 테스트 작업에서 릴리스 비밀에 못 닿게 합니다. (추정 경로 기준)
- **서명키 분리:** 릴리스 서명은 별도 서명 서비스에서만 하고 CI에 키를 두지 않습니다.
- **사용자 쪽:** 서명이 유효해도 바로 믿지 말고 버전을 고정한 채 자격증명 교체 공지를 기다립니다.

## 참고 자료

- BleepingComputer, HashiCorp GitHub breach exposes keys used to publish software (2026.12.7): https://bleepingcomputer.com/news/security/hashicorp-github-breach-exposes-keys-used-to-publish-software

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
