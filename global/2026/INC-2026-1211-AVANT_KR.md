# [사고 기록] Avant (온라인 대출, 미국)

> 한 줄 요약: 1,098만 명, SSN·신분증·계좌번호. 외부 협력사 자격증명으로 데이터 접근.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1211-AVANT |
| 대상 | Avant (온라인 대출, 미국) |
| 구분 | 해외 |
| 발생일 | 4.8 |
| 공개일 | 12.11 |
| 유형 | 정보 유출 |
| 피해 | 1,098만 명, SSN·신분증·계좌번호 |
| 원인 | 외부 협력사 자격증명으로 데이터 접근 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 미국 온라인 대출사 Avant가 약 1,100만 명 정보 유출을 주 정부에 신고했습니다 [공식]. 2026년 손꼽히는 대형 유출입니다.
- 4월부터 접근이 이어졌는데 첫 징후는 10월 말에야 드러났습니다 [보도].

## 2. 공격 기법

- 공격자는 4월 8일부터 외부 협력사의 자격증명으로 Avant가 저장한 데이터에 접근했습니다. 자격증명 탈취 경위는 미공개입니다. [공식] ([SecurityWeek, Avant Data Breach Impacts Close to 11 Million People (2026.12)](https://www.securityweek.com/avant-data-breach-impacts-close-to-11-million-people/))
- 오리건주 법무부 신고 기준 10,986,148명(텍사스 약 120만 명)이며 이름·생년월일·SSN·연락처·신분증·은행 계좌·라우팅 번호가 포함될 수 있고, 일부는 Avant 신용카드 정보도 나갔습니다. [공식] ([SecurityWeek, Avant Data Breach Impacts Close to 11 Million People (2026.12)](https://www.securityweek.com/avant-data-breach-impacts-close-to-11-million-people/))
- 침입 첫 징후는 10월 27일 드러났습니다. [보도] ([SecurityWeek, Avant Data Breach Impacts Close to 11 Million People (2026.12)](https://www.securityweek.com/avant-data-breach-impacts-close-to-11-million-people/))
- N0n 갈취 조직이 12월 2일 유출 사이트에 올려 몸값을 거부당해 데이터를 공개했다고 주장했습니다. [주장] ([SecurityWeek, Avant Data Breach Impacts Close to 11 Million People (2026.12)](https://www.securityweek.com/avant-data-breach-impacts-close-to-11-million-people/))

## 3. 재발 방지 점검 포인트

- **협력사 계정:** 협력사 계정에 MFA·접속 IP 제한을 걸고 조회 가능한 데이터를 업무 범위로 묶습니다.
- **장기 체류:** 협력사 계정의 비정상 시간대·대량 조회를 탐지해 반년 넘는 체류를 막습니다.
- **고위험 항목:** SSN·계좌번호는 별도 암호화하고 대량 조회 시 추가 승인을 거치게 합니다.

## 참고 자료

- SecurityWeek, Avant Data Breach Impacts Close to 11 Million People (2026.12.11): https://www.securityweek.com/avant-data-breach-impacts-close-to-11-million-people/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
