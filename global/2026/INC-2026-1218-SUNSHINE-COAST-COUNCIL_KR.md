# [사고 기록] 선샤인코스트 시의회 (퀸즐랜드주, 호주)

> 한 줄 요약: 내부 파일 약 3,000건 접근, 개인정보 접근 증거 없음. IT 직원 사칭 전화에 속아 직원 기기 접근 허용.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1218-SUNSHINE-COAST-COUNCIL |
| 대상 | 선샤인코스트 시의회 (퀸즐랜드주, 호주) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 12.18 |
| 유형 | 보이스피싱 |
| 피해 | 내부 파일 약 3,000건 접근, 개인정보 접근 증거 없음 |
| 원인 | IT 직원 사칭 전화에 속아 직원 기기 접근 허용 |
| 피해 규모 | 작음 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2027-01-02 |

## 1. 사건 개요

- 12.18: 시의회가 보이스피싱으로 직원 기기가 뚫렸다고 밝혔습니다. 대부분 내부 업무 안내 문서입니다. [보도]
- 데이터베이스는 영향이 없었습니다. 경찰에 신고했습니다. [보도]

## 2. 공격 기법

- 공격자는 IT 헬프데스크를 사칭해 직원이 기기 접근을 허용하게 했습니다. [보도] ([Glasshouse Country & Maleny News, Scammer breaches 3000 council files (2026.12.18)](https://gcnews.com.au/scammer-posing-as-it-helpdesk-breaches-3000-council-files/))
- 찾아본 곳: Glasshouse Country & Maleny News.

## 3. 재발 방지 점검 포인트

- **원격 지원 도구:** 승인한 도구만 실행되게 막고 Quick Assist 같은 기본 도구도 끕니다.
- **헬프데스크:** 걸려 온 전화는 끊고 내선으로 다시 걸게 합니다.

## 참고 자료

- Glasshouse Country & Maleny News, Scammer breaches 3000 council files (2026.12.18): https://gcnews.com.au/scammer-posing-as-it-helpdesk-breaches-3000-council-files/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
