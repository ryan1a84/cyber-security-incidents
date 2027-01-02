# [사고 기록] 베일 리조트 (스키장 42곳, 미국)

> 한 줄 요약: 이메일 890만 개와 이름·연락처·생년월일·시즌권 구매, 직원 급여 정보. 사내망 일부 무단 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1216-VAIL-RESORTS |
| 대상 | 베일 리조트 (스키장 42곳, 미국) |
| 구분 | 해외 |
| 발생일 | 12.1 추정 |
| 공개일 | 12.16 |
| 유형 | 정보 유출 |
| 피해 | 이메일 890만 개와 이름·연락처·생년월일·시즌권 구매, 직원 급여 정보 |
| 원인 | 사내망 일부 무단 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2027-01-02 |

## 1. 사건 개요

- 12.2: 협박 조직 인셉션이 270GB를 가져갔다며 유출 사이트에 올렸습니다. 12.6 자료를 공개했습니다. [보도]
- 12.16: 시스템 일부가 뚫렸다고 인정한 사내 메일이 보도됐습니다. [보도]
- 12.30~12.31: Have I Been Pwned가 이메일 890만 개를 확인했습니다. 회사는 아직 공개 발표를 하지 않았습니다. [보도]

## 2. 공격 기법

- 인셉션은 11월 말부터 여러 기업의 SSO 계정을 피싱으로 노렸습니다. 베일이 같은 방법으로 뚫렸는지는 확인되지 않았습니다. [보도] ([BleepingComputer, Vail Resorts data breach exposed personal info of 8.9 million guests (2026.12.31)](https://www.bleepingcomputer.com/news/security/vail-resorts-data-breach-exposed-personal-info-of-89-million-guests/))
- 찾아본 곳: BleepingComputer, SnowBrains.

## 3. 재발 방지 점검 포인트

- **SSO 계정:** 피싱에 강한 패스키로 바꾸고 새 기기 등록은 대면이나 영상으로 확인합니다. (추정 경로 기준)
- **고객 데이터:** 설문 응답과 추정 소득처럼 영업에 안 쓰는 항목은 지웁니다.

## 참고 자료

- BleepingComputer, Vail Resorts data breach exposed personal info of 8.9 million guests (2026.12.31): https://www.bleepingcomputer.com/news/security/vail-resorts-data-breach-exposed-personal-info-of-89-million-guests/
- SnowBrains, Vail Resorts Confirms Hackers Got Into Its Systems (2026.12.31): https://snowbrains.com/vail-resorts-data-breach/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
