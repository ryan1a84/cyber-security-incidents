# [사고 기록] Target (미국)

> 한 줄 요약: 내부 소스코드·개발 문서가 Gitea에 공개, 직원들이 진본 확인. 경위 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0112-TARGET |
| 대상 | Target (미국) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 1.12 |
| 유형 | 소스코드 유출 |
| 피해 | 내부 소스코드·개발 문서 공개(공격자 주장 860GB) |
| 원인 | 유출 경위 미공개(침해·내부자 불명) |
| 피해 규모 | 중간 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 미국 유통사 Target의 내부 소스코드와 개발 문서가 1월 12일 Gitea 저장소에 올라왔고, 여러 직원이 진본이라고 확인했다고 BleepingComputer가 보도했습니다 [보도]. Target은 질의에 답하지 않았습니다.

## 2. 공격 기법

- 1월 12일 Gitea에 Target 내부 코드와 개발 문서를 담은 저장소 여러 개가 올라왔습니다. [보도] ([Security Magazine, Target's source code confirmed stolen: Why does this matter? (2026.1)](https://www.securitymagazine.com/articles/102075-targets-source-code-confirmed-stolen-why-does-this-matter))
- 공격자는 전체 분량을 약 860GB라고 주장했습니다. [주장] ([Security Magazine, Target's source code confirmed stolen: Why does this matter? (2026.1)](https://www.securitymagazine.com/articles/102075-targets-source-code-confirmed-stolen-why-does-this-matter))
- 1월 13일 기준 여러 직원이 자료가 진본이라고 확인했고, Target은 파일을 내리고 Git 서버를 외부에서 접근하지 못하게 막았습니다. [보도] ([Security Magazine, Target's source code confirmed stolen: Why does this matter? (2026.1)](https://www.securitymagazine.com/articles/102075-targets-source-code-confirmed-stolen-why-does-this-matter))
- 침해인지 내부자 유출인지는 밝혀지지 않았습니다. [보도] ([Security Magazine, Target's source code confirmed stolen: Why does this matter? (2026.1)](https://www.securitymagazine.com/articles/102075-targets-source-code-confirmed-stolen-why-does-this-matter))
- 침투 방법·취약점 종류는 미공개. 찾아본 곳: Security Magazine(BleepingComputer 1.12 보도 인용), Security Magazine 1월 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 사내 Git 서버의 외부 노출 여부와 접근 계정·토큰부터 점검합니다.
- **코드 저장소 감시:** 저장소 대량 복제(clone)·내려받기를 계정별로 기록하고 이상량에 경보를 겁니다.
- **비밀값 정리:** 코드에 박힌 키·비밀번호를 찾아 회수하고 비밀 관리 도구로 옮깁니다.

## 참고 자료

- Security Magazine, Target's source code confirmed stolen: Why does this matter? (2026.1): https://www.securitymagazine.com/articles/102075-targets-source-code-confirmed-stolen-why-does-this-matter
- Security Magazine, 7 data breaches, exposures to know about: January 2026 (2026.2): https://www.securitymagazine.com/articles/102110-7-data-breaches-exposures-to-know-about-january-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
