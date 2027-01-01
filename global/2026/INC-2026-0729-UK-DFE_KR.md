# [사고 기록] 영국 교육부 (DfE, 영국)

> 한 줄 요약: 교육부 헬프데스크·튜링 장학 포털 60.7만 건 연락처 유출, ExfilSquad 협박. 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0729-UK-DFE |
| 대상 | 영국 교육부 (DfE, 영국) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 7.29 |
| 유형 | 정보 유출 |
| 피해 | 헬프데스크·튜링 포털 연락처 60.7만 건 유출 |
| 원인 | 대민 포털 2곳 침해, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 영국 교육부가 헬프데스크 셀프서비스 포털과 해외 연수 지원 포털(Turing Scheme) 2곳이 뚫렸다고 확인했습니다 [공식].
- ExfilSquad가 60만 건 넘는 데이터를 가져갔다며 몸값을 요구했습니다. 교육부는 60.7만 건이 사람 수가 아니라 데이터 줄 수이고, 고객 응대용 연락처라고 밝혔습니다.
- 같은 조직이 경찰 법률 데이터베이스(PNLD) 약 13.5만 건도 털었다고 주장했습니다 [주장].

## 2. 공격 기법

- 헬프데스크 셀프서비스 포털과 Turing Scheme 포털이 영향을 받았고, 교육부는 신속히 차단했다고 밝혔습니다. [공식] ([The Record, UK Department for Education confirms data theft (2026.07)](https://therecord.media/united-kingdom-ransomware-education))
- 유출 항목은 교장·대학 교직원·공무원의 이름·직함·전화번호 등 고객 응대 연락처입니다. [보도] ([ITPro, Head teacher data accessed in Department for Education cyber attack (2026.07)](https://itpro.com/security/data-breaches/head-teacher-data-accessed-in-department-for-education-cyber-attack))
- ExfilSquad는 시스템 암호화 없이 데이터 공개를 걸고 몸값을 요구했습니다. [주장] ([The Record, UK Department for Education confirms data theft (2026.07)](https://therecord.media/united-kingdom-ransomware-education))
- 침투 방법·취약점 종류는 미공개. 찾아본 곳: The Record, ITPro. [보도] ([ITPro, Head teacher data accessed in Department for Education cyber attack (2026.07)](https://itpro.com/security/data-breaches/head-teacher-data-accessed-in-department-for-education-cyber-attack))

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 대민 포털·헬프데스크 시스템의 관리자 계정과 외부 노출 API부터 점검합니다.
- **연락처 DB:** 문의 처리에 쓰는 연락처는 보관 기한을 정해 지우고, 대량 조회를 탐지합니다.

## 참고 자료

- The Record, 영국 교육부 데이터 탈취 확인 (2026.7.30): https://therecord.media/united-kingdom-ransomware-education
- ITPro, 영국 교육부 사이버 공격 (2026.7.30): https://itpro.com/security/data-breaches/head-teacher-data-accessed-in-department-for-education-cyber-attack

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
