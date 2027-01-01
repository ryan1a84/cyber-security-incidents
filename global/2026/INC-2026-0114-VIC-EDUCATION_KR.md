# [사고 기록] 빅토리아주 교육부 (호주)

> 한 줄 요약: 공립학교 학생 이름·학교 이메일·암호화 비밀번호 유출. 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0114-VIC-EDUCATION |
| 대상 | 빅토리아주 교육부 (호주) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 1.14 |
| 유형 | 정보 유출 |
| 피해 | 학생 이름·학교 이메일·암호화 비밀번호 유출 |
| 원인 | 학생 정보 DB 무단 접근, 경로 미공개 |
| 피해 규모 | 중간 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 호주 빅토리아주 교육부가 현·전 학생 개인정보 DB에 제3자가 무단 접근했다고 학부모에게 알렸습니다 [공식]. 주 공립학교는 1,500여 곳, 학생은 약 65만 명이지만 피해 인원은 밝히지 않았습니다 [보도].

## 2. 공격 기법

- 제3자가 학생 정보 DB에 접근했고, 이름·학교명·학년·학교 이메일과 (해당 시) 암호화된 비밀번호가 포함됐습니다. [공식] ([BleepingComputer, Victorian Department of Education says hackers stole students' data (2026.1)](https://www.bleepingcomputer.com/news/security/victorian-department-of-education-notifies-parents-of-data-breach/))
- 생년월일·집주소·전화번호는 노출되지 않았다고 했습니다. [공식] ([BleepingComputer, Victorian Department of Education says hackers stole students' data (2026.1)](https://www.bleepingcomputer.com/news/security/victorian-department-of-education-notifies-parents-of-data-breach/))
- 원인을 파악해 공격 경로를 없앴다고 했지만, 무엇인지는 밝히지 않았습니다. [보도] ([BleepingComputer, Victorian Department of Education says hackers stole students' data (2026.1)](https://www.bleepingcomputer.com/news/security/victorian-department-of-education-notifies-parents-of-data-breach/))
- 학생 비밀번호를 모두 초기화해 새 자격증명을 받을 때까지 계정을 쓸 수 없게 했습니다. [공식] ([BleepingComputer, Victorian Department of Education says hackers stole students' data (2026.1)](https://www.bleepingcomputer.com/news/security/victorian-department-of-education-notifies-parents-of-data-breach/))
- 침투 방법·취약점 종류는 미공개. 찾아본 곳: BleepingComputer, Privacy Guides 주간 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 학생 계정 DB에 닿는 외부 서비스와 관리자 계정 접근을 점검합니다.
- **비밀번호 저장:** 학생 계정 비밀번호는 솔트를 쓴 강한 해시로 저장하고, 유출 시 일괄 초기화 절차를 둡니다.

## 참고 자료

- BleepingComputer, Victorian Department of Education says hackers stole students' data (2026.1): https://www.bleepingcomputer.com/news/security/victorian-department-of-education-notifies-parents-of-data-breach/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
