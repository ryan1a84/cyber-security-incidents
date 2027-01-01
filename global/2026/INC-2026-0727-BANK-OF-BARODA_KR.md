# [사고 기록] 뱅크 오브 바로다 (Bank of Baroda, 인도)

> 한 줄 요약: 인도 국영은행 직원 메일 계정 탈취로 일부 데이터 무단 접근. 다크웹 판매 주장, 코어뱅킹 영향 없음.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0727-BANK-OF-BARODA |
| 대상 | 뱅크 오브 바로다 (Bank of Baroda, 인도) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 7.27 |
| 유형 | 정보 유출 |
| 피해 | 직원 메일 통한 일부 데이터 접근, 판매 주장 |
| 원인 | 직원 이메일 계정 탈취 |
| 피해 규모 | 작음 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 인도 국영 뱅크 오브 바로다가 7월 27일(월) X(옛 트위터)에서 직원 이메일 계정이 탈취됐다고 밝혔습니다 [공식].
- "일부 데이터"에 무단 접근이 있었지만 코어뱅킹 시스템은 영향이 없었다고 했습니다. 고객 데이터 반출 여부는 밝히지 않았습니다.

## 2. 공격 기법

- 직원 한 명의 이메일 계정이 탈취돼 일부 데이터에 무단 접근이 있었습니다. 탈취 방법은 공개되지 않았습니다. [공식] ([The Record, India's Bank of Baroda reports cybersecurity incident (2026.07)](https://therecord.media/india-bank-of-baroda-reports-cybersecurity-incident))
- 코어뱅킹 시스템은 접근되거나 영향받지 않았다고 은행이 밝혔습니다. [공식] ([The Record, India's Bank of Baroda reports cybersecurity incident (2026.07)](https://therecord.media/india-bank-of-baroda-reports-cybersecurity-incident))
- 다크웹 포럼에 고객 정보·기업금융 기록·내부 메일·대출 문서가 올라왔다는 연구자 보고가 있습니다. 진위는 확인되지 않았습니다. [주장] ([The Record, India's Bank of Baroda reports cybersecurity incident (2026.07)](https://therecord.media/india-bank-of-baroda-reports-cybersecurity-incident))
- TripleX라는 공격자가 약 1TB를 가져갔다고 주장했다는 정리도 있습니다. [주장] ([CM-Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks in July 2026 (2026.08)](https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-in-july-2026))

## 3. 재발 방지 점검 포인트

- **메일 계정:** 직원 메일에 피싱에 강한 다중 인증을 적용하고 해외·이상 위치 로그인을 막습니다.
- **메일 속 문서:** 대출·감사 문서를 메일 첨부로 주고받지 않고 접근 기록이 남는 문서 시스템으로 옮깁니다.

## 참고 자료

- The Record, India's Bank of Baroda reports cybersecurity incident (2026.7.28): https://therecord.media/india-bank-of-baroda-reports-cybersecurity-incident
- CM-Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks in July 2026 (2026.8): https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-in-july-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
