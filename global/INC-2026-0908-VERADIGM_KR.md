# [사고 기록] Veradigm (협력사 경유, 미국)

> 한 줄 요약: 의료 IT 업체 Veradigm의 고객 서비스용 API 자격증명이 협력사 환경에서 털려 환자 데이터가 복사됨. 일부 SSN 포함, The Gentlemen이 350만 건 주장.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0908-VERADIGM |
| 대상 | Veradigm (협력사 경유, 미국) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 9.8 |
| 유형 | 정보 유출 |
| 피해 | 고객사 환자 개인정보 유출, 일부 SSN 포함(규모 미공개) |
| 원인 | 협력사 환경에서 탈취된 API 자격증명으로 환자 데이터 복사 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- Veradigm(옛 Allscripts)은 미국 의료 IT 업체입니다. 9월 8일 8-K로, 이름을 밝히지 않은 협력사 사고 때문에 일부 고객사의 환자 데이터가 복사됐다고 공시했습니다 [공식].
- 일부 환자는 사회보장번호(SSN)가 포함됐고 진료 정보는 아니라고 했습니다. 공식 피해 인원은 미공개이고, The Gentlemen 조직이 350만 건을 주장했습니다 [보도].

## 2. 공격 기법

- 공격자는 협력사 환경에서 Veradigm 고객 서비스용 API의 자격증명을 얻어, 그 API로 환자 데이터를 복사했습니다. [공식] ([HIPAA Journal, Veradigm Data Breach (2026.9)](https://www.hipaajournal.com/veradigm-data-breach-2026/))
- 회사는 API만 접근됐고 서버·DB 등 다른 시스템은 침해되지 않았다고 했습니다. [공식] ([HIPAA Journal, Veradigm Data Breach (2026.9)](https://www.hipaajournal.com/veradigm-data-breach-2026/))
- The Gentlemen이 9월 5일 유출 사이트에 Veradigm을 올리고 이름·주소·전화·이메일 등을 가져갔다며 몸값을 요구했습니다. 350만 건은 공격자 주장입니다. [주장] ([HIPAA Journal, Veradigm Data Breach (2026.9)](https://www.hipaajournal.com/veradigm-data-breach-2026/))
- CM Alliance도 협력사에서 탈취한 자격증명으로 API에 접근한 사고로 정리했습니다. [보도] ([CM Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks: September 2026 (2026.10)](https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-september-2026))

## 3. 재발 방지 점검 포인트

- **협력사 API 키:** 협력사에 준 API 자격증명은 IP 제한·짧은 만료를 걸고, 협력사 환경에 평문으로 두지 않게 합니다.
- **API 이상 호출:** 한 자격증명이 평소보다 많은 환자 레코드를 조회하면 즉시 차단·알림합니다.
- **피해 줄이기:** 고객 서비스용 API 응답에서 SSN 같은 식별번호는 빼거나 가립니다.

## 참고 자료

- HIPAA Journal, Veradigm Data Breach (2026.9.10): https://www.hipaajournal.com/veradigm-data-breach-2026/
- CM Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks: September 2026 (2026.10): https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-september-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
