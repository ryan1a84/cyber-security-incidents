# [사고 기록] 세파스 (은행 문서 소프트웨어사, 프로스트 뱅크 고객 정보, 미국)

> 한 줄 요약: 프로스트 뱅크 고객 19만 1,848명 사회보장번호 유출 통지. 위탁사 지원용 SFTP 서버 무단 접근.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0520-SEFAS-FROST-BANK |
| 대상 | 세파스 (은행 문서 소프트웨어사, 프로스트 뱅크 고객 정보, 미국) |
| 구분 | 해외 |
| 발생일 | 2025.12 ~ 4월 |
| 공개일 | 5.20 |
| 유형 | 정보 유출 |
| 피해 | 텍사스 19만 1,848명 사회보장번호·계좌·대출번호 |
| 원인 | 위탁 소프트웨어사의 지원용 SFTP 서버 무단 접근 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 은행용 소프트웨어 업체 세파스가 5월 20일 고객사 프로스트 뱅크를 대신해 텍사스 주민 19만 1,848명에게 유출 통지를 냈습니다 [공식]. 2025년 12월부터 2026년 4월 사이 지원용 SFTP 서버에 무단 접근이 있었다고 밝혔습니다 [공식].

## 2. 공격 기법

- 세파스는 소프트웨어 지원에 쓰는 SFTP 서버에 대한 무단 접근과 일치하는 활동을 확인했다고 밝혔습니다. [공식] ([Comparitech, Software maker warns 200,000 Frost Bank customers in Texas of data breach (2026.05)](https://www.comparitech.com/news/software-maker-warns-200000-frost-bank-customers-in-texas-of-data-breach/))
- 유출 항목은 이름, 사회보장번호, 납세자번호, 계좌·대출번호, 생년월일, 주소입니다. [공식] ([Comparitech, Software maker warns 200,000 Frost Bank customers in Texas of data breach (2026.05)](https://www.comparitech.com/news/software-maker-warns-200000-frost-bank-customers-in-texas-of-data-breach/))
- Everest는 4월 20일 프로스트 뱅크 사회보장번호 25만 건을 가져갔다고 주장했고, 같은 날 다른 은행 데이터도 주장했습니다. [주장] ([Comparitech, Software maker warns 200,000 Frost Bank customers in Texas of data breach (2026.05)](https://www.comparitech.com/news/software-maker-warns-200000-frost-bank-customers-in-texas-of-data-breach/))
- SFTP 서버에 어떻게 접근했는지는 공개되지 않았습니다. [보도] ([Comparitech, Software maker warns 200,000 Frost Bank customers in Texas of data breach (2026.05)](https://www.comparitech.com/news/software-maker-warns-200000-frost-bank-customers-in-texas-of-data-breach/))

## 3. 재발 방지 점검 포인트

- **위탁사 파일 전송:** 위탁사 SFTP에 올린 고객 데이터는 작업이 끝나면 지우고, 보관 기간을 계약에 넣습니다.
- **SFTP 서버:** 접속 계정에 MFA·IP 제한을 걸고, 대량 다운로드를 경보로 받습니다 (추정 경로 기준).

## 참고 자료

- Comparitech, Software maker warns 200,000 Frost Bank customers in Texas of data breach (2026.05.21): https://www.comparitech.com/news/software-maker-warns-200000-frost-bank-customers-in-texas-of-data-breach/
- Comparitech, Ransomware roundup: May 2026 (2026.06): https://comparitech.com/news/ransomware-roundup-may-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
