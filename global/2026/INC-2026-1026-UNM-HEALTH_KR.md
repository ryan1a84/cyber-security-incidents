# [사고 기록] UNM Health (미국)

> 한 줄 요약: 구급차 약 2시간 우회, 당일 외래 예약·수술 취소. 미공개(BYOD 그룹 주장).

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1026-UNM-HEALTH |
| 대상 | UNM Health (미국) |
| 구분 | 해외 |
| 발생일 | 10.26 |
| 공개일 | 10.26 |
| 유형 | 랜섬웨어 |
| 피해 | 구급차 약 2시간 우회, 당일 외래 예약·수술 취소 |
| 원인 | 미공개(BYOD 그룹 주장) |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 뉴멕시코대 병원 체계 UNM Health가 사이버 공격으로 주요 전자 시스템에 접근하지 못했습니다 [공식].
- 10월 26일 구급차를 약 2시간 다른 병원으로 돌렸고 당일 외래 예약과 외래 수술을 취소했습니다 [보도].

## 2. 공격 기법

- UNM Health는 공격으로 핵심 전자 시스템 접근이 막혀 신규 환자 수용을 잠시 제한했다고 밝혔습니다. [공식] ([HIPAA Journal, University of New Mexico Health System Diverts Ambulances Due to Ransomware Attack (2026.10)](https://www.hipaajournal.com/university-new-mexico-health-system-cyberattack/))
- BYOD 그룹은 UNM 본교와 UNM Health 시스템 3만 6천 대를 장악했다고 주장했다가, 실시간 진료 시스템인 줄 몰랐다며 복호화 키 제공을 내걸었습니다. [주장] ([HIPAA Journal, University of New Mexico Health System Diverts Ambulances Due to Ransomware Attack (2026.10)](https://www.hipaajournal.com/university-new-mexico-health-system-cyberattack/))
- 침투 방법·취약점 종류는 미공개입니다. 찾아본 곳: HIPAA Journal, 보안 매체 검색. [보도] ([HIPAA Journal, University of New Mexico Health System Diverts Ambulances Due to Ransomware Attack (2026.10)](https://www.hipaajournal.com/university-new-mexico-health-system-cyberattack/))

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 병원과 대학이 함께 쓰는 계정·네트워크 경계부터 점검합니다.
- **진료 연속성:** 전자 시스템이 멈춰도 응급실이 돌아가는 종이 기반 절차를 훈련합니다.

## 참고 자료

- HIPAA Journal, University of New Mexico Health System Diverts Ambulances Due to Ransomware Attack (2026.10.28): https://www.hipaajournal.com/university-new-mexico-health-system-cyberattack/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
