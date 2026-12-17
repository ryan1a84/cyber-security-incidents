# [사고 기록] TeamPCP Trivy·GitHub Actions 공급망 공격 (여러 나라)

> 한 줄 요약: 취약점 스캐너 Trivy 배포물 오염, 쓰는 곳마다 CI 비밀값 탈취. EU 집행위원회 침해로 이어짐.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0319-TEAMPCP-TRIVY |
| 대상 | TeamPCP Trivy·GitHub Actions 공급망 공격 (여러 나라) |
| 구분 | 해외 |
| 발생일 | 2.27 |
| 공개일 | 3.19 |
| 유형 | 공급망 |
| 피해 | Trivy 바이너리·GitHub Actions·Docker 이미지 변조, CI 비밀값 탈취 |
| 원인 | 불완전한 자격증명 교체로 남은 토큰 재사용 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 배포 무결성 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- Aqua Security가 오픈소스 취약점 스캐너 Trivy 배포 경로가 오염됐다고 3월 19~20일 공지했습니다 [공식].
- trivy-action 태그 대부분, setup-trivy 전 태그, Trivy v0.69.4 바이너리, 3월 22일 Docker Hub 이미지가 악성으로 바뀌었습니다 [공식].
- 이 공격으로 털린 AWS 키가 EU 집행위원회 침해로 이어졌고, 같은 조직이 npm·PyPI·OpenVSX 패키지까지 오염시켰다고 보도됐습니다 [보도].

## 2. 공격 기법

- 2월 말 공격자가 Trivy GitHub Actions 환경 설정 오류를 이용해 특권 토큰을 빼냈습니다. [공식] ([Aqua Security, Trivy Supply Chain Attack: What You Need to Know (2026.3)](https://www.aquasec.com/blog/trivy-supply-chain-attack-what-you-need-to-know/))
- 3월 1일 1차 사고를 공개하고 자격증명을 교체했지만 교체가 완전하지 않아 공격자 접근이 남았습니다. [공식] ([Aqua Security, Trivy Supply Chain Attack: What You Need to Know (2026.3)](https://www.aquasec.com/blog/trivy-supply-chain-attack-what-you-need-to-know/))
- 3월 19일 공격자는 탈취한 aqua-bot 계정으로 버전 태그를 악성 커밋으로 강제 푸시하고 악성 바이너리를 배포했습니다. [공식] ([Aqua Security, Trivy Supply Chain Attack: What You Need to Know (2026.3)](https://www.aquasec.com/blog/trivy-supply-chain-attack-what-you-need-to-know/))
- 악성코드는 클라우드 자격증명·SSH 키·Kubernetes 토큰·npm 토큰 등을 암호화해 유사 도메인으로 보냈습니다. [공식] ([Aqua Security, Trivy Supply Chain Attack: What You Need to Know (2026.3)](https://www.aquasec.com/blog/trivy-supply-chain-attack-what-you-need-to-know/))
- CERT-EU는 집행위원회 AWS 침해에 쓰인 키가 이 공격으로 탈취됐다고 밝혔습니다. [공식] ([BleepingComputer, CERT-EU: European Commission hack exposes data of 30 EU entities (2026.4)](https://www.bleepingcomputer.com/news/security/cert-eu-european-commission-hack-exposes-data-of-30-eu-entities/))

## 3. 재발 방지 점검 포인트

- **Actions 고정:** 외부 GitHub Actions는 태그가 아닌 전체 커밋 SHA로 고정합니다.
- **사고 뒤 교체:** 1차 사고 뒤엔 봇·CI 계정 토큰을 하나도 빠짐없이 폐기하고 남은 접근을 확인합니다.
- **CI 비밀값 최소화:** 파이프라인엔 단기 자격증명만 두고, 오염된 도구가 실행된 기간에 닿은 비밀값은 모두 교체합니다.

## 참고 자료

- Aqua Security, Trivy Supply Chain Attack: What You Need to Know (2026.3.22~4.1): https://www.aquasec.com/blog/trivy-supply-chain-attack-what-you-need-to-know/
- BleepingComputer, CERT-EU: European Commission hack exposes data of 30 EU entities (2026.4.3): https://www.bleepingcomputer.com/news/security/cert-eu-european-commission-hack-exposes-data-of-30-eu-entities/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
