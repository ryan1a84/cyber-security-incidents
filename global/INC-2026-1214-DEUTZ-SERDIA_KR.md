# [사고 기록] DEUTZ (SerDia 엔진 진단 SW 업데이트, 독일)

> 한 줄 요약: 기업 수백 곳 단말 1천여 대에 정보 탈취 악성코드. 업데이트 서버(deutz-diagnose.de) 침해, 악성 스크립트 배포.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1214-DEUTZ-SERDIA |
| 대상 | DEUTZ (SerDia 엔진 진단 SW 업데이트, 독일) |
| 구분 | 해외 |
| 발생일 | 12.2 |
| 공개일 | 12.14 |
| 유형 | 공급망 |
| 피해 | 기업 수백 곳 단말 1천여 대에 정보 탈취 악성코드 |
| 원인 | 업데이트 서버(deutz-diagnose.de) 침해, 악성 스크립트 배포 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 배포 무결성 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 독일 엔진 제조사 DEUTZ의 엔진 진단 프로그램 SerDia 업데이트 경로로 악성코드가 퍼졌습니다. Microsoft는 기업 수백 곳의 단말 1천여 대가 영향을 받은 것으로 추산했습니다. [보도]
- Microsoft는 12월 2일 첫 감염, 3일 대량 유포를 확인하고 14일 공개했습니다. 보안업체 Field Effect는 4일 원인을 특정하지 못한 채 악성코드를 먼저 경고했습니다. [보도]

## 2. 공격 기법

- 공격자는 업데이트를 제공하는 deutz-diagnose.de를 침해해 스크립트를 올렸고, 같은 서버로 훔친 데이터를 받았습니다. 회사 대표 도메인은 영향받지 않았습니다. [보도] ([SecurityWeek, Supply Chain Attack on Engine Manufacturer Impacts Hundreds of Organizations (2026.12)](https://www.securityweek.com/supply-chain-attack-on-engine-manufacturer-impacts-hundreds-of-organizations/))
- 업데이트 프로그램이 VBScript를 시작 프로그램 폴더에 넣어 브라우저 저장 정보, Windows 자격증명, SSH·AWS·git 키, VPN·메일 설정을 모았습니다. [보도] ([SecurityWeek, Supply Chain Attack on Engine Manufacturer Impacts Hundreds of Organizations (2026.12)](https://www.securityweek.com/supply-chain-attack-on-engine-manufacturer-impacts-hundreds-of-organizations/))
- 수집 스크립트가 2시간 안에 7번 바뀌어 배포된 점을 근거로 Microsoft는 ARTEX 계열 AI 공격 도구로 자동화한 공격으로 봤습니다. [추정] ([SecurityWeek, Supply Chain Attack on Engine Manufacturer Impacts Hundreds of Organizations (2026.12)](https://www.securityweek.com/supply-chain-attack-on-engine-manufacturer-impacts-hundreds-of-organizations/))
- 찾아본 곳: SecurityWeek, Field Effect, Microsoft 보안 블로그 인용 보도.

## 3. 재발 방지 점검 포인트

- **업데이트 서명 검증:** 설비·진단 프로그램도 서명이 없는 업데이트 파일과 스크립트는 실행을 막습니다.
- **정비용 PC 분리:** 장비 진단 PC에는 업무 계정과 클라우드 키를 두지 않고 별도 망에서 씁니다.
- **감염 단말 자격증명 폐기:** 영향받은 단말은 재설치하고 그 PC에서 쓴 비밀번호, 세션, API 키를 모두 바꿉니다.

## 참고 자료

- SecurityWeek, Supply Chain Attack on Engine Manufacturer Impacts Hundreds of Organizations (2026.12.15): https://www.securityweek.com/supply-chain-attack-on-engine-manufacturer-impacts-hundreds-of-organizations/
- Field Effect, Credential-stealing VBS malware (2026.12.4): https://fieldeffect.com/blog/credential-stealing-vbs-malware-deutz

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
