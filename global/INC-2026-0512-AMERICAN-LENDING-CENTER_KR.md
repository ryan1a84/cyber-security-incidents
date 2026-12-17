# [사고 기록] 아메리칸 렌딩 센터 (중소기업 대출사, 미국)

> 한 줄 요약: 12만 3,158명 사회보장번호 유출 통지. 랜섬웨어로 내부망 장악, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0512-AMERICAN-LENDING-CENTER |
| 대상 | 아메리칸 렌딩 센터 (중소기업 대출사, 미국) |
| 구분 | 해외 |
| 발생일 | 2025.7 |
| 공개일 | 5.12 |
| 유형 | 랜섬웨어 |
| 피해 | 12만 3,158명 이름·사회보장번호·생년월일 |
| 원인 | 랜섬웨어로 내부망 장악, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 캘리포니아의 중소기업 대출사 아메리칸 렌딩 센터가 5월 12일께 12만 3,158명에게 유출 통지를 냈습니다 [공식]. 2025년 7월 랜섬웨어 공격이 원인이라고 밝혔습니다 [공식].

## 2. 공격 기법

- 통지문은 2025년 7월 공격자가 내부망을 장악하고 랜섬웨어를 실행했다고 적었습니다. [공식] ([Comparitech, American Lending Center notifies 123,000 people of data breach that leaked SSNs (2026.05)](https://www.comparitech.com/news/american-lending-center-notifies-123000-people-of-data-breach-that-leaked-ssns/))
- 유출 항목은 이름, 사회보장번호, 생년월일 등입니다. [공식] ([Comparitech, American Lending Center notifies 123,000 people of data breach that leaked SSNs (2026.05)](https://www.comparitech.com/news/american-lending-center-notifies-123000-people-of-data-breach-that-leaked-ssns/))
- 범행을 주장한 랜섬웨어 조직은 없고, 몸값 지급 여부도 알려지지 않았습니다. [보도] ([Comparitech, American Lending Center notifies 123,000 people of data breach that leaked SSNs (2026.05)](https://www.comparitech.com/news/american-lending-center-notifies-123000-people-of-data-breach-that-leaked-ssns/))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: Comparitech(메인주 법무장관 신고 통지문 인용), CM Alliance 5월 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** VPN·원격 접속 장비와 관리자 계정부터 점검합니다.
- **늑장 통지:** 공격 뒤 통지까지 10개월이 걸렸습니다. 유출 범위 분석 절차와 기한을 미리 정해 둡니다.

## 참고 자료

- Comparitech, American Lending Center notifies 123,000 people of data breach that leaked SSNs (2026.05.12): https://www.comparitech.com/news/american-lending-center-notifies-123000-people-of-data-breach-that-leaked-ssns/
- CM Alliance, Biggest Cyber Attacks, Data Breaches & Ransomware Attacks of May 2026 (2026.06): https://cm-alliance.com/cybersecurity-blog/biggest-cyber-attacks-data-breaches-ransomware-attacks-of-may-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
