# [사고 기록] 슈타들러 레일 (Stadler Rail, 스위스)

> 한 줄 요약: 협력사와 함께 쓰는 파일 교환 플랫폼이 탈취 계정으로 뚫려 기술 문서 유출. 1천만 스위스프랑 요구 거부.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0721-STADLER-RAIL |
| 대상 | 슈타들러 레일 (Stadler Rail, 스위스) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 7.21 |
| 유형 | 정보 유출 |
| 피해 | 협력사 기술 문서 유출, 1천만 스위스프랑 요구 |
| 원인 | 협력사 공유 파일 교환 플랫폼 계정 탈취 |
| 피해 규모 | 중간 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 스위스 철도차량 제조사 슈타들러가 협력사와 함께 쓰는 데이터 교환 플랫폼이 뚫렸다고 밝혔습니다 [공식]. 자사 IT 시스템과 생산은 영향이 없었습니다.
- Everest 조직이 1천만 스위스프랑(약 1,230만 달러)을 요구했고, 회사는 지급을 거부하고 형사 고소했습니다.
- 털린 건 협력사 소유 기술 문서이고 주요 개인정보는 없었다고 밝혔습니다.

## 2. 공격 기법

- 7월 중순, 협력사와 공유하는 데이터 교환 플랫폼에 침입해 협력사 기술 정보를 가져갔습니다. [공식] ([BleepingComputer, Swiss rail giant Stadler rejects $12.3M ransom demand after cyberattack (2026.07)](https://bleepingcomputer.com/news/security/swiss-rail-giant-stadler-rejects-123m-ransom-demand-after-cyberattack))
- 탈취한 플랫폼 로그인 자격증명이 침입 경로였습니다. [보도] ([The Record, Stadler refuses Everest ransom demand (2026.07)](https://therecord.media/stadler-refuses-everest-ransom-demand))
- Check Point도 외부 파일 공유 플랫폼 자격증명 탈취로 정리했습니다. [보도] ([Check Point Research, Threat Intelligence News 2026-07-27 (2026.07)](https://research.checkpoint.com/wp-content/uploads/2026/07/Threat_Intelligence_News_2026-07-27.pdf))
- Everest가 1천만 스위스프랑을 요구했고, 회사는 어떤 경우에도 지급하지 않겠다고 했습니다. [공식] ([BleepingComputer, Swiss rail giant Stadler rejects $12.3M ransom demand after cyberattack (2026.07)](https://bleepingcomputer.com/news/security/swiss-rail-giant-stadler-rejects-123m-ransom-demand-after-cyberattack))

## 3. 재발 방지 점검 포인트

- **공유 플랫폼 계정:** 협력사와 같이 쓰는 파일 교환 플랫폼에도 MFA와 IP 제한을 걸고, 협력사 계정을 주기적으로 정리합니다.
- **보관 기한:** 공유 플랫폼에 올린 설계·기술 문서는 작업 끝나면 지우고 다운로드 로그를 봅니다.

## 참고 자료

- The Record, Stadler, Everest 몸값 요구 거부 (2026.7.22): https://therecord.media/stadler-refuses-everest-ransom-demand
- BleepingComputer, Stadler 1,230만 달러 몸값 거부 (2026.7.22): https://bleepingcomputer.com/news/security/swiss-rail-giant-stadler-rejects-123m-ransom-demand-after-cyberattack
- Check Point Research, Threat Intelligence News (2026.7.27): https://research.checkpoint.com/wp-content/uploads/2026/07/Threat_Intelligence_News_2026-07-27.pdf

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
