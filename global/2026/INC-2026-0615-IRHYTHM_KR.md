# [사고 기록] iRhythm Technologies (미국)

> 한 줄 요약: 약 818만 명(이름·생년월일·보험번호 등). 제3자 호스팅 업무 앱에서 유출, 사회공학으로 접근.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0615-IRHYTHM |
| 대상 | iRhythm Technologies (미국) |
| 구분 | 해외 |
| 발생일 | 6.3~6.8 |
| 공개일 | 6.15 |
| 유형 | 정보 유출 |
| 피해 | 약 818만 명(이름·생년월일·보험번호 등) |
| 원인 | 제3자 호스팅 업무 앱에서 유출, 사회공학으로 접근 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 (추정) |
| 무너진 통제 (실무 관점) | 계정·키·세션 (추정) |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 심전도 패치 업체 iRhythm이 6월 15일 SEC 공시로 사고를 처음 알렸고, 10월 HHS 신고로 피해가 8,179,772명으로 늘었습니다 [보도].
- 공격자는 데이터를 공개하지 않는 대가로 돈을 요구했습니다 [공식].

## 2. 공격 기법

- 6월 3~8일 제3자가 호스팅하는 일부 업무 앱에서 정보가 내려받아졌고, 6월 8일 이상 활동을 탐지했습니다. [보도] ([CyberInsider, iRhythm's June data breach has impacted over 8.18 million people (2026.10)](https://cyberinsider.com/irhythm-data-breach-8-million-people/))
- 회사는 공격자가 사회공학으로 정보를 얻었다고 밝혔지만 앱 업체와 수법은 공개하지 않았습니다. [공식] ([CyberInsider, iRhythm's June data breach has impacted over 8.18 million people (2026.10)](https://cyberinsider.com/irhythm-data-breach-8-million-people/))
- 6월 9일 공격자가 연락해 공개하지 않는 대가로 돈을 요구했습니다. [공식] ([CyberInsider, iRhythm's June data breach has impacted over 8.18 million people (2026.10)](https://cyberinsider.com/irhythm-data-breach-8-million-people/))
- 유출 항목은 이름, 주소, 생년월일, 연락처, 보험번호, 진료일, 계정·기기 일련번호입니다. [보도] ([SecurityWeek, HHS Filing Puts iRhythm Data Breach Toll at 8.2 Million (2026.10)](https://www.securityweek.com/hhs-filing-puts-irhythm-data-breach-toll-at-8-2-million/))

## 3. 재발 방지 점검 포인트

- **SaaS 계정:** 외부 호스팅 업무 앱 계정에 피싱 방지 MFA를 걸고 헬프데스크 본인 확인을 강화합니다. (추정 경로 기준)
- **대량 다운로드:** SaaS 앱의 대량 내보내기·API 다운로드를 탐지하고 알립니다.

## 참고 자료

- CyberInsider, iRhythm's June data breach has impacted over 8.18 million people (2026.10.29): https://cyberinsider.com/irhythm-data-breach-8-million-people/
- SecurityWeek, HHS Filing Puts iRhythm Data Breach Toll at 8.2 Million (2026.10.29): https://www.securityweek.com/hhs-filing-puts-irhythm-data-breach-toll-at-8-2-million/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
