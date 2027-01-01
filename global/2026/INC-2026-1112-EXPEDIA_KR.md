# [사고 기록] Expedia (미국)

> 한 줄 요약: 회사 규모 미공개(N0n 주장 수억 건). 제3자 데이터 플랫폼 업체 경유. 분석업체는 탈취된 벤더 키(Qubole) 지목.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1112-EXPEDIA |
| 대상 | Expedia (미국) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 11.12 |
| 유형 | 공급망 |
| 피해 | 회사 규모 미공개(N0n 주장 수억 건) |
| 원인 | 제3자 데이터 플랫폼 업체 경유. 분석업체는 탈취된 벤더 키(Qubole) 지목 |
| 피해 규모 | 작음 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- Expedia가 침해된 제3자 데이터 플랫폼 업체를 거쳐 공격자가 시스템에 들어왔다고 확인했습니다 [공식]. 같은 공격으로 다른 회사들도 피해를 봤다고 했습니다.
- N0n은 로열티 레코드 8억 3천만 건 등 10억 건 가까이를 주장하지만 회사는 수치를 확인하지 않았습니다 [주장].

## 2. 공격 기법

- Expedia는 11월 12일 침해된 제3자 데이터 플랫폼 업체를 거쳐 공격자가 들어왔다고 Skift에 확인했습니다. [공식] ([Security Affairs, Extortion Group Claims Theft of Nearly One Billion Expedia Traveler Records (2026.11)](https://securityaffairs.com/203062/cyber-crime/extortion-group-claims-theft-of-nearly-one-billion-expedia-traveler-records.html))
- Wiz·Sentra는 Qubole의 탈취된 벤더 키가 Expedia 빅데이터 플랫폼으로 들어가는 신뢰 경로가 됐다고 분석했습니다. [보도] ([Security Affairs, Extortion Group Claims Theft of Nearly One Billion Expedia Traveler Records (2026.11)](https://securityaffairs.com/203062/cyber-crime/extortion-group-claims-theft-of-nearly-one-billion-expedia-traveler-records.html))
- N0n은 이 경로로 운영 자격증명과 소스코드도 가져갔다고 주장합니다. [주장] ([Security Affairs, Extortion Group Claims Theft of Nearly One Billion Expedia Traveler Records (2026.11)](https://securityaffairs.com/203062/cyber-crime/extortion-group-claims-theft-of-nearly-one-billion-expedia-traveler-records.html))

## 3. 재발 방지 점검 포인트

- **벤더 키:** 계약이 끝났거나 쓰지 않는 벤더 키와 연동 계정을 찾아 폐기합니다.
- **빅데이터 플랫폼:** 외부 벤더 키로 들어온 대량 조회·반출을 탐지하는 규칙을 둡니다.
- **연쇄 피해:** 같은 벤더를 쓰는 계열사·고객사에 키 교체를 한꺼번에 알립니다.

## 참고 자료

- Security Affairs, Extortion Group Claims Theft of Nearly One Billion Expedia Traveler Records (2026.11.14): https://securityaffairs.com/203062/cyber-crime/extortion-group-claims-theft-of-nearly-one-billion-expedia-traveler-records.html

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
