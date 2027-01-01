# [사고 기록] 싱가포르 토지청 (SLA, 싱가포르)

> 한 줄 요약: IBM이 관리하던 개발·테스트 환경이 뚫려 약 7만 명 이름·NRIC 유출. 테스트 세트에 비식별 안 된 실데이터가 있었음.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0703-SINGAPORE-LAND-AUTHORITY |
| 대상 | 싱가포르 토지청 (SLA, 싱가포르) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 7.3 |
| 유형 | 정보 유출 |
| 피해 | 약 7만 명 이름·NRIC·부동산 주소 유출 |
| 원인 | 위탁사(IBM) 관리 테스트 환경 무단 접근, 실데이터 잔존 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 자산·데이터 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [국외(공식)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 싱가포르 토지청이 IBM으로부터 IBM 관리 클라우드 환경 무단 접근 사실을 통보받고 7월 3일 공개했습니다 [공식].
- 뚫린 곳은 등기 시스템(STARS·ELS)의 개발·시스템 통합 테스트 환경입니다. 운영 시스템과는 분리돼 있어 등기 기록은 영향이 없었다고 밝혔습니다.
- NRIC는 주민번호급 식별번호라 피해 규모를 큼으로 분류했습니다.

## 2. 공격 기법

- IBM이 SLA의 STARS·ELS 개발·통합 테스트 환경을 관리했고, 이 환경에 무단 접근이 있었습니다. [공식] ([SLA, Security Incident Involving an IBM-managed Cloud Environment (2026.07)](https://www.sla.gov.sg/news/press-release/security-incident-involving-an-ibm-managed-cloud-environment-/))
- 테스트 세트는 비식별된 가짜 데이터만 담아야 했지만, 비식별되지 않은 개인정보가 섞여 있었습니다. 이 세트는 1998년에 만들어져 이후 계속 갱신됐습니다. [공식] ([SLA, Security Incident Involving an IBM-managed Cloud Environment (2026.07)](https://www.sla.gov.sg/news/press-release/security-incident-involving-an-ibm-managed-cloud-environment-/))
- 유출 항목은 이름·NRIC 번호·부동산 주소이고, 대상은 약 7만 명입니다. [공식] ([SLA, Security Incident Involving an IBM-managed Cloud Environment (2026.07)](https://www.sla.gov.sg/news/press-release/security-incident-involving-an-ibm-managed-cloud-environment-/))
- IBM은 해당 환경 관련 접근 권한을 회수했고, SLA는 경찰 신고와 개인정보보호위원회(PDPC) 신고를 마쳤습니다. 어떻게 들어왔는지는 조사 중이라고만 밝혔습니다. [공식] ([SLA, Security Incident Involving an IBM-managed Cloud Environment (2026.07)](https://www.sla.gov.sg/news/press-release/security-incident-involving-an-ibm-managed-cloud-environment-/))
- 찾아본 곳: SLA 보도자료, CM-Alliance 7월 정리. 침투 방법·취약점 종류는 미공개.

## 3. 재발 방지 점검 포인트

- **테스트 데이터:** 개발·테스트 환경에 넣는 데이터는 반입 전에 비식별 여부를 검사하고, 오래 쓴 테스트 세트도 주기적으로 다시 확인합니다.
- **위탁 운영 환경:** 위탁사가 관리하는 개발·테스트 환경도 계정 목록과 접근 로그를 발주처가 받아 함께 봅니다.
- **식별번호:** 테스트 세트에서 NRIC 같은 식별번호는 빼거나 가짜 값으로 바꿉니다.

## 참고 자료

- Singapore Land Authority, Security Incident Involving an IBM-managed Cloud Environment (2026.7.3): https://www.sla.gov.sg/news/press-release/security-incident-involving-an-ibm-managed-cloud-environment-/
- CM-Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks in July 2026 (2026.8): https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-in-july-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
