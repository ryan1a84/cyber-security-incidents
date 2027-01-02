# [사고 기록] 호주 연방 법무부 (가족분쟁조정 등록부, 호주)

> 한 줄 요약: 조정 전문가 약 2,500명 등록부 접근, 이름·집 주소·생년월일 포함. 등록부 시스템 취약점 악용, 종류 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1211-AU-ATTORNEY-GENERAL |
| 대상 | 호주 연방 법무부 (가족분쟁조정 등록부, 호주) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 12.11 |
| 유형 | 웹 취약점 |
| 피해 | 조정 전문가 약 2,500명 등록부 접근, 이름·집 주소·생년월일 포함 |
| 원인 | 등록부 시스템 취약점 악용, 종류 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 (추정) |
| 무너진 통제 (실무 관점) | 패치 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2027-01-02 |

## 1. 사건 개요

- 12.11: 법무부가 등록부 침해를 확인했습니다. 신분증 서류가 나간 증거는 없습니다. [보도]
- 집 주소가 나가 신변 안전을 살피라고 경고했습니다. 가정폭력 사건을 다루는 사람들입니다. [보도]

## 2. 공격 기법

- 취약점을 찾아 고쳤다고 했으나 종류는 미공개입니다. [보도] ([ABC News, Attorney-General's Department hit by cyber attack (2026.12.11)](https://www.abc.net.au/news/2026-12-11/australian-attorney-general-department-hit-by-cyber-attack/107489054))
- 찾아본 곳: ABC News, IronSights.

## 3. 재발 방지 점검 포인트

- **공개 등록부:** 외부에서 조회하는 등록부에는 집 주소와 생년월일을 두지 않습니다. (추정 경로 기준)
- **신변 안전:** 주소가 나간 사람에게는 메일보다 전화로 먼저 알립니다.

## 참고 자료

- ABC News, Attorney-General's Department hit by cyber attack (2026.12.11): https://www.abc.net.au/news/2026-12-11/australian-attorney-general-department-hit-by-cyber-attack/107489054
- IronSights, Australian Data Breaches 2026 (2026.12.31): https://ironsights.com.au/australian-data-breach-tracker/2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
