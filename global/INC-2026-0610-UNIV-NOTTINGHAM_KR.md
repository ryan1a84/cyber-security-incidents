# [사고 기록] 노팅엄대학교 (영국)

> 한 줄 요약: 학생 기록 시스템, 이메일 약 45.5만 개. PeopleSoft 제로데이 캠페인 피해로 보도.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0610-UNIV-NOTTINGHAM |
| 대상 | 노팅엄대학교 (영국) |
| 구분 | 해외 |
| 발생일 | 미상 |
| 공개일 | 6.10 |
| 유형 | 정보 유출 |
| 피해 | 학생 기록 시스템, 이메일 약 45.5만 개(여권번호 포함) |
| 원인 | PeopleSoft 제로데이 캠페인 피해로 보도 |
| 피해 규모 | 큼 |
| 공격 비용 | 높음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 (추정) |
| 무너진 통제 (실무 관점) | 패치 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 학생 기록 시스템이 뚫려 재학생·졸업생 자료가 ShinyHunters 유출 사이트에 올라왔습니다 [공식].
- 같은 시기 Oracle PeopleSoft 제로데이(CVE-2026-35273) 대량 악용 피해 기관으로 함께 보도됐습니다 [보도].
- 여권번호·민족·장애 정보까지 학사 DB 한곳에 모여 있었습니다 [보도].

## 2. 공격 기법

- 대학은 6월 10일 해커가 학생 기록 시스템에서 '상당한 양의 데이터'에 접근했다고 밝혔습니다. [공식] ([SecurityWeek, University of Nottingham confirms breach after hackers leak data (2026.6)](https://www.securityweek.com/university-of-nottingham-confirms-breach-after-hackers-leak-data/))
- ShinyHunters가 수 GB를 공개했고 이름·주소·전화번호·여권번호·성별·민족·장애 정보·국적·학비 납부 내역이 담긴 것으로 보도됐습니다. [보도] ([SecurityWeek, University of Nottingham confirms breach after hackers leak data (2026.6)](https://www.securityweek.com/university-of-nottingham-confirms-breach-after-hackers-leak-data/))
- HIBP는 유출 파일에서 고유 이메일 약 45만5천 개를 찾았습니다. [보도] ([SecurityWeek, University of Nottingham confirms breach after hackers leak data (2026.6)](https://www.securityweek.com/university-of-nottingham-confirms-breach-after-hackers-leak-data/))
- Oracle PeopleSoft 제로데이 악용 보도에서 노팅엄대학교가 사고를 확인한 기관으로 함께 언급됐습니다. [보도] ([Help Net Security, Oracle PeopleSoft servers under attack, Oracle pushes out-of-band security alert (2026.6)](https://helpnetsecurity.com/2026/06/11/oracle-peoplesoft-under-attack-cve-2026-35273/))
- ShinyHunters는 전·현직 학생 약 50만 명 자료를 유출했다고 주장했습니다. [주장] ([Help Net Security, Oracle PeopleSoft servers under attack, Oracle pushes out-of-band security alert (2026.6)](https://helpnetsecurity.com/2026/06/11/oracle-peoplesoft-under-attack-cve-2026-35273/))
- 대학 공지는 침투 방법을 밝히지 않았습니다. 경로는 캠페인 보도에 기댄 추정입니다.

## 3. 재발 방지 점검 포인트

- **학사 ERP:** 학생 기록 시스템(PeopleSoft 등)의 관리 엔드포인트를 외부에서 못 닿게 막습니다. (추정 경로 기준)
- **반출 탐지:** 학생 DB 대량 조회와 서버발 외부 SSH 전송을 경보로 잡습니다.
- **민감 항목:** 여권번호·장애 정보는 따로 권한을 두고 분리 저장합니다.

## 참고 자료

- SecurityWeek, University of Nottingham confirms breach after hackers leak data (2026.6.11): https://www.securityweek.com/university-of-nottingham-confirms-breach-after-hackers-leak-data/
- Help Net Security, Oracle PeopleSoft servers under attack, Oracle pushes out-of-band security alert (2026.6.11): https://helpnetsecurity.com/2026/06/11/oracle-peoplesoft-under-attack-cve-2026-35273/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
