# [사고 기록] 룩셈부르크 사회보장감독청 IGSS (정부 서버, 룩셈부르크)

> 한 줄 요약: IGSS 서버와 다른 행정 서버·정부망 기술 서버 침해, 유출 여부 미공개. 마이크로소프트 취약점 NemesIIS로 공개 서버 침입.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1215-LUXEMBOURG-IGSS |
| 대상 | 룩셈부르크 사회보장감독청 IGSS (정부 서버, 룩셈부르크) |
| 구분 | 해외 |
| 발생일 | 12.9 |
| 공개일 | 12.15 |
| 유형 | 취약점 악용 |
| 피해 | IGSS 서버와 다른 행정 서버·정부망 기술 서버 침해, 유출 여부 미공개 |
| 원인 | 마이크로소프트 취약점 NemesIIS로 공개 서버 침입 |
| 피해 규모 | 중간 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2027-01-02 |

## 1. 사건 개요

- 12.9 저녁: 외부에 열린 IGSS 서버가 뚫렸습니다. 패치가 나온 다음 날입니다. [보도]
- 12.10, 12.15: 위기평가 회의가 열렸고 12.15 정부가 공개했습니다. 피해 서버는 다시 설치했습니다. [보도]

## 2. 공격 기법

- 공격자는 NemesIIS로 IGSS 서버에 들어간 뒤 다른 행정 서버와 정부망 기술 서버로 옮겨 갔습니다. [보도] ([Delano, Microsoft vulnerability compromises government servers (2026.12.15)](https://delano.lu/article/microsoft-vulnerability-compromises-government-servers))
- 찾아본 곳: Delano.

## 3. 재발 방지 점검 포인트

- **긴급 패치:** 공개 서버는 악용이 확인된 패치를 24시간 안에 넣고, 못 하면 내립니다.
- **망 분리:** 공개 서버에서 다른 부처 서버로 가는 통신을 기본 차단합니다.

## 참고 자료

- Delano, Microsoft vulnerability compromises government servers (2026.12.15): https://delano.lu/article/microsoft-vulnerability-compromises-government-servers
- Delano, Cyberattacks: Luxembourg ends the year under pressure (2026.12.31): https://delano.lu/article/cyberattacks-luxembourg-ends-the-year-under-pressure

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
