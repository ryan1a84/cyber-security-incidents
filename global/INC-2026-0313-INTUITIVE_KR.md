# [사고 기록] 인튜이티브 서지컬 (다빈치 수술 로봇, 미국)

> 한 줄 요약: 수술 로봇 업체 직원이 표적 피싱에 당해 내부 업무 앱의 고객·직원 정보 유출.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0313-INTUITIVE |
| 대상 | 인튜이티브 서지컬 (다빈치 수술 로봇, 미국) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 3.13 |
| 유형 | 정보 유출 |
| 피해 | 고객 업무 연락처·직원·회사 데이터 유출 |
| 원인 | 직원 대상 표적 피싱으로 내부 업무망 접근 |
| 피해 규모 | 중간 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 인튜이티브 서지컬이 3월 13일(금) 표적 피싱 사고를 공개했습니다 [공식].
- 다빈치·Ion 수술 로봇과 디지털 제품, 생산망, 병원 고객망은 영향이 없었다고 밝혔습니다 [공식].

## 2. 공격 기법

- 회사는 "표적 피싱"으로 직원 접근 권한이 탈취돼 외부인이 내부 업무 관리망에 들어왔다고 밝혔습니다. [공식] ([Intuitive, Intuitive statement on recent cybersecurity incident (2026.3, 6월 갱신)](https://www.intuitive.com/en-us/about-us/newsroom/Intuitive-statement-on-cybersecurity-incident))
- 일부 내부 업무 애플리케이션에서 고객 업무·연락처 정보와 직원·회사 데이터가 접근됐습니다. [공식] ([Intuitive, Intuitive statement on recent cybersecurity incident (2026.3, 6월 갱신)](https://www.intuitive.com/en-us/about-us/newsroom/Intuitive-statement-on-cybersecurity-incident))
- 6월 갱신 공지에서 조사가 끝났고 다른 업무 앱 접근이나 정보 악용 정황은 없다고 했습니다. [공식] ([Intuitive, Intuitive statement on recent cybersecurity incident (2026.3, 6월 갱신)](https://www.intuitive.com/en-us/about-us/newsroom/Intuitive-statement-on-cybersecurity-incident))
- 공격 기간과 영향 인원은 공개되지 않았습니다. [보도] ([SecurityWeek, Robotic Surgery Giant Intuitive Discloses Cyberattack (2026.3)](https://www.securityweek.com/robotic-surgery-giant-intuitive-discloses-cyberattack/))

## 3. 재발 방지 점검 포인트

- **직원 피싱:** 업무 앱 SSO에 피싱 방지 MFA를 걸고, 탈취 세션 재사용을 막도록 세션 수명을 줄입니다.
- **업무망 분리:** 업무 관리망과 제품·생산망을 나눈 구조를 유지하고 경계 접근을 감시합니다.
- **대량 조회:** 업무 앱에서 고객 정보 대량 조회·내보내기를 경보로 올립니다.

## 참고 자료

- Intuitive, Intuitive statement on recent cybersecurity incident (2026.3, 6월 갱신): https://www.intuitive.com/en-us/about-us/newsroom/Intuitive-statement-on-cybersecurity-incident
- SecurityWeek, Robotic Surgery Giant Intuitive Discloses Cyberattack (2026.3.17): https://www.securityweek.com/robotic-surgery-giant-intuitive-discloses-cyberattack/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
