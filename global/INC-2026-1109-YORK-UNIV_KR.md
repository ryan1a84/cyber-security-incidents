# [사고 기록] York University (캐나다)

> 한 줄 요약: 학과 웹 양식 14곳 자료(2007년~), 일부 신분증·의료 정보. 학과 온라인 양식 자료 무단 탈취, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1109-YORK-UNIV |
| 대상 | York University (캐나다) |
| 구분 | 해외 |
| 발생일 | 미공개 (10.25 탐지) |
| 공개일 | 11.9 |
| 유형 | 정보 유출 |
| 피해 | 학과 웹 양식 14곳 자료(2007년~), 일부 신분증·의료 정보 |
| 원인 | 학과 온라인 양식 자료 무단 탈취, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 토론토 요크대학교가 여러 학과 온라인 양식에서 개인정보가 무단 탈취됐다고 공개했습니다 [공식].
- Schulich 경영대학원 등 14개 학과·단과대 사이트 자료로, 2007년 자료까지 포함됩니다 [보도].

## 2. 공격 기법

- 10월 25일 탐지해 외부 전문가와 시스템을 차단했고 경찰과 온타리오 정보·개인정보 위원회에 신고했습니다. [공식] ([SC Media, York University discloses data breach affecting departmental forms (2026.11)](https://www.scworld.com/brief/york-university-discloses-data-breach-affecting-departmental-forms))
- 연락처·생년월일·학업 이력이 주로 나갔고, 일부는 진단명·장애 여부·금융 정보를 포함합니다. [보도] ([SC Media, York University discloses data breach affecting departmental forms (2026.11)](https://www.scworld.com/brief/york-university-discloses-data-breach-affecting-departmental-forms))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: SC Media(CyberInsider 인용), Cyber Management Alliance 11월 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 학과별로 따로 운영하는 웹 양식과 그 뒤 저장소를 전수 조사합니다.
- **보관 기한:** 2007년 양식 제출 자료처럼 목적이 끝난 개인정보를 지웁니다.

## 참고 자료

- SC Media, York University discloses data breach affecting departmental forms (2026.11.9): https://www.scworld.com/brief/york-university-discloses-data-breach-affecting-departmental-forms

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
