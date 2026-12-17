# [사고 기록] Canada Life (보험, 캐나다)

> 한 줄 요약: 직원 계정으로 일부 애플리케이션 무단 접근, 일부 고객 정보 유출.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0421-CANADA-LIFE |
| 대상 | Canada Life (보험, 캐나다) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 4.21 |
| 유형 | 정보 유출 |
| 피해 | 일부 고객 개인정보 유출, 규모 미공개 |
| 원인 | 직원 계정으로 일부 애플리케이션 무단 접근 |
| 피해 규모 | 작음 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 캐나다 보험사 Canada Life가 직원 계정을 거친 무단 접근으로 일부 고객 개인정보가 영향을 받았다고 공지했습니다 [공식]. ShinyHunters가 Salesforce 기록 560만 건을 주장했지만 회사는 '고객 일부'라고만 밝혔습니다 [주장].

## 2. 공격 기법

- 직원 계정으로 특정 애플리케이션에 무단 접근한 사실을 확인했고, 차단 뒤 정상 운영 중이라고 밝혔습니다. [공식] ([Canada Life, Canada Life recently identified a cyber incident (날짜 미표기)](https://www.canadalife.com/about-us/news-highlights/news/canada-life-recently-identified-a-cyber-incident.html))
- 외부 전문가와 조사하고 당국에 신고했으며, 영향받은 고객에게 신용 모니터링을 제공합니다. [공식] ([Canada Life, Canada Life recently identified a cyber incident (날짜 미표기)](https://www.canadalife.com/about-us/news-highlights/news/canada-life-recently-identified-a-cyber-incident.html))
- ShinyHunters가 Salesforce 기록 약 560만 건을 빼냈다고 주장했습니다. [주장] ([BlackFog, The State of Ransomware: April 2026 (2026.4 정리)](https://blackfog.com/the-state-of-ransomware-april-2026))

## 3. 재발 방지 점검 포인트

- **직원 계정:** SaaS·업무 앱 로그인에 피싱 방지 MFA를 걸고, 헬프데스크 계정 복구 절차를 강화합니다.
- **이상 탐지:** 한 계정의 대량 조회·내보내기를 탐지하고 세션을 바로 끊습니다.

## 참고 자료

- Canada Life, Canada Life recently identified a cyber incident (날짜 미표기): https://www.canadalife.com/about-us/news-highlights/news/canada-life-recently-identified-a-cyber-incident.html
- BlackFog, The State of Ransomware: April 2026 (2026.4 정리): https://blackfog.com/the-state-of-ransomware-april-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
