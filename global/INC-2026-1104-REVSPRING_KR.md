# [사고 기록] RevSpring (미국)

> 한 줄 요약: 병원 온라인 수납 이용 환자 정보(SSN 포함), 인원 미확인. 병원 수납용 내부 지원 도구 무단 접근, 방법 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1104-REVSPRING |
| 대상 | RevSpring (미국) |
| 구분 | 해외 |
| 발생일 | 5.15~6.1 |
| 공개일 | 11.4 |
| 유형 | 정보 유출 |
| 피해 | 병원 온라인 수납 이용 환자 정보(SSN 포함), 인원 미확인 |
| 원인 | 병원 수납용 내부 지원 도구 무단 접근, 방법 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 병원 수납 대행 업체 RevSpring이 내부 지원 도구 무단 접근으로 온라인 수납 이용 환자 정보가 유출됐다고 신고했습니다 [공식].
- 유출 항목은 이름, 주소, 이메일, 전화, 생년월일, SSN이고 의료·금융 정보는 영향이 없다고 했습니다 [보도]. 인원은 공식 확인하지 못했습니다(2차 자료 약 197만~223만 명).

## 2. 공격 기법

- 5월 15일~6월 1일 약 2주 동안 신원 미상의 제3자가 내부 지원 도구에 접근했습니다. [보도] ([UpGuard, RevSpring data breach exposes Social Security numbers and patient information (2026.11)](https://www.upguard.com/news/revspring-data-breach-2026-11-04))
- 침투 방법·취약점 종류는 미공개입니다. 찾아본 곳: UpGuard(캘리포니아 법무장관 신고 인용), 보안 매체 검색. [보도] ([UpGuard, RevSpring data breach exposes Social Security numbers and patient information (2026.11)](https://www.upguard.com/news/revspring-data-breach-2026-11-04))

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 고객 지원 도구에서 환자 정보를 대량 조회할 수 있는 계정과 기능을 줄입니다.
- **위탁 병원:** 수납 대행사에 넘기는 환자 정보에서 SSN처럼 수납에 필요 없는 항목을 뺍니다.

## 참고 자료

- UpGuard, RevSpring data breach exposes Social Security numbers and patient information (2026.11): https://www.upguard.com/news/revspring-data-breach-2026-11-04

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
