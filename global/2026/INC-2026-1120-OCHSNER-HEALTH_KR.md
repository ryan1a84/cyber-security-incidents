# [사고 기록] Ochsner Health (미국)

> 한 줄 요약: 환자 이름·주민번호·건강정보, 규모 미공개. 사용자 계정 2개 무단 접근.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1120-OCHSNER-HEALTH |
| 대상 | Ochsner Health (미국) |
| 구분 | 해외 |
| 발생일 | 9.18~9.21 |
| 공개일 | 11.20 |
| 유형 | 정보 유출 |
| 피해 | 환자 이름·주민번호·건강정보, 규모 미공개 |
| 원인 | 사용자 계정 2개 무단 접근 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 루이지애나 비영리 의료그룹 Ochsner Health가 사용자 계정 2개 무단 접근으로 환자 정보가 노출됐다고 알렸습니다 [공식].
- 영향 인원은 아직 집계 중이고 통지문은 보내기 전입니다 [보도].

## 2. 공격 기법

- 9월 18~21일 제3자가 사용자 계정 2개에 접근했고, 10월 1일 포렌식으로 환자 정보 노출과 복사 가능성을 확인했습니다. [공식] ([HIPAA Journal, Access Dental Management Breach Affects Over 341,000 Individuals (2026.11)](https://www.hipaajournal.com/access-dental-valley-family-health-care-ochsner-health-data-breach/))
- 11월 18일 영향 항목(이름, 인적사항, 주민번호, 건강정보)을 확정했습니다. [공식] ([HIPAA Journal, Access Dental Management Breach Affects Over 341,000 Individuals (2026.11)](https://www.hipaajournal.com/access-dental-valley-family-health-care-ochsner-health-data-breach/))

## 3. 재발 방지 점검 포인트

- **계정 보호:** 이메일·업무 계정에 피싱에 강한 MFA를 겁니다.
- **이상 로그인:** 새 위치·새 단말 로그인 뒤 환자 자료 접근을 경보로 묶습니다.

## 참고 자료

- HIPAA Journal, Access Dental Management Breach Affects Over 341,000 Individuals (2026.11.20): https://www.hipaajournal.com/access-dental-valley-family-health-care-ochsner-health-data-breach/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
