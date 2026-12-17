# [사고 기록] 미시시피대학교 메디컬센터 UMMC (미국)

> 한 줄 요약: 주 전역 클리닉 약 36곳 휴진, 예정 수술 취소. 랜섬웨어, 침투 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0219-UMMC |
| 대상 | 미시시피대학교 메디컬센터 UMMC (미국) |
| 구분 | 해외 |
| 발생일 | 2.19 |
| 공개일 | 2.19 |
| 유형 | 랜섬웨어 |
| 피해 | 주 전역 클리닉 약 36곳 휴진, 예정 수술 취소 |
| 원인 | 랜섬웨어, 침투 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 미시시피대학교 메디컬센터(UMMC)가 랜섬웨어 공격으로 주 전역 클리닉 약 36곳을 닫고 예정 수술·시술을 취소했습니다 [보도]. 병원·응급실은 열었지만 전자의무기록(EHR)이 멈춰 수기로 진료했습니다 [공식].

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다.
- 목요일(2월 19일)부터 클리닉을 닫았고, 금요일에도 휴진이 이어졌습니다. [보도] ([SecurityWeek(AP), Mississippi Hospital System Closes All Clinics After Ransomware Attack (2026.2)](https://www.securityweek.com/mississippi-hospital-system-closes-all-clinics-after-ransomware-attack/amp/))
- 부총장은 '많은 시스템'이 영향을 받았고 의료진이 정보를 손으로 받아 적고 있다고 밝혔습니다. [공식] ([SecurityWeek(AP), Mississippi Hospital System Closes All Clinics After Ransomware Attack (2026.2)](https://www.securityweek.com/mississippi-hospital-system-closes-all-clinics-after-ransomware-attack/amp/))
- 공격자와 연락이 오갔지만 요구 내용은 공개하지 않았고, FBI와 함께 조사 중입니다. [보도] ([SecurityWeek(AP), Mississippi Hospital System Closes All Clinics After Ransomware Attack (2026.2)](https://www.securityweek.com/mississippi-hospital-system-closes-all-clinics-after-ransomware-attack/amp/))
- 예방 차원에서 내린 네트워크 시스템을 복구하며 환자 정보 유출 여부를 확인하고 있다고 했습니다. [보도] ([SecurityWeek(AP), Mississippi Hospital System Closes All Clinics After Ransomware Attack (2026.2)](https://www.securityweek.com/mississippi-hospital-system-closes-all-clinics-after-ransomware-attack/amp/))
- 찾아본 곳: AP 기사(SecurityWeek 전재), CM-Alliance 2월 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 원격 접속 장비·VPN과 관리자 계정을 먼저 점검하고, EHR 서버는 업무망과 분리합니다.
- **진료 연속성:** EHR 중단을 가정한 수기 진료·항암 등 시간 민감 환자 연락 절차를 미리 훈련합니다.

## 참고 자료

- SecurityWeek(AP), Mississippi Hospital System Closes All Clinics After Ransomware Attack (2026.2): https://www.securityweek.com/mississippi-hospital-system-closes-all-clinics-after-ransomware-attack/amp/
- CM-Alliance, February 2026: Recent Cyber Attacks, Data Breaches & Ransomware Attacks (2026.3): https://cm-alliance.com/cybersecurity-blog/february-2026-recent-cyber-attacks-data-breaches-ransomware-attacks

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
