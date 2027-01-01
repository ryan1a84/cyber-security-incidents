# [사고 기록] DentaQuest (미국)

> 한 줄 요약: 최소 1,500만 명 SSN·메디케이드 번호·진료 정보. 경로 미공개, ShinyHunters가 유출.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0605-DENTAQUEST |
| 대상 | DentaQuest (미국) |
| 구분 | 해외 |
| 발생일 | 5.17 |
| 공개일 | 6.5 |
| 유형 | 정보 유출 |
| 피해 | 최소 1,500만 명 SSN·메디케이드 번호·치과 진료 정보 |
| 원인 | 네트워크 일부 무단 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 미국 최대 치과 보험 관리사 중 하나인 DentaQuest(Sun Life 자회사)의 가입자 자료가 대량 유출됐습니다 [공식].
- 회사 통지 기준 최소 1,500만 명이고, 2009년 자료까지 남아 있었습니다 [보도].
- 협상이 깨지자 ShinyHunters가 자료를 공개했다는 점에서 10~12월 해외 협박형 유출과 같은 흐름입니다 [추정].

## 2. 공격 기법

- 5월 17~20일 네트워크 일부에 무단 접근이 있었고 5월 20일 이를 알았습니다. [공식] ([HIPAA Journal, DentaQuest data breach (2026.7)](https://www.hipaajournal.com/dentaquest-data-breach/))
- 6월 5일 '네트워크 일부에 대한 무단 접근'을 공개했고, 같은 날 ShinyHunters가 유출 사이트에 이름을 올렸습니다. [공식] ([HIPAA Journal, DentaQuest data breach (2026.7)](https://www.hipaajournal.com/dentaquest-data-breach/))
- 유출 항목은 이름·주소·SSN·회원번호·메디케이드·메디케어 번호와 치과·안과 진단·치료·청구 정보입니다. [공식] ([HIPAA Journal, DentaQuest data breach (2026.7)](https://www.hipaajournal.com/dentaquest-data-breach/))
- ShinyHunters는 234GB를 훔쳤고 몸값 협상이 결렬돼 공개했다고 주장했습니다. [주장] ([HIPAA Journal, DentaQuest data breach (2026.7)](https://www.hipaajournal.com/dentaquest-data-breach/))
- HIBP 분석 결과 유출본은 ASC X12 가입 파일이었고 고유 이메일은 260만 개였습니다. [보도] ([HIPAA Journal, DentaQuest data breach (2026.7)](https://www.hipaajournal.com/dentaquest-data-breach/))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: HIPAA Journal, cm-alliance 2026년 6월 사고 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 가입자 파일(X12)이 쌓이는 저장소의 접근 계정과 외부 반출 경로부터 점검합니다.
- **보존 기한:** 2009년 자료까지 남아 있었으므로 기한 지난 가입 파일을 정리합니다.

## 참고 자료

- HIPAA Journal, DentaQuest data breach (2026.7.23): https://www.hipaajournal.com/dentaquest-data-breach/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
