# [사고 기록] 레드햇 npm 패키지 (@redhat-cloud-services, Miasma 웜, 미국)

> 한 줄 요약: 32개 패키지 96개 버전에 자격증명 탈취 코드. 직원 GitHub 계정 탈취 후 trusted publishing 악용.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0601-REDHAT-NPM-MIASMA |
| 대상 | 레드햇 npm 패키지 (@redhat-cloud-services, Miasma 웜, 미국) |
| 구분 | 해외 |
| 발생일 |  |
| 공개일 | 6.1 |
| 유형 | 공급망 |
| 피해 | 32개 패키지·96개 버전 백도어, 주간 11.7만 다운로드 |
| 원인 | 직원 GitHub 계정 탈취, OIDC trusted publishing 악용 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 배포 무결성 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 레드햇 `@redhat-cloud-services` npm 패키지 32개, 96개 버전에 설치 시 개발자 자격증명을 훔치는 코드가 들어갔습니다 [보도].
- 레드햇은 내부 개발 도구용 패키지에 한정되고 고객·파트너 환경과 운영 시스템 영향은 없다고 밝혔습니다 [공식].
- 5월 TeamPCP가 소스를 공개한 Mini Shai-Hulud의 변종 'Miasma'로, 같은 캠페인에 GitHub 저장소 309곳이 감염됐습니다 [보도].

## 2. 공격 기법

- Aikido는 공격자가 레드햇 직원 GitHub 계정을 탈취해 여러 저장소에 악성 커밋을 넣었다고 분석했습니다. [보도] ([BleepingComputer, Red Hat npm packages compromised to steal developer credentials (2026.6)](https://www.bleepingcomputer.com/news/security/red-hat-npm-packages-compromised-to-steal-developer-credentials/))
- 커밋은 GitHub Actions 워크플로를 추가해 GitHub에서 단기 OIDC 토큰을 받아 npm trusted publishing으로 백도어 버전을 배포했습니다. [보도] ([BleepingComputer, Red Hat npm packages compromised to steal developer credentials (2026.6)](https://www.bleepingcomputer.com/news/security/red-hat-npm-packages-compromised-to-steal-developer-credentials/))
- `preinstall` 스크립트가 4.2MB 난독화 `index.js`를 돌려 GitHub Actions 비밀값, AWS·GCP·Azure 키, Vault·쿠버네티스 토큰, npm·PyPI 토큰, SSH 키, `.env`를 노렸습니다. [보도] ([BleepingComputer, Red Hat npm packages compromised to steal developer credentials (2026.6)](https://www.bleepingcomputer.com/news/security/red-hat-npm-packages-compromised-to-steal-developer-credentials/))
- 레드햇은 직원 계정이 어떻게 탈취됐는지에 대한 질문에 답하지 않았습니다. [보도] ([BleepingComputer, Red Hat npm packages compromised to steal developer credentials (2026.6)](https://www.bleepingcomputer.com/news/security/red-hat-npm-packages-compromised-to-steal-developer-credentials/))

## 3. 재발 방지 점검 포인트

- **배포 워크플로:** trusted publishing을 쓰더라도 배포 워크플로 파일 변경은 보호 브랜치와 별도 승인으로만 허용합니다.
- **개발자 계정:** GitHub 조직에 하드웨어 키 기반 2단계 인증과 세션·토큰 만료를 강제합니다.
- **설치 스크립트:** 사내 빌드에서 `npm install --ignore-scripts`를 기본으로 두고 새 버전은 지연 반영합니다.

## 참고 자료

- BleepingComputer, Red Hat npm packages compromised to steal developer credentials (2026.6.1): https://www.bleepingcomputer.com/news/security/red-hat-npm-packages-compromised-to-steal-developer-credentials/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
