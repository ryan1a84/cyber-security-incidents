# [사고 기록] 내시 카운티 (노스캐롤라이나주, 미국)

> 한 줄 요약: 카운티 은행 계좌 정보 무단 접근, 자금 피해 없음. 계좌 정보 무단 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1223-NASH-COUNTY-NC |
| 대상 | 내시 카운티 (노스캐롤라이나주, 미국) |
| 구분 | 해외 |
| 발생일 | 12.22 |
| 공개일 | 12.23 |
| 유형 | 무단 접근 |
| 피해 | 카운티 은행 계좌 정보 무단 접근, 자금 피해 없음 |
| 원인 | 계좌 정보 무단 접근, 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 (추정) |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 노스캐롤라이나주 내시 카운티는 12월 22일 카운티의 은행 계좌 정보에 무단 접근이 있었다고 밝혔습니다. [보도]
- 자금이 빠져나간 정황과 거래처·개인정보 유출 정황은 없습니다. 카운티는 계좌를 보호 조치하고 영향받은 시스템을 내렸으며 주 정보기술부에 신고했습니다. [보도]

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. [보도] ([WITN, Reported cybersecurity incident involving Nash County banking information (2026.12)](https://www.witn.com/2026/12/23/reported-cybersecurity-incident-involving-nash-county-banking-information/))
- 찾아본 곳: WITN.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 회계 담당자 계정과 PC의 로그인 기록을 확인하고 은행 접속 비밀번호를 모두 바꿉니다.
- **이체 이중 승인:** 은행 계좌 정보가 노출돼도 돈이 나가지 않도록 이체는 두 사람이 서로 다른 기기에서 승인합니다.

## 참고 자료

- WITN, Reported cybersecurity incident involving Nash County banking information (2026.12.23): https://www.witn.com/2026/12/23/reported-cybersecurity-incident-involving-nash-county-banking-information/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
