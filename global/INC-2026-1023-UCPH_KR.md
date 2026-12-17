# [사고 기록] 코펜하겐대학교 (덴마크)

> 한 줄 요약: 약 52.5만 명(CPR 번호 등), 출입 PIN 약 2만 건. 테스트 환경 무단 접근, 실데이터 보관.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1023-UCPH |
| 대상 | 코펜하겐대학교 (덴마크) |
| 구분 | 해외 |
| 발생일 | 10.20 탐지 |
| 공개일 | 10.23 |
| 유형 | 정보 유출 |
| 피해 | 약 52.5만 명(CPR 번호 등), 출입 PIN 약 2만 건 |
| 원인 | 테스트 환경 무단 접근, 실데이터 보관 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 자산·데이터 (추정) |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 코펜하겐대학교가 테스트 환경 침해로 약 52.5만 명 정보가 노출됐다고 10월 23일 공개했습니다 [공식].
- 이름, 주민등록(CPR) 번호, 전화, 개인 이메일과 직원·학생 약 2만 명의 출입 PIN이 들어 있었습니다 [공식].

## 2. 공격 기법

- 10월 20일 공격을 탐지했고, 해커가 접근한 곳은 테스트 환경이었습니다. [공식] ([Infosecurity Magazine, Copenhagen University Breach Compromises Data on Half a Million People (2026.10)](https://www.infosecurity-magazine.com/news/copenhagen-university-data-breach/))
- 테스트 환경에 실제 개인정보와 출입 PIN이 있었습니다. [보도] ([Infosecurity Magazine, Copenhagen University Breach Compromises Data on Half a Million People (2026.10)](https://www.infosecurity-magazine.com/news/copenhagen-university-data-breach/))
- 침투 방법·취약점 종류는 미공개입니다. 찾아본 곳: Infosecurity Magazine, 보안 매체 검색. [보도] ([Infosecurity Magazine, Copenhagen University Breach Compromises Data on Half a Million People (2026.10)](https://www.infosecurity-magazine.com/news/copenhagen-university-data-breach/))

## 3. 재발 방지 점검 포인트

- **테스트 데이터:** 테스트 환경에는 CPR 번호·PIN 같은 실데이터 대신 가명 데이터를 씁니다. (추정 경로 기준)
- **출입 PIN:** 노출된 출입 PIN은 바로 바꾸고, PIN을 업무 DB와 분리 보관합니다.

## 참고 자료

- Infosecurity Magazine, Copenhagen University Breach Compromises Data on Half a Million People (2026.10): https://www.infosecurity-magazine.com/news/copenhagen-university-data-breach/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
