# [사고 기록] 뱅크 오브 발레타 (몰타 최대 은행, 몰타)

> 한 줄 요약: 인터넷·모바일뱅킹 사흘 중단, 고객 기본정보 일부 유출, 인원 미공개. 의심 활동 탐지 뒤 차단, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1228-BANK-OF-VALLETTA |
| 대상 | 뱅크 오브 발레타 (몰타 최대 은행, 몰타) |
| 구분 | 해외 |
| 발생일 | 12.27 |
| 공개일 | 12.28 |
| 유형 | 서비스 중단 |
| 피해 | 인터넷·모바일뱅킹 사흘 중단, 고객 기본정보 일부 유출, 인원 미공개 |
| 원인 | 의심 활동 탐지 뒤 차단, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2027-01-01 |

## 1. 사건 개요

- 12.27: 의심 활동을 찾아 인터넷·모바일뱅킹을 멈췄습니다. [보도]
- 12.28: 고객정보 일부의 기밀성이 영향받았다고 공시했습니다. [보도]
- 12.30: 일부 서비스를 다시 열었습니다. 비밀번호·PIN·거래내역은 빠지고 부정 이체도 없다고 했습니다. [보도]
- 몰타 은행 거래의 절반 가까이를 처리하는 은행입니다. [보도]

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. [보도] ([Newsbook Malta, BOV confirms customer data breach (2026.12.28)](https://newsbook.com.mt/en/bov-suspends-online-banking-again-following-cybersecurity-incident/))
- 찾아본 곳: Newsbook Malta, 로이터(KELO).

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 고객정보 조회 시스템과 이체 시스템의 접속 기록을 나눠 확인합니다.
- **급여일 대비:** 온라인뱅킹을 끊어도 급여·연금 이체를 처리할 우회 절차를 준비합니다.

## 참고 자료

- Newsbook Malta, BOV confirms customer data breach (2026.12.28): https://newsbook.com.mt/en/bov-suspends-online-banking-again-following-cybersecurity-incident/
- Reuters(KELO), Malta's biggest bank keeps online services suspended (2026.12.30): https://kelo.com/2026/12/30/maltas-biggest-bank-keeps-online-services-suspended-for-third-day-over-cyber-fears/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
