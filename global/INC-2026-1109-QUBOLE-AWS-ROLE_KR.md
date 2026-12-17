# [사고 기록] Qubole 신뢰 AWS 역할 악용 (여러 고객사, 미국)

> 한 줄 요약: 여러 고객사 AWS 비밀값·S3 데이터 반출. Qubole AWS 계정 자격증명으로 고객 IAM 역할 위임.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1109-QUBOLE-AWS-ROLE |
| 대상 | Qubole 신뢰 AWS 역할 악용 (여러 고객사, 미국) |
| 구분 | 해외 |
| 발생일 | 10.14~10.26 |
| 공개일 | 11.9 |
| 유형 | 공급망 |
| 피해 | 여러 고객사 AWS 비밀값·S3 데이터 반출 |
| 원인 | Qubole AWS 계정 자격증명으로 고객 IAM 역할 위임 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [국외(보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- Wiz는 데이터 플랫폼 Qubole이 고객 AWS에 갖고 있던 신뢰 접근을 공격자가 악용해 여러 고객사를 뚫었다고 발표했습니다 [보도].
- 고객 수와 피해 기업명은 공개되지 않았고, Qubole은 기사 시점까지 입장을 내지 않았습니다 [보도].

## 2. 공격 기법

- 공격자는 Qubole 소유 AWS 계정 자격증명으로 고객 IAM 역할에 AssumeRole을 호출했고, 요청마다 유효한 External ID를 넣었습니다. [보도] ([The Hacker News, Hackers Exploit Qubole's Trusted AWS Access to Breach Customer Accounts and Steal Data (2026.11)](https://thehackernews.com/2026/11/hackers-exploit-quboles-trusted-aws.html))
- Qubole을 더 쓰지 않는 고객에도 이 역할이 살아 있었습니다. [보도] ([BankInfoSecurity, Breach Roundup: eMudhra Revokes Eight More Certs (2026.11)](https://www.bankinfosecurity.com/breach-roundup-emudhra-revokes-eight-more-certs-a-33378))
- 들어간 뒤 Lambda 환경변수, Secrets Manager, Parameter Store에서 키를 찾고 S3 버킷을 통째로 복사하기도 했습니다. [보도] ([The Hacker News, Hackers Exploit Qubole's Trusted AWS Access to Breach Customer Accounts and Steal Data (2026.11)](https://thehackernews.com/2026/11/hackers-exploit-quboles-trusted-aws.html))
- Qubole 자격증명을 어떻게 얻었는지는 밝혀지지 않았습니다. [보도] ([The Hacker News, Hackers Exploit Qubole's Trusted AWS Access to Breach Customer Accounts and Steal Data (2026.11)](https://thehackernews.com/2026/11/hackers-exploit-quboles-trusted-aws.html))

## 3. 재발 방지 점검 포인트

- **벤더 역할:** 쓰지 않는 SaaS 벤더의 교차 계정 IAM 역할을 찾아 지웁니다.
- **역할 조건:** 신뢰 정책에 계정 전체 대신 특정 주체와 출발지 IP 조건을 겁니다.
- **비밀값:** Lambda 환경변수에 둔 키를 Secrets Manager로 옮기고 벤더 역할의 읽기 권한을 뺍니다.

## 참고 자료

- The Hacker News, Hackers Exploit Qubole's Trusted AWS Access to Breach Customer Accounts and Steal Data (2026.11.9): https://thehackernews.com/2026/11/hackers-exploit-quboles-trusted-aws.html
- BankInfoSecurity, Breach Roundup: eMudhra Revokes Eight More Certs (2026.11.12): https://www.bankinfosecurity.com/breach-roundup-emudhra-revokes-eight-more-certs-a-33378

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
