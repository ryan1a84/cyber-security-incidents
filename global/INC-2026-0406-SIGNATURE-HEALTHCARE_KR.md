# [사고 기록] Signature Healthcare (브록턴 병원, 미국)

> 한 줄 요약: 구급차 우회·전자의무기록 중단. 네트워크 침해, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0406-SIGNATURE-HEALTHCARE |
| 대상 | Signature Healthcare (브록턴 병원, 미국) |
| 구분 | 해외 |
| 발생일 | 4.6 |
| 공개일 | 4.6 |
| 유형 | 서비스 중단 |
| 피해 | 구급차 우회·전자의무기록 중단·처방 조제 불가 |
| 원인 | 네트워크 침해, 경로 미공개(랜섬웨어 주장) |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 매사추세츠 브록턴 병원을 운영하는 Signature Healthcare가 네트워크 침해로 다운타임 진료에 들어가 응급실 구급차를 돌리고 약국 조제를 멈췄습니다 [공식·보도]. 랜섬웨어 그룹이 범행을 주장했지만 병원은 확인하지 않았습니다 [주장].

## 2. 공격 기법

- 4월 6일 네트워크 일부에서 의심 활동을 발견해 사고 대응을 시작하고 다운타임 절차로 전환했습니다. [공식] ([SecurityWeek, Massachusetts Hospital Diverts Ambulances as Cyberattack Causes Disruption (2026.4.8)](https://www.securityweek.com/massachusetts-hospital-diverts-ambulances-as-cyberattack-causes-disruption/amp/))
- 응급실 구급차를 다른 병원으로 돌렸고, 항암 주사 진료를 취소했으며 약국은 처방 조제를 하지 못했습니다. [보도] ([SecurityWeek, Massachusetts Hospital Diverts Ambulances as Cyberattack Causes Disruption (2026.4.8)](https://www.securityweek.com/massachusetts-hospital-diverts-ambulances-as-cyberattack-causes-disruption/amp/))
- 전자의무기록과 환자 포털이 내려가 종이로 진료했고, 4월 15일 기준 2주 더 다운타임 운영이 예정됐습니다. [보도] ([HIPAA Journal, Signature Healthcare Brockton Hospital 사이버 공격 경과 (2026.4.15)](https://www.hipaajournal.com/signature-healthcare-brockton-hospital-cyberattack/))
- 랜섬웨어 그룹 Anubis가 4월 9일 환자 데이터를 포함해 2TB를 빼냈다고 주장했으나 병원은 확인하지 않았습니다. [주장] ([HIPAA Journal, Signature Healthcare Brockton Hospital 사이버 공격 경과 (2026.4.15)](https://www.hipaajournal.com/signature-healthcare-brockton-hospital-cyberattack/))
- 침투 방법·취약점 종류는 미공개
- 찾아본 곳: SecurityWeek, HIPAA Journal 보도

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 원격 접속(VPN·원격데스크톱)과 외부 노출 장비의 패치·계정 상태부터 점검합니다.
- **진료 연속성:** 전자의무기록이 멈춰도 응급·약국 업무를 이어갈 다운타임 절차와 오프라인 백업을 훈련합니다.

## 참고 자료

- SecurityWeek, Massachusetts Hospital Diverts Ambulances as Cyberattack Causes Disruption (2026.4.8): https://www.securityweek.com/massachusetts-hospital-diverts-ambulances-as-cyberattack-causes-disruption/amp/
- HIPAA Journal, Signature Healthcare Brockton Hospital 사이버 공격 경과 (2026.4.15): https://www.hipaajournal.com/signature-healthcare-brockton-hospital-cyberattack/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
